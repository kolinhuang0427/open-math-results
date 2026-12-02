import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Nat.Log
import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic

/-!
# Refutation of `communication-krw-strict-support-tree-r1`

Formalizes the complete elementary refutation of the conjecture:

> For all integers `k ≥ 1` and `d ≥ 1`, every `k`-variable `AC⁰` formula `G` of depth at most `d`
> satisfying `Supp(G) = [k]`, and every integer `t ≥ 2^k * ⌈log₂(|G| + 2)⌉`, there exists a
> strict `Path_k`-join tree `T* ∈ 𝒯_{Path_k}` with `depth_{⟦·⟧}(T*) ≤ d` such that the
> randomized balanced DeMorgan conversion `g ~ D_t(G)` satisfies
> `Pr[g ≡ G ∧ strict(S(g)) = T*] ≥ 2^(-2^(3 d k))`.

## Structure

1. **Section 1 (Verbatim Definitions & Anti-Vacuity Checks):**
   `BinOp`, `AC0Formula`, `DeMorganFormula`, `depth`, `leafCount`, `balTree`, exact finite
   sampling space `SampleSpace` / `sampleFormula` / `probDt` for `D_t(G)`, `JoinTree`, `bracket`,
   `HasBracketDepthLe` / `bracketDepth`, `IsStrict`, `strictify`, `funcSupp`, `restrict`,
   `supportTree`, `strictSupportTree`, `ConjectureStatement`, and anti-vacuity / equivalence
   lemmas (including `Nat.clog 2 n = ⌈Real.logb 2 n⌉₊` and the verbatim recursive characterization
   of `bracketDepth`).
2. **Section 2 (General Multi-Scale Counterexample `G(r)` & Lemmas 1–3):**
   For any `r ≥ 8` (`r = 32` is the primary concrete counterexample `K_B = 2^32`, `K_m = 2^34 - 2`,
   `t = 2^39`, `N = 2^(2^34 + 37)`), defines the depth-2 monotone 5-variable CNF `G(r)`, verifies
   `depth ≤ 2`, `Supp(G(r)) = [5]`, `Nat.clog 2 (|G(r)| + 2) = K_m + 2`, proves Lemma 1 (perfect
   binary block structure of `balTree` for `N = 2^H`), Lemma 2 (restriction properties and
   `Pr[¬ E_equiv] < 2^(-(2^(r-2) + 2))`), and Lemma 3 (exact support table and `H₂`-restricted
   support table).
3. **Section 3 (Lemmas 4–5: Deterministic Shape & `bracketDepth ≥ 3`):**
   - Lemma 4: On `E_equiv \ (B₁ ∪ B₂)` with `g ≡ G(r)`, `strict(S(g))` splits into `T_L` (children
     labeled `{0,1,2}` and `{1,3}`) and `T_R` (children labeled `{0,2}` and `{4}`, with `{4}` a
     single leaf `edgeLeaf 4`).
   - Lemma 5: Every strict `[5]`-join tree of that shape has `3 ≤ bracketDepth T`.
4. **Section 4 (Lemma 6, Main Refutation at `r = 32`, Remark 4(1), and `¬ ConjectureStatement`):**
   - Exact finite-product coordinate counting via `Fintype.piFinset`, Bernoulli inequality
     `(1 - 1/M)^M < 1/2`, finite geometric/super-exponential series bounds, and
     `Pr[B₁], Pr[B₂] < 2^(-(2^(r-2) + 2))`.
   - Unified theorem for all `r ≥ 8`: `Pr[g ≡ G(r) ∧ bracketDepth (strict(S(g))) ≤ 2] < (3/4) * 2^(-2^(r-2))`.
   - Primary witness at `r = 32`: `< (3/4) * 2^(-2^30) < 2^(-2^(3 * 2 * 5))`.
   - Remark 4(1): for every `ε > 0`, depth-≤ 2 probability drops strictly below `ε`.
   - Exact negation `not_conjecture_communication_krw_strict_support_tree_r1 : ¬ ConjectureStatement`.
-/

namespace CommunicationKrwStrictSupportTreeR1

open scoped BigOperators Classical

/-! ## Section 1: Verbatim Definitions from `CONJECTURE.md` & Anti-Vacuity Checks -/

/-- Binary connective `∧` or `∨`. -/
inductive BinOp : Type
  | and
  | or
  deriving DecidableEq, Repr

/-- Verbatim Definition 1: a `k`-variable unbounded fan-in `AC⁰` formula.
Leaves are constants `0`/`1` or literals `x_i`/`¬x_i` (`i : Fin k`); internal gates have
arbitrary positive fan-in `m ≥ 1`. -/
inductive AC0Formula (k : ℕ) : Type
  | const (b : Bool)
  | posLit (i : Fin k)
  | negLit (i : Fin k)
  | gate (op : BinOp) (m : ℕ) (hm : 1 ≤ m) (children : Fin m → AC0Formula k)

/-- Verbatim Definition 1: a `k`-variable binary DeMorgan formula (every internal gate has
fan-in `2`; depth-`0` formulas are leaves). -/
inductive DeMorganFormula (k : ℕ) : Type
  | const (b : Bool)
  | posLit (i : Fin k)
  | negLit (i : Fin k)
  | bin (op : BinOp) (l r : DeMorganFormula k)
  deriving DecidableEq

/-- Depth of an `AC⁰` formula: maximum number of gates on a root-to-leaf path. -/
def AC0Formula.depth {k : ℕ} : AC0Formula k → ℕ
  | .const _ => 0
  | .posLit _ => 0
  | .negLit _ => 0
  | .gate _ m _ children => 1 + Finset.univ.sup (fun i : Fin m => (children i).depth)

/-- Total leaf count `|G| ≥ 1` of an `AC⁰` formula (counting both constants and literals). -/
def AC0Formula.leafCount {k : ℕ} : AC0Formula k → ℕ
  | .const _ => 1
  | .posLit _ => 1
  | .negLit _ => 1
  | .gate _ m _ children => ∑ i : Fin m, (children i).leafCount

lemma AC0Formula.one_le_leafCount {k : ℕ} (G : AC0Formula k) : 1 ≤ G.leafCount := by
  induction G with
  | const _ => exact le_refl 1
  | posLit _ => exact le_refl 1
  | negLit _ => exact le_refl 1
  | gate _ m hm children ih =>
    unfold leafCount
    have h0 : (⟨0, hm⟩ : Fin m) ∈ Finset.univ := Finset.mem_univ _
    calc 1 ≤ (children ⟨0, hm⟩).leafCount := ih ⟨0, hm⟩
      _ ≤ ∑ i : Fin m, (children i).leafCount :=
        Finset.single_le_sum (f := fun i => (children i).leafCount) (fun i _ => Nat.zero_le _) h0

/-- Boolean evaluation of an `AC⁰` formula on `x : Fin k → Bool`. -/
def AC0Formula.eval {k : ℕ} (x : Fin k → Bool) : AC0Formula k → Bool
  | .const b => b
  | .posLit i => x i
  | .negLit i => !(x i)
  | .gate .and m _ children => decide (∀ i : Fin m, (children i).eval x = true)
  | .gate .or m _ children => decide (∃ i : Fin m, (children i).eval x = true)

/-- Boolean evaluation of a binary DeMorgan formula on `x : Fin k → Bool`. -/
def DeMorganFormula.eval {k : ℕ} (x : Fin k → Bool) : DeMorganFormula k → Bool
  | .const b => b
  | .posLit i => x i
  | .negLit i => !(x i)
  | .bin .and l r => l.eval x && r.eval x
  | .bin .or l r => l.eval x || r.eval x

/-- Functional equivalence `g ≡ G`: `g` and `G` compute the same Boolean function
`{0, 1}^k → {0, 1}`. -/
def FuncEquiv {k : ℕ} (g : DeMorganFormula k) (G : AC0Formula k) : Prop :=
  ∀ x : Fin k → Bool, g.eval x = G.eval x

/-- Verbatim Definition 2: canonical balanced binary `⋆`-tree `Bal_⋆(A₁, ..., A_N)` for `N ≥ 1`. -/
def balTree {k : ℕ} (op : BinOp) :
    (N : ℕ) → (hN : 1 ≤ N) → (Fin N → DeMorganFormula k) → DeMorganFormula k
  | 0, hN, _ => absurd hN (by omega)
  | 1, _, A => A ⟨0, by omega⟩
  | n + 2, _, A =>
      let mid := (n + 2) / 2
      have hmid1 : 1 ≤ mid := by omega
      have hmid2 : 1 ≤ (n + 2) - mid := by omega
      .bin op
        (balTree op mid hmid1 (fun i => A ⟨i.val, by omega⟩))
        (balTree op ((n + 2) - mid) hmid2 (fun i => A ⟨mid + i.val, by omega⟩))
termination_by N _ _ => N
decreasing_by all_goals omega

lemma eval_balTree_and {k : ℕ} (N : ℕ) (hN : 1 ≤ N) (A : Fin N → DeMorganFormula k)
    (x : Fin k → Bool) :
    (balTree .and N hN A).eval x = true ↔ ∀ i : Fin N, (A i).eval x = true := by
  induction N using Nat.strong_induction_on with
  | ind N ih =>
    match N with
    | 0 => omega
    | 1 =>
      simp only [balTree]
      constructor
      · intro h i
        have hi : i = ⟨0, by omega⟩ := Fin.ext (by omega)
        rwa [hi]
      · intro h; exact h ⟨0, by omega⟩
    | n + 2 =>
      simp only [balTree, DeMorganFormula.eval, Bool.and_eq_true]
      set mid := (n + 2) / 2
      rw [ih mid (by omega) (by omega), ih ((n + 2) - mid) (by omega) (by omega)]
      constructor
      · rintro ⟨hL, hR⟩ i
        by_cases hi : i.val < mid
        · exact hL ⟨i.val, hi⟩
        · have hsub : mid + (i.val - mid) = i.val := by omega
          have := hR ⟨i.val - mid, by omega⟩
          convert this using 3
          exact Fin.ext hsub.symm
      · intro h
        exact ⟨fun i => h ⟨i.val, by omega⟩, fun i => h ⟨mid + i.val, by omega⟩⟩

lemma eval_balTree_or {k : ℕ} (N : ℕ) (hN : 1 ≤ N) (A : Fin N → DeMorganFormula k)
    (x : Fin k → Bool) :
    (balTree .or N hN A).eval x = true ↔ ∃ i : Fin N, (A i).eval x = true := by
  induction N using Nat.strong_induction_on with
  | ind N ih =>
    match N with
    | 0 => omega
    | 1 =>
      simp only [balTree]
      constructor
      · intro h; exact ⟨⟨0, by omega⟩, h⟩
      · rintro ⟨i, hi⟩
        have h0 : i = ⟨0, by omega⟩ := Fin.ext (by omega)
        rwa [← h0]
    | n + 2 =>
      simp only [balTree, DeMorganFormula.eval, Bool.or_eq_true]
      set mid := (n + 2) / 2
      rw [ih mid (by omega) (by omega), ih ((n + 2) - mid) (by omega) (by omega)]
      constructor
      · rintro (⟨i, hi⟩ | ⟨i, hi⟩)
        · exact ⟨⟨i.val, by omega⟩, hi⟩
        · exact ⟨⟨mid + i.val, by omega⟩, hi⟩
      · rintro ⟨i, hi⟩
        by_cases hlt : i.val < mid
        · exact Or.inl ⟨⟨i.val, hlt⟩, hi⟩
        · refine Or.inr ⟨⟨i.val - mid, by omega⟩, ?_⟩
          have hsub : mid + (i.val - mid) = i.val := by omega
          convert hi using 3
          exact Fin.ext hsub

/-- Exact finite product sample space for the randomized balanced DeMorgan conversion `D_t(G)`:
at each gate `⋆_{i=1}^m G_i`, we independently sample child outcomes `ω_i ∈ SampleSpace t G_i`
for each `i : Fin m` and `t * m` uniform random indices `ι : Fin (t * m) → Fin m`. -/
def SampleSpace {k : ℕ} (t : ℕ) : AC0Formula k → Type
  | .const _ => Unit
  | .posLit _ => Unit
  | .negLit _ => Unit
  | .gate _ m _ children => ((i : Fin m) → SampleSpace t (children i)) × (Fin (t * m) → Fin m)

noncomputable instance instFintypeSampleSpace {k : ℕ} (t : ℕ) :
    (G : AC0Formula k) → Fintype (SampleSpace t G)
  | .const _ => inferInstanceAs (Fintype Unit)
  | .posLit _ => inferInstanceAs (Fintype Unit)
  | .negLit _ => inferInstanceAs (Fintype Unit)
  | .gate _ m _ children =>
      let _ : ∀ i : Fin m, Fintype (SampleSpace t (children i)) :=
        fun i => instFintypeSampleSpace t (children i)
      inferInstanceAs (Fintype (((i : Fin m) → SampleSpace t (children i)) × (Fin (t * m) → Fin m)))

instance instNonemptySampleSpace {k : ℕ} (t : ℕ) :
    (G : AC0Formula k) → Nonempty (SampleSpace t G)
  | .const _ => ⟨()⟩
  | .posLit _ => ⟨()⟩
  | .negLit _ => ⟨()⟩
  | .gate _ m hm children =>
      let _ : ∀ i : Fin m, Nonempty (SampleSpace t (children i)) :=
        fun i => instNonemptySampleSpace t (children i)
      ⟨⟨fun i => Classical.arbitrary (SampleSpace t (children i)), fun _ => ⟨0, hm⟩⟩⟩

/-- Deterministic map from the uniform product sample space `SampleSpace t G` to the sampled
DeMorgan formula `g ~ D_t(G)` (verbatim Definition 2). -/
def sampleFormula {k : ℕ} (t : ℕ) (ht : 1 ≤ t) :
    (G : AC0Formula k) → SampleSpace t G → DeMorganFormula k
  | .const b, _ => .const b
  | .posLit i, _ => .posLit i
  | .negLit i, _ => .negLit i
  | .gate op m hm children, (ωc, ι) =>
      balTree op (t * m) (Nat.mul_pos ht hm)
        (fun j => sampleFormula t ht (children (ι j)) (ωc (ι j)))

/-- Exact probability `Pr_{g ~ D_t(G)}[P g]` under the uniform measure on `SampleSpace t G`. -/
noncomputable def probDt {k : ℕ} (t : ℕ) (ht : 1 ≤ t) (G : AC0Formula k)
    (P : DeMorganFormula k → Prop) : ℝ :=
  ((Finset.univ.filter fun ω : SampleSpace t G => P (sampleFormula t ht G ω)).card : ℝ) /
    (Fintype.card (SampleSpace t G) : ℝ)

/-! ### Verbatim Definition 3: Join Trees, `⟦·⟧`-Depth, Strictness, and Strictification -/

/-- A rooted binary join tree over `Path_k`: each leaf is labeled by `∅` or a single edge `{i}`,
and each internal node `⟨l, r⟩` is labeled by the union of its children's labels. -/
inductive JoinTree (k : ℕ) : Type
  | emptyLeaf
  | edgeLeaf (i : Fin k)
  | node (l r : JoinTree k)
  deriving DecidableEq

/-- The subgraph `H ⊆ Path_k` labeling the root of a join tree `T`. -/
def JoinTree.label {k : ℕ} : JoinTree k → Finset (Fin k)
  | .emptyLeaf => ∅
  | .edgeLeaf i => {i}
  | .node l r => l.label ∪ r.label

/-- Node count of a join tree. -/
def JoinTree.size {k : ℕ} : JoinTree k → ℕ
  | .emptyLeaf => 1
  | .edgeLeaf _ => 1
  | .node l r => 1 + l.size + r.size

/-- Verbatim Definition 3: the `m`-ary bracket operation `⟦T₁, ..., Tₘ⟧` (`m ≥ 1`).
`⟦T₁⟧ := T₁`, and `⟦T₁, ..., Tₘ⟧ := ⟨⟦T₁, ..., T_{m-1}⟧, ⟦T₁, ..., T_{m-2}, Tₘ⟧⟩` for `m ≥ 2`. -/
def bracket {k : ℕ} : (m : ℕ) → (1 ≤ m) → (Fin m → JoinTree k) → JoinTree k
  | 0, hm, _ => absurd hm (by omega)
  | 1, _, ts => ts ⟨0, by omega⟩
  | m + 2, _, ts =>
      .node
        (bracket (m + 1) (by omega) (fun j => ts ⟨j.val, by omega⟩))
        (bracket (m + 1) (by omega) (fun j =>
          if h : j.val < m then ts ⟨j.val, by omega⟩ else ts ⟨m + 1, by omega⟩))

/-- Inductive characterization of `depth_{⟦·⟧}(T) ≤ d`: leaves have depth `0`, and
`⟦T₁, ..., Tₘ⟧` (`m ≥ 2`) has depth `≤ d + 1` whenever every `Tⱼ` has depth `≤ d`. -/
inductive HasBracketDepthLe {k : ℕ} : ℕ → JoinTree k → Prop
  | emptyLeaf (d : ℕ) : HasBracketDepthLe d .emptyLeaf
  | edgeLeaf (d : ℕ) (i : Fin k) : HasBracketDepthLe d (.edgeLeaf i)
  | bracket (d m : ℕ) (hm : 2 ≤ m) (ts : Fin m → JoinTree k)
      (h : ∀ j : Fin m, HasBracketDepthLe d (ts j)) :
      HasBracketDepthLe (d + 1) (bracket m (by omega) ts)

/-- Verbatim Definition 3: `depth_{⟦·⟧}(T)` is the minimum nesting depth of `⟦·⟧` operations
(with `m ≥ 2`) needed to express `T` from leaves. -/
noncomputable def bracketDepth {k : ℕ} (T : JoinTree k) : ℕ :=
  sInf {d : ℕ | HasBracketDepthLe d T}

/-- Verbatim Definition 3: a join tree `T` is strict (`T ∈ 𝒯_{T.label}`) if either
`‖T.label‖ ≤ 1` and `T` is a leaf, or `‖T.label‖ ≥ 2` and `T = ⟨l, r⟩` with `l, r` strict and
`l.label, r.label ⊂neq l.label ∪ r.label`. -/
def JoinTree.IsStrict {k : ℕ} : JoinTree k → Prop
  | .emptyLeaf => True
  | .edgeLeaf _ => True
  | .node l r =>
      2 ≤ (l.label ∪ r.label).card ∧
      l.IsStrict ∧ r.IsStrict ∧
      l.label ⊂ l.label ∪ r.label ∧
      r.label ⊂ l.label ∪ r.label

/-- Verbatim Definition 3: strictification `strict(T)` of any join tree `T`. -/
def JoinTree.strictify {k : ℕ} : JoinTree k → JoinTree k
  | .emptyLeaf => .emptyLeaf
  | .edgeLeaf i => .edgeLeaf i
  | .node l r =>
      let G := l.label ∪ r.label
      if l.label = G then l.strictify
      else if r.label = G then r.strictify
      else .node l.strictify r.strictify

/-! ### Verbatim Definition 4: Support, Restriction, and Strict Support Tree -/

/-- Bit flip `y^{⊕ i}` flipping coordinate `i`. -/
def flipBit {k : ℕ} (y : Fin k → Bool) (i : Fin k) : Fin k → Bool :=
  Function.update y i (!(y i))

/-- Verbatim Definition 4: essential support `Supp(g)` of a Boolean function
`g : {0, 1}^k → {0, 1}`. -/
def funcSupp {k : ℕ} (f : (Fin k → Bool) → Bool) : Finset (Fin k) :=
  Finset.univ.filter fun i : Fin k => ∃ y : Fin k → Bool, f y ≠ f (flipBit y i)

/-- Essential support `Supp(G)` of an `AC⁰` formula. -/
def AC0Formula.supp {k : ℕ} (G : AC0Formula k) : Finset (Fin k) :=
  funcSupp G.eval

/-- Essential support `Supp(g)` of a binary DeMorgan formula. -/
def DeMorganFormula.supp {k : ℕ} (g : DeMorganFormula k) : Finset (Fin k) :=
  funcSupp g.eval

/-- Verbatim Definition 4: restriction `g ↾ H` relabeling every positive literal `x_j` (`j ∉ H`)
to `0` (`false`) and every negative literal `¬x_j` (`j ∉ H`) to `1` (`true`). -/
def DeMorganFormula.restrict {k : ℕ} (H : Finset (Fin k)) :
    DeMorganFormula k → DeMorganFormula k
  | .const b => .const b
  | .posLit i => if i ∈ H then .posLit i else .const false
  | .negLit i => if i ∈ H then .negLit i else .const true
  | .bin op l r => .bin op (l.restrict H) (r.restrict H)

/-- Syntactic size of a DeMorgan formula (preserved by `restrict`, giving structural termination
for `supportTree`). -/
def DeMorganFormula.size {k : ℕ} : DeMorganFormula k → ℕ
  | .const _ => 1
  | .posLit _ => 1
  | .negLit _ => 1
  | .bin _ l r => 1 + l.size + r.size

lemma DeMorganFormula.size_restrict {k : ℕ} (H : Finset (Fin k)) (g : DeMorganFormula k) :
    (g.restrict H).size = g.size := by
  induction g with
  | const _ => rfl
  | posLit _ => unfold restrict; split_ifs <;> rfl
  | negLit _ => unfold restrict; split_ifs <;> rfl
  | bin _ l r ihl ihr => simp [restrict, size, ihl, ihr]

/-- Verbatim Definition 4: the support tree `S(g)` of a DeMorgan formula `g`. -/
def supportTree {k : ℕ} : DeMorganFormula k → JoinTree k
  | .const _ => .emptyLeaf
  | .posLit i => .edgeLeaf i
  | .negLit i => .edgeLeaf i
  | .bin op l r =>
      let H := (DeMorganFormula.bin op l r).supp
      .node (supportTree (l.restrict H)) (supportTree (r.restrict H))
termination_by g => g.size
decreasing_by
  all_goals (simp only [DeMorganFormula.size_restrict, DeMorganFormula.size]; omega)

/-- Verbatim Definition 4: the strict support tree `strict(S(g))`. -/
def strictSupportTree {k : ℕ} (g : DeMorganFormula k) : JoinTree k :=
  (supportTree g).strictify

/-- Verbatim Main Conjecture (`communication-krw-strict-support-tree-r1`):
For all `k ≥ 1`, `d ≥ 1`, every `k`-variable `AC⁰` formula `G` of depth `≤ d` with
`Supp(G) = [k]`, and every integer `t ≥ 2^k * ⌈log₂(|G| + 2)⌉`, there exists a strict
`Path_k`-join tree `T*` with `depth_{⟦·⟧}(T*) ≤ d` such that
`Pr_{g ~ D_t(G)}[g ≡ G ∧ strict(S(g)) = T*] ≥ 2^(-2^(3 d k))`. -/
def ConjectureStatement : Prop :=
  ∀ (k d : ℕ), 1 ≤ k → 1 ≤ d →
    ∀ (G : AC0Formula k),
      G.depth ≤ d →
      G.supp = Finset.univ →
      ∀ (t : ℕ) (ht : 1 ≤ t),
        2 ^ k * Nat.clog 2 (G.leafCount + 2) ≤ t →
        ∃ (Tstar : JoinTree k),
          Tstar.IsStrict ∧
          Tstar.label = Finset.univ ∧
          bracketDepth Tstar ≤ d ∧
          (2 : ℝ) ^ (-(2 ^ (3 * d * k) : ℝ)) ≤
            probDt t ht G (fun g => FuncEquiv g G ∧ strictSupportTree g = Tstar)

/-! ### Anti-Vacuity Sanity Checks & Verbatim Equivalences -/

lemma nat_clog_two_eq_ceil_logb (n : ℕ) (hn : 1 ≤ n) :
    Nat.clog 2 n = Nat.ceil (Real.logb 2 (n : ℝ)) := by
  by_cases h0 : Nat.clog 2 n = 0
  · have hle1 : n ≤ 1 := by
      have := Nat.le_pow_clog (by omega : 1 < 2) n
      rw [h0, pow_zero] at this
      exact this
    have hn1 : n = 1 := by omega
    subst hn1
    simp [Real.logb_one]
  · symm
    rw [Nat.ceil_eq_iff h0]
    have h1 : Real.logb 2 (n : ℝ) ≤ (Nat.clog 2 n : ℝ) := by
      rw [Real.logb_le_iff_le_rpow (by norm_num) (by positivity), Real.rpow_natCast]
      exact_mod_cast Nat.le_pow_clog (by omega : 1 < 2) n
    refine ⟨?_, h1⟩
    have hlt : 2 ^ (Nat.clog 2 n - 1) < n :=
      Nat.pow_pred_clog_lt_self 2 (by
        by_contra hle
        have hn1 : n = 1 := by omega
        subst hn1
        exact h0 (Nat.clog_one_right 2))
    have hltR : ((2 : ℝ) ^ (Nat.clog 2 n - 1 : ℕ)) < (n : ℝ) := by exact_mod_cast hlt
    rw [Real.lt_logb_iff_rpow_lt (by norm_num) (by positivity), Real.rpow_natCast]
    exact hltR

lemma rpow_neg_two_pow_eq_inv (m : ℕ) :
    (2 : ℝ) ^ (-(2 ^ m : ℝ)) = ((2 : ℝ) ^ (2 ^ m))⁻¹ := by
  rw [Real.rpow_neg (by norm_num), show (2 ^ m : ℝ) = ((2 ^ m : ℕ) : ℝ) by push_cast; rfl,
    Real.rpow_natCast]

lemma hasBracketDepthLe_mono {k : ℕ} {d₁ d₂ : ℕ} (hle : d₁ ≤ d₂) {T : JoinTree k}
    (h : HasBracketDepthLe d₁ T) : HasBracketDepthLe d₂ T := by
  induction h generalizing d₂ with
  | emptyLeaf _ => exact .emptyLeaf d₂
  | edgeLeaf _ i => exact .edgeLeaf d₂ i
  | bracket d m hm ts _ ih =>
    obtain ⟨d₂', rfl⟩ : ∃ d₂', d₂ = d₂' + 1 := ⟨d₂ - 1, by omega⟩
    exact .bracket d₂' m hm ts (fun j => ih j (by omega))

lemma exists_hasBracketDepthLe {k : ℕ} (T : JoinTree k) : ∃ d : ℕ, HasBracketDepthLe d T := by
  induction T with
  | emptyLeaf => exact ⟨0, .emptyLeaf 0⟩
  | edgeLeaf i => exact ⟨0, .edgeLeaf 0 i⟩
  | node l r ihl ihr =>
    rcases ihl with ⟨dl, hdl⟩
    rcases ihr with ⟨dr, hdr⟩
    refine ⟨max dl dr + 1, ?_⟩
    have hnode : JoinTree.node l r = bracket 2 (by omega) ![l, r] := rfl
    rw [hnode]
    refine .bracket (max dl dr) 2 (le_refl 2) ![l, r] (fun j => ?_)
    fin_cases j
    · exact hasBracketDepthLe_mono (le_max_left dl dr) hdl
    · exact hasBracketDepthLe_mono (le_max_right dl dr) hdr

lemma bracketDepth_le_iff {k : ℕ} (T : JoinTree k) (d : ℕ) :
    bracketDepth T ≤ d ↔ HasBracketDepthLe d T := by
  unfold bracketDepth
  constructor
  · intro hle
    have hne : {n : ℕ | HasBracketDepthLe n T}.Nonempty := exists_hasBracketDepthLe T
    have hmem : HasBracketDepthLe (sInf {n : ℕ | HasBracketDepthLe n T}) T := Nat.sInf_mem hne
    exact hasBracketDepthLe_mono hle hmem
  · intro hd
    exact Nat.sInf_le hd

lemma bracketDepth_emptyLeaf {k : ℕ} : bracketDepth (JoinTree.emptyLeaf (k := k)) = 0 :=
  Nat.eq_zero_of_le_zero ((bracketDepth_le_iff _ 0).mpr (.emptyLeaf 0))

lemma bracketDepth_edgeLeaf {k : ℕ} (i : Fin k) : bracketDepth (JoinTree.edgeLeaf i) = 0 :=
  Nat.eq_zero_of_le_zero ((bracketDepth_le_iff _ 0).mpr (.edgeLeaf 0 i))

/-- Verbatim recursive characterization of `bracketDepth` for internal nodes matching
`CONJECTURE.md` Definition 3 (`depth(T) ≤ d + 1 ↔ ∃ m ≥ 2, T = ⟦T₁,...,Tₘ⟧ ∧ ∀ j, depth(Tⱼ) ≤ d`). -/
lemma bracketDepth_node_le_succ_iff {k : ℕ} (l r : JoinTree k) (d : ℕ) :
    bracketDepth (.node l r) ≤ d + 1 ↔
      ∃ (m : ℕ) (hm : 2 ≤ m) (ts : Fin m → JoinTree k),
        JoinTree.node l r = bracket m (by omega) ts ∧ ∀ j : Fin m, bracketDepth (ts j) ≤ d := by
  rw [bracketDepth_le_iff]
  constructor
  · intro h
    generalize hT : JoinTree.node l r = T at h
    cases h with
    | emptyLeaf => cases hT
    | edgeLeaf => cases hT
    | bracket _ m hm ts hts =>
      exact ⟨m, hm, ts, rfl, fun j => (bracketDepth_le_iff _ d).mpr (hts j)⟩
  · rintro ⟨m, hm, ts, heq, hts⟩
    rw [heq]
    exact .bracket d m hm ts (fun j => (bracketDepth_le_iff _ d).mp (hts j))

lemma bracketDepth_node_pos {k : ℕ} (l r : JoinTree k) : 1 ≤ bracketDepth (.node l r) := by
  by_contra h
  have h0 : bracketDepth (.node l r) ≤ 0 := by omega
  have hle := (bracketDepth_le_iff (.node l r) 0).mp h0
  cases hle

lemma strictify_label {k : ℕ} (T : JoinTree k) : T.strictify.label = T.label := by
  induction T with
  | emptyLeaf => rfl
  | edgeLeaf _ => rfl
  | node l r ihl ihr =>
    unfold JoinTree.strictify
    dsimp only
    split_ifs with h1 h2
    · rw [ihl, h1]; rfl
    · rw [ihr, h2]; rfl
    · simp only [JoinTree.label, ihl, ihr]

lemma strictify_isStrict {k : ℕ} (T : JoinTree k) : T.strictify.IsStrict := by
  induction T with
  | emptyLeaf => trivial
  | edgeLeaf _ => trivial
  | node l r ihl ihr =>
    unfold JoinTree.strictify
    dsimp only
    split_ifs with h1 h2
    · exact ihl
    · exact ihr
    · simp only [JoinTree.IsStrict, strictify_label]
      have hssL : l.label ⊂ l.label ∪ r.label :=
        Finset.ssubset_iff_subset_ne.mpr ⟨Finset.subset_union_left, h1⟩
      have hssR : r.label ⊂ l.label ∪ r.label :=
        Finset.ssubset_iff_subset_ne.mpr ⟨Finset.subset_union_right, h2⟩
      have hcard2 : 2 ≤ (l.label ∪ r.label).card := by
        obtain ⟨a, haU, haL⟩ := Finset.exists_of_ssubset hssL
        obtain ⟨b, hbU, hbR⟩ := Finset.exists_of_ssubset hssR
        have hab : a ≠ b := by
          intro h
          subst h
          rcases Finset.mem_union.mp haU with haL' | haR'
          · exact haL haL'
          · exact hbR haR'
        have hpair : ({a, b} : Finset (Fin k)) ⊆ l.label ∪ r.label := by
          intro x hx
          simp only [Finset.mem_insert, Finset.mem_singleton] at hx
          rcases hx with rfl | rfl <;> assumption
        have h2 : ({a, b} : Finset (Fin k)).card = 2 := Finset.card_pair hab
        exact h2 ▸ Finset.card_le_card hpair
      exact ⟨hcard2, ihl, ihr, hssL, hssR⟩

lemma eq_edgeLeaf_of_isStrict_singleton {k : ℕ} {T : JoinTree k} {i : Fin k}
    (hs : T.IsStrict) (hl : T.label = {i}) : T = .edgeLeaf i := by
  cases T with
  | emptyLeaf =>
    simp [JoinTree.label] at hl
  | edgeLeaf j =>
    simp only [JoinTree.label, Finset.singleton_inj] at hl
    rw [hl]
  | node l r =>
    have h2 : 2 ≤ (l.label ∪ r.label).card := hs.1
    change l.label ∪ r.label = {i} at hl
    rw [hl, Finset.card_singleton] at h2
    omega

lemma probDt_mono {k : ℕ} (t : ℕ) (ht : 1 ≤ t) (G : AC0Formula k)
    {P Q : DeMorganFormula k → Prop} (h : ∀ g, P g → Q g) :
    probDt t ht G P ≤ probDt t ht G Q := by
  unfold probDt
  gcongr with ω
  exact h _

lemma probDt_union_le {k : ℕ} (t : ℕ) (ht : 1 ≤ t) (G : AC0Formula k)
    (P Q : DeMorganFormula k → Prop) :
    probDt t ht G (fun g => P g ∨ Q g) ≤ probDt t ht G P + probDt t ht G Q := by
  unfold probDt
  rw [← add_div]
  gcongr
  rw [← Nat.cast_add, Nat.cast_le]
  refine le_trans (Finset.card_le_card ?_) (Finset.card_union_le _ _)
  intro ω hω
  simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_union] at hω ⊢
  exact hω

lemma probDt_const {k : ℕ} (t : ℕ) (ht : 1 ≤ t) (b : Bool) (P : DeMorganFormula k → Prop) :
    probDt t ht (.const b) P = if P (.const b) then 1 else 0 := by
  unfold probDt
  have hcard : Fintype.card (SampleSpace t (.const b : AC0Formula k)) = 1 :=
    Fintype.card_unit
  rw [hcard, Nat.cast_one, div_one]
  by_cases hP : P (.const b)
  · simp [hP, sampleFormula, hcard]
  · simp [hP, sampleFormula]

lemma probDt_posLit {k : ℕ} (t : ℕ) (ht : 1 ≤ t) (i : Fin k) (P : DeMorganFormula k → Prop) :
    probDt t ht (.posLit i) P = if P (.posLit i) then 1 else 0 := by
  unfold probDt
  have hcard : Fintype.card (SampleSpace t (.posLit i : AC0Formula k)) = 1 :=
    Fintype.card_unit
  rw [hcard, Nat.cast_one, div_one]
  by_cases hP : P (.posLit i)
  · simp [hP, sampleFormula, hcard]
  · simp [hP, sampleFormula]

/-! ## Section 2: General Multi-Scale Counterexample `G(r)` and Lemmas 1–3 -/

/-! ### Lemma 1: Perfect Binary Block Structure of `balTree` at `N = 2^H` -/

/-- Exact subformula at height `h ≤ H` and block index `idx : Fin (2^(H - h))` inside a perfect
binary tree `balTree op (2^H) _ A`. -/
def subformulaAt {k : ℕ} (op : BinOp) {H : ℕ} (A : Fin (2 ^ H) → DeMorganFormula k)
    (h : ℕ) (hh : h ≤ H) (idx : Fin (2 ^ (H - h))) : DeMorganFormula k :=
  balTree op (2 ^ h) (Nat.one_le_pow h 2 (by omega))
    (fun j : Fin (2 ^ h) =>
      A ⟨idx.val * 2 ^ h + j.val, by
        have h1 : (idx.val + 1) * 2 ^ h ≤ 2 ^ (H - h) * 2 ^ h :=
          Nat.mul_le_mul_right (2 ^ h) idx.isLt
        rw [← pow_add, Nat.sub_add_cancel hh] at h1
        have h2 : idx.val * 2 ^ h + 2 ^ h = (idx.val + 1) * 2 ^ h := by ring
        omega⟩)

lemma subformulaAt_root {k : ℕ} (op : BinOp) {H : ℕ} (A : Fin (2 ^ H) → DeMorganFormula k) :
    subformulaAt op A H (le_refl H) ⟨0, by simp⟩ =
      balTree op (2 ^ H) (Nat.one_le_pow H 2 (by omega)) A := by
  unfold subformulaAt
  congr 1
  ext j
  simp

lemma subformulaAt_zero {k : ℕ} (op : BinOp) {H : ℕ} (A : Fin (2 ^ H) → DeMorganFormula k)
    (idx : Fin (2 ^ (H - 0))) :
    subformulaAt op A 0 (Nat.zero_le H) idx = A ⟨idx.val, idx.isLt⟩ := by
  unfold subformulaAt
  simp [balTree]

lemma balTree_eq_of_ge_two {k : ℕ} (op : BinOp) (N : ℕ) (hN : 2 ≤ N)
    (A : Fin N → DeMorganFormula k) :
    balTree op N (by omega) A =
      .bin op
        (balTree op (N / 2) (by omega) (fun j => A ⟨j.val, by omega⟩))
        (balTree op (N - N / 2) (by omega) (fun j => A ⟨N / 2 + j.val, by omega⟩)) := by
  match N with
  | 0 | 1 => omega
  | n + 2 => conv_lhs => unfold balTree

lemma balTree_congr {k : ℕ} (op : BinOp) {N₁ N₂ : ℕ} (h : N₁ = N₂)
    (h₁ : 1 ≤ N₁) (h₂ : 1 ≤ N₂)
    (A₁ : Fin N₁ → DeMorganFormula k) (A₂ : Fin N₂ → DeMorganFormula k)
    (hA : ∀ (j : ℕ) (hj₁ : j < N₁) (hj₂ : j < N₂), A₁ ⟨j, hj₁⟩ = A₂ ⟨j, hj₂⟩) :
    balTree op N₁ h₁ A₁ = balTree op N₂ h₂ A₂ := by
  subst h
  congr 1
  funext j
  exact hA j.val j.isLt j.isLt

lemma balTree_pow_two_succ {k : ℕ} (op : BinOp) (h : ℕ) (A : Fin (2 ^ (h + 1)) → DeMorganFormula k) :
    balTree op (2 ^ (h + 1)) (Nat.one_le_pow (h + 1) 2 (by omega)) A =
      .bin op
        (balTree op (2 ^ h) (Nat.one_le_pow h 2 (by omega))
          (fun j => A ⟨j.val, by
            have := j.isLt; rw [pow_succ]; omega⟩))
        (balTree op (2 ^ h) (Nat.one_le_pow h 2 (by omega))
          (fun j => A ⟨2 ^ h + j.val, by
            have := j.isLt; rw [pow_succ]; omega⟩)) := by
  have hge2 : 2 ≤ 2 ^ (h + 1) := by
    rw [pow_succ]
    have := Nat.one_le_pow h 2 (by omega)
    omega
  have hdiv : 2 ^ (h + 1) / 2 = 2 ^ h := by
    rw [pow_succ, Nat.mul_div_cancel _ (by omega)]
  have hsub : 2 ^ (h + 1) - 2 ^ (h + 1) / 2 = 2 ^ h := by
    rw [hdiv, pow_succ]; omega
  rw [balTree_eq_of_ge_two op (2 ^ (h + 1)) hge2 A]
  congr 1
  · exact balTree_congr op hdiv _ _ _ _ fun j _ _ => rfl
  · exact balTree_congr op hsub _ _ _ _ fun j _ _ => by congr 1; apply Fin.ext; dsimp only; omega

/-- **Lemma 1 (Perfect Binary Tree Decomposition):** At every height `h + 1 ≤ H`, the node
`(h + 1, idx)` is the binary gate joining children `(h, 2*idx)` and `(h, 2*idx + 1)`. -/
lemma subformulaAt_succ {k : ℕ} (op : BinOp) {H : ℕ} (A : Fin (2 ^ H) → DeMorganFormula k)
    (h : ℕ) (hh : h + 1 ≤ H) (idx : Fin (2 ^ (H - (h + 1)))) :
    subformulaAt op A (h + 1) hh idx =
      .bin op
        (subformulaAt op A h (by omega) ⟨2 * idx.val, by
          have : 2 ^ (H - h) = 2 * 2 ^ (H - (h + 1)) := by
            rw [show H - h = (H - (h + 1)) + 1 by omega, pow_succ, mul_comm]
          have := idx.isLt; omega⟩)
        (subformulaAt op A h (by omega) ⟨2 * idx.val + 1, by
          have : 2 ^ (H - h) = 2 * 2 ^ (H - (h + 1)) := by
            rw [show H - h = (H - (h + 1)) + 1 by omega, pow_succ, mul_comm]
          have := idx.isLt; omega⟩) := by
  unfold subformulaAt
  rw [balTree_pow_two_succ]
  congr 1
  · congr 1
    funext j
    congr 1
    apply Fin.ext
    dsimp only
    rw [pow_succ]
    ring
  · congr 1
    funext j
    congr 1
    apply Fin.ext
    dsimp only
    rw [pow_succ]
    ring

/-- The interval of `2^h` leaf positions belonging to node `(h, idx)` in a `2^H`-leaf tree. -/
def blockSet (H h : ℕ) (idx : ℕ) : Finset (Fin (2 ^ H)) :=
  Finset.univ.filter fun pos : Fin (2 ^ H) =>
    idx * 2 ^ h ≤ pos.val ∧ pos.val < (idx + 1) * 2 ^ h

lemma card_blockSet (H h : ℕ) (hh : h ≤ H) (idx : Fin (2 ^ (H - h))) :
    (blockSet H h idx.val).card = 2 ^ h := by
  have hbij : (blockSet H h idx.val).card = (Finset.univ : Finset (Fin (2 ^ h))).card := by
    symm
    refine Finset.card_bij (fun j _ => ⟨idx.val * 2 ^ h + j.val, by
      have h1 : (idx.val + 1) * 2 ^ h ≤ 2 ^ (H - h) * 2 ^ h :=
        Nat.mul_le_mul_right (2 ^ h) idx.isLt
      rw [← pow_add, Nat.sub_add_cancel hh] at h1
      have h2 : idx.val * 2 ^ h + 2 ^ h = (idx.val + 1) * 2 ^ h := by ring
      omega⟩) ?_ ?_ ?_
    · intro j _
      simp only [blockSet, Finset.mem_filter, Finset.mem_univ, true_and]
      have hj := j.isLt
      have h2 : idx.val * 2 ^ h + 2 ^ h = (idx.val + 1) * 2 ^ h := by ring
      omega
    · intro j1 _ j2 _ heq
      have hv := congrArg Fin.val heq
      dsimp only at hv
      exact Fin.ext (by omega)
    · intro pos hpos
      simp only [blockSet, Finset.mem_filter, Finset.mem_univ, true_and] at hpos
      have h2 : idx.val * 2 ^ h + 2 ^ h = (idx.val + 1) * 2 ^ h := by ring
      refine ⟨⟨pos.val - idx.val * 2 ^ h, by omega⟩, Finset.mem_univ _, ?_⟩
      apply Fin.ext
      dsimp only
      omega
  rw [hbij, Finset.card_univ, Fintype.card_fin]

lemma blockSet_succ_eq_union (H h idx : ℕ) :
    blockSet H (h + 1) idx = blockSet H h (2 * idx) ∪ blockSet H h (2 * idx + 1) := by
  ext pos
  simp only [blockSet, Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_union]
  have h1 : idx * 2 ^ (h + 1) = (2 * idx) * 2 ^ h := by rw [pow_succ]; ring
  have h2 : (idx + 1) * 2 ^ (h + 1) = (2 * idx + 1 + 1) * 2 ^ h := by rw [pow_succ]; ring
  have h3 : (2 * idx) * 2 ^ h ≤ (2 * idx + 1) * 2 ^ h := Nat.mul_le_mul_right _ (by omega)
  have h4 : (2 * idx + 1) * 2 ^ h ≤ (2 * idx + 1 + 1) * 2 ^ h := Nat.mul_le_mul_right _ (by omega)
  rw [h1, h2]
  omega

lemma disjoint_blockSet_children (H h idx : ℕ) :
    Disjoint (blockSet H h (2 * idx)) (blockSet H h (2 * idx + 1)) := by
  rw [Finset.disjoint_left]
  intro pos h1 h2
  simp only [blockSet, Finset.mem_filter, Finset.mem_univ, true_and] at h1 h2
  omega

lemma blockSet_zero (H : ℕ) (idx : Fin (2 ^ (H - 0))) :
    blockSet H 0 idx.val = {⟨idx.val, idx.isLt⟩} := by
  ext pos
  simp only [blockSet, pow_zero, mul_one, Finset.mem_filter, Finset.mem_univ, true_and,
    Finset.mem_singleton]
  constructor
  · intro h; exact Fin.ext (by dsimp only; omega)
  · intro h; rw [h]; dsimp only; omega

lemma eval_subformulaAt_and {k : ℕ} {H : ℕ} (A : Fin (2 ^ H) → DeMorganFormula k)
    (h : ℕ) (hh : h ≤ H) (idx : Fin (2 ^ (H - h))) (x : Fin k → Bool) :
    (subformulaAt .and A h hh idx).eval x = true ↔
      ∀ pos ∈ blockSet H h idx.val, (A pos).eval x = true := by
  unfold subformulaAt
  rw [eval_balTree_and]
  constructor
  · intro hA pos hpos
    simp only [blockSet, Finset.mem_filter, Finset.mem_univ, true_and] at hpos
    have h2 : idx.val * 2 ^ h + 2 ^ h = (idx.val + 1) * 2 ^ h := by ring
    have := hA ⟨pos.val - idx.val * 2 ^ h, by omega⟩
    convert this using 3
    apply Fin.ext; dsimp only; omega
  · intro hA j
    apply hA
    simp only [blockSet, Finset.mem_filter, Finset.mem_univ, true_and]
    have hj := j.isLt
    have h2 : idx.val * 2 ^ h + 2 ^ h = (idx.val + 1) * 2 ^ h := by ring
    omega

/-! ### Lemma 2(1): Restriction & Support-Tree Properties -/

/-- Zeroing out coordinates outside `H` in a Boolean assignment `y`. -/
def maskInput {k : ℕ} (H : Finset (Fin k)) (y : Fin k → Bool) : Fin k → Bool :=
  fun j => if j ∈ H then y j else false

lemma eval_restrict {k : ℕ} (H : Finset (Fin k)) (g : DeMorganFormula k) (y : Fin k → Bool) :
    (g.restrict H).eval y = g.eval (maskInput H y) := by
  induction g with
  | const b => rfl
  | posLit i =>
    unfold DeMorganFormula.restrict maskInput
    split_ifs with hi <;> simp [DeMorganFormula.eval, hi]
  | negLit i =>
    unfold DeMorganFormula.restrict maskInput
    split_ifs with hi <;> simp [DeMorganFormula.eval, hi]
  | bin op l r ihl ihr =>
    cases op <;> simp [DeMorganFormula.restrict, DeMorganFormula.eval, ihl, ihr]

lemma restrict_restrict {k : ℕ} {H' H : Finset (Fin k)} (hsub : H' ⊆ H) (g : DeMorganFormula k) :
    (g.restrict H).restrict H' = g.restrict H' := by
  induction g with
  | const _ => rfl
  | posLit i =>
    unfold DeMorganFormula.restrict
    by_cases hi' : i ∈ H'
    · simp [hi', hsub hi', DeMorganFormula.restrict]
    · by_cases hi : i ∈ H <;> simp [hi, hi', DeMorganFormula.restrict]
  | negLit i =>
    unfold DeMorganFormula.restrict
    by_cases hi' : i ∈ H'
    · simp [hi', hsub hi', DeMorganFormula.restrict]
    · by_cases hi : i ∈ H <;> simp [hi, hi', DeMorganFormula.restrict]
  | bin op l r ihl ihr =>
    simp [DeMorganFormula.restrict, ihl, ihr]

lemma eval_eq_of_eq_on_supp {k : ℕ} (f : (Fin k → Bool) → Bool) (y₁ y₂ : Fin k → Bool)
    (heq : ∀ i ∈ funcSupp f, y₁ i = y₂ i) : f y₁ = f y₂ := by
  set D : Finset (Fin k) := Finset.univ.filter fun i => y₁ i ≠ y₂ i
  have hmain : ∀ (n : ℕ) (x₁ x₂ : Fin k → Bool),
      (Finset.univ.filter fun i => x₁ i ≠ x₂ i).card = n →
      (∀ i ∈ funcSupp f, x₁ i = x₂ i) → f x₁ = f x₂ := by
    intro n
    induction n with
    | zero =>
      intro x₁ x₂ h0 _
      have hsame : x₁ = x₂ := by
        ext i
        by_contra hne
        have hi : i ∈ Finset.univ.filter (fun j => x₁ j ≠ x₂ j) :=
          Finset.mem_filter.mpr ⟨Finset.mem_univ _, hne⟩
        rw [Finset.card_eq_zero] at h0
        rw [h0] at hi
        exact Finset.notMem_empty i hi
      rw [hsame]
    | succ n ih =>
      intro x₁ x₂ hcard hsupp
      have hne : (Finset.univ.filter fun i => x₁ i ≠ x₂ i).Nonempty :=
        Finset.card_pos.mp (by omega)
      rcases hne with ⟨j, hj⟩
      have hjne : x₁ j ≠ x₂ j := (Finset.mem_filter.mp hj).2
      have hj_not_supp : j ∉ funcSupp f := fun hmem => hjne (hsupp j hmem)
      have hflip_eq : f x₁ = f (flipBit x₁ j) := by
        by_contra hneq
        exact hj_not_supp (Finset.mem_filter.mpr ⟨Finset.mem_univ _, ⟨x₁, hneq⟩⟩)
      have hdiff_set :
          (Finset.univ.filter fun i => flipBit x₁ j i ≠ x₂ i) =
          (Finset.univ.filter fun i => x₁ i ≠ x₂ i).erase j := by
        ext i
        simp only [Finset.mem_erase, Finset.mem_filter, Finset.mem_univ, true_and]
        by_cases hij : i = j
        · subst hij
          simp only [flipBit, Function.update_self, ne_eq, not_true_eq_false, false_and, iff_false,
            Decidable.not_not]
          cases hx1 : x₁ i <;> cases hx2 : x₂ i <;> simp_all
        · simp [flipBit, hij]
      have hcard' : (Finset.univ.filter fun i => flipBit x₁ j i ≠ x₂ i).card = n := by
        rw [hdiff_set, Finset.card_erase_of_mem hj, hcard]
        omega
      have hsupp' : ∀ i ∈ funcSupp f, flipBit x₁ j i = x₂ i := by
        intro i hi
        have hij : i ≠ j := fun h => hj_not_supp (h ▸ hi)
        rw [flipBit, Function.update_of_ne hij]
        exact hsupp i hi
      exact hflip_eq.trans (ih (flipBit x₁ j) x₂ hcard' hsupp')
  exact hmain D.card y₁ y₂ rfl heq

lemma eval_restrict_supp {k : ℕ} (g : DeMorganFormula k) (y : Fin k → Bool) :
    (g.restrict g.supp).eval y = g.eval y := by
  rw [eval_restrict]
  apply eval_eq_of_eq_on_supp g.eval
  intro i hi
  change i ∈ g.supp at hi
  simp [maskInput, hi]

lemma supp_restrict_subset {k : ℕ} (H : Finset (Fin k)) (g : DeMorganFormula k) :
    (g.restrict H).supp ⊆ H := by
  intro i hi
  by_contra hiH
  rcases (Finset.mem_filter.mp hi).2 with ⟨y, hy⟩
  dsimp only at hy
  rw [eval_restrict, eval_restrict] at hy
  have hmask : maskInput H y = maskInput H (flipBit y i) := by
    ext j
    unfold maskInput flipBit
    by_cases hj : j ∈ H
    · have hji : j ≠ i := fun h => hiH (h ▸ hj)
      simp [hj, Function.update_of_ne hji]
    · simp [hj]
  rw [hmask] at hy
  exact hy rfl

lemma supp_restrict_self {k : ℕ} (g : DeMorganFormula k) :
    (g.restrict g.supp).supp = g.supp := by
  have hev : (g.restrict g.supp).eval = g.eval := funext (eval_restrict_supp g)
  change funcSupp (g.restrict g.supp).eval = funcSupp g.eval
  rw [hev]

lemma supp_bin_eq_union {k : ℕ} (op : BinOp) (l r : DeMorganFormula k) :
    let H := (DeMorganFormula.bin op l r).supp
    (l.restrict H).supp ∪ (r.restrict H).supp = H := by
  intro H
  apply Finset.Subset.antisymm
  · exact Finset.union_subset (supp_restrict_subset H l) (supp_restrict_subset H r)
  · intro i hi
    rcases (Finset.mem_filter.mp hi).2 with ⟨y, hy⟩
    have hy' : ((DeMorganFormula.bin op l r).restrict H).eval y ≠
        ((DeMorganFormula.bin op l r).restrict H).eval (flipBit y i) := by
      rwa [eval_restrict_supp, eval_restrict_supp]
    simp only [DeMorganFormula.restrict] at hy'
    by_cases hl : (l.restrict H).eval y ≠ (l.restrict H).eval (flipBit y i)
    · exact Finset.mem_union_left _ (Finset.mem_filter.mpr ⟨Finset.mem_univ _, ⟨y, hl⟩⟩)
    · push Not at hl
      have hr : (r.restrict H).eval y ≠ (r.restrict H).eval (flipBit y i) := by
        intro hr
        cases op <;> simp [DeMorganFormula.eval, hl, hr] at hy'
      exact Finset.mem_union_right _ (Finset.mem_filter.mpr ⟨Finset.mem_univ _, ⟨y, hr⟩⟩)

/-- **Lemma 2(1):** The root label of `S(g)` is `Supp(g)` for every DeMorgan formula `g`. -/
lemma supportTree_label {k : ℕ} (g : DeMorganFormula k) :
    (supportTree g).label = g.supp := by
  induction hn : g.size using Nat.strong_induction_on generalizing g with
  | ind n ih =>
    cases g with
    | const b =>
      unfold supportTree JoinTree.label DeMorganFormula.supp funcSupp
      ext i
      simp [DeMorganFormula.eval]
    | posLit i =>
      unfold supportTree JoinTree.label DeMorganFormula.supp funcSupp
      ext j
      simp only [Finset.mem_singleton, Finset.mem_filter, Finset.mem_univ, true_and]
      simp only [DeMorganFormula.eval, flipBit]
      constructor
      · rintro rfl
        exact ⟨fun _ => false, by simp⟩
      · rintro ⟨y, hy⟩
        by_contra hji
        rw [Function.update_of_ne (Ne.symm hji)] at hy
        exact hy rfl
    | negLit i =>
      unfold supportTree JoinTree.label DeMorganFormula.supp funcSupp
      ext j
      simp only [Finset.mem_singleton, Finset.mem_filter, Finset.mem_univ, true_and]
      simp only [DeMorganFormula.eval, flipBit]
      constructor
      · rintro rfl
        exact ⟨fun _ => false, by simp⟩
      · rintro ⟨y, hy⟩
        by_contra hji
        rw [Function.update_of_ne (Ne.symm hji)] at hy
        exact hy rfl
    | bin op l r =>
      unfold supportTree
      simp only [JoinTree.label]
      set H := (DeMorganFormula.bin op l r).supp
      have hl : (l.restrict H).size < n := by
        rw [← hn, DeMorganFormula.size_restrict, DeMorganFormula.size]; omega
      have hr : (r.restrict H).size < n := by
        rw [← hn, DeMorganFormula.size_restrict, DeMorganFormula.size]; omega
      rw [ih _ hl (l.restrict H) rfl, ih _ hr (r.restrict H) rfl]
      exact supp_bin_eq_union op l r

lemma strictSupportTree_label {k : ℕ} (g : DeMorganFormula k) :
    (strictSupportTree g).label = g.supp := by
  unfold strictSupportTree
  rw [strictify_label, supportTree_label]

lemma strictSupportTree_isStrict {k : ℕ} (g : DeMorganFormula k) :
    (strictSupportTree g).IsStrict :=
  strictify_isStrict (supportTree g)

lemma supportTree_restrict_supp {k : ℕ} (g : DeMorganFormula k) :
    supportTree (g.restrict g.supp) = supportTree g := by
  cases g with
  | const b => rfl
  | posLit i =>
    have hi : i ∈ (DeMorganFormula.posLit i).supp := by
      rw [← supportTree_label]
      simp [supportTree, JoinTree.label]
    simp [DeMorganFormula.restrict, hi]
  | negLit i =>
    have hi : i ∈ (DeMorganFormula.negLit i).supp := by
      rw [← supportTree_label]
      simp [supportTree, JoinTree.label]
    simp [DeMorganFormula.restrict, hi]
  | bin op l r =>
    set H := (DeMorganFormula.bin op l r).supp
    have hsupp : (DeMorganFormula.bin op (l.restrict H) (r.restrict H)).supp = H :=
      supp_restrict_self (DeMorganFormula.bin op l r)
    unfold DeMorganFormula.restrict
    conv_lhs => unfold supportTree
    conv_rhs => unfold supportTree
    simp only [hsupp, restrict_restrict (Finset.Subset.refl H)]
    rfl

/-! ### Exact Finite-Product Coordinate Probability Lemmas -/

/-- Exact probability of a coordinate-wise product event on uniform `Fin N → Fin m`. -/
lemma card_filter_pi_eq {N m : ℕ} (hm : 1 ≤ m) (S : Finset (Fin N))
    (A : Fin N → Finset (Fin m)) :
    ((Finset.univ.filter fun ι : Fin N → Fin m => ∀ pos ∈ S, ι pos ∈ A pos).card : ℝ) /
      ((m : ℝ) ^ N) =
      ∏ pos ∈ S, ((A pos).card : ℝ) / (m : ℝ) := by
  let B : Fin N → Finset (Fin m) := fun pos => if pos ∈ S then A pos else Finset.univ
  have hfilt : (Finset.univ.filter fun ι : Fin N → Fin m => ∀ pos ∈ S, ι pos ∈ A pos) =
      Fintype.piFinset B := by
    ext ι
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, Fintype.mem_piFinset, B]
    constructor
    · intro h pos
      split_ifs with hpos
      · exact h pos hpos
      · exact Finset.mem_univ _
    · intro h pos hpos
      have := h pos
      simpa [hpos] using this
  rw [hfilt, Fintype.card_piFinset]
  have hden : (m : ℝ) ^ N = ∏ _pos : Fin N, (m : ℝ) := by simp
  rw [hden, Nat.cast_prod, ← Finset.prod_div_distrib]
  have hcompl : ∀ pos : Fin N, pos ∉ S → ((B pos).card : ℝ) / (m : ℝ) = 1 := by
    intro pos hpos
    simp only [B, hpos, ↓reduceIte, Finset.card_univ, Fintype.card_fin]
    have hmR : (m : ℝ) ≠ 0 := by positivity
    exact div_self hmR
  rw [← Finset.prod_subset (Finset.subset_univ S) (fun pos _ hpos => hcompl pos hpos)]
  refine Finset.prod_congr rfl fun pos hpos => ?_
  simp [B, hpos]

/-- Proof-irrelevant filter membership on `Finset.univ` without re-synthesizing `DecidablePred`. -/
lemma mem_filter_univ_iff {α : Type*} [Fintype α] {p : α → Prop} {dp : DecidablePred p} {a : α} :
    a ∈ @Finset.filter α p dp Finset.univ ↔ p a := by
  simp only [Finset.mem_filter, Finset.mem_univ, true_and]

/-- Proof-irrelevant filter cardinality equality across arbitrary `DecidablePred` instances. -/
lemma card_filter_eq_of_iff {α : Type*} [Fintype α] {p q : α → Prop}
    {dp : DecidablePred p} {dq : DecidablePred q} (h : ∀ a, p a ↔ q a) :
    (@Finset.filter _ p dp Finset.univ).card = (@Finset.filter _ q dq Finset.univ).card := by
  congr 1; ext a; simp only [Finset.mem_filter, Finset.mem_univ, true_and]; exact h a

/-- Union bound for an existential child-level event on `SampleSpace t (gate op m hm children)`. -/
lemma probDt_exists_child_le {k : ℕ} (t : ℕ) (ht : 1 ≤ t) (op : BinOp) (m : ℕ) (hm : 1 ≤ m)
    (children : Fin m → AC0Formula k) (Q : (i : Fin m) → DeMorganFormula k → Prop)
    [inst : DecidablePred (fun ω : SampleSpace t (.gate op m hm children) =>
      ∃ i : Fin m, Q i (sampleFormula t ht (children i) (ω.1 i)))] :
    ((@Finset.filter _ _ inst Finset.univ).card : ℝ) /
      (Fintype.card (SampleSpace t (.gate op m hm children)) : ℝ) ≤
      ∑ i : Fin m, probDt t ht (children i) (Q i) := by
  let S : Fin m → Type := fun i => SampleSpace t (children i)
  let _ : ∀ i : Fin m, Fintype (S i) := fun i => instFintypeSampleSpace t (children i)
  have hdec : (@Finset.filter _ _ inst Finset.univ).card =
      (@Finset.filter (((i : Fin m) → S i) × (Fin (t * m) → Fin m))
        (fun ω => ∃ i : Fin m, Q i (sampleFormula t ht (children i) (ω.1 i)))
        (Classical.decPred _) Finset.univ).card :=
    @card_filter_eq_of_iff (((i : Fin m) → S i) × (Fin (t * m) → Fin m)) _ _ _ inst
      (Classical.decPred _) (fun _ => Iff.rfl)
  rw [hdec]
  change ((@Finset.filter (((i : Fin m) → S i) × (Fin (t * m) → Fin m))
      (fun ω => ∃ i : Fin m, Q i (sampleFormula t ht (children i) (ω.1 i)))
      (Classical.decPred _) Finset.univ).card : ℝ) /
    (Fintype.card (((i : Fin m) → S i) × (Fin (t * m) → Fin m)) : ℝ) ≤
    ∑ i : Fin m, probDt t ht (children i) (Q i)
  have hcardG : Fintype.card (((i : Fin m) → S i) × (Fin (t * m) → Fin m)) =
      (∏ i : Fin m, Fintype.card (S i)) * m ^ (t * m) := by
    rw [Fintype.card_prod, Fintype.card_pi, Fintype.card_fun, Fintype.card_fin, Fintype.card_fin]
  set E_c : Finset ((i : Fin m) → S i) :=
    Finset.univ.filter fun ωc => ∃ i : Fin m, Q i (sampleFormula t ht (children i) (ωc i))
  have hfilt : (@Finset.filter (((i : Fin m) → S i) × (Fin (t * m) → Fin m))
      (fun ω => ∃ i : Fin m, Q i (sampleFormula t ht (children i) (ω.1 i)))
      (Classical.decPred _) Finset.univ) =
      E_c ×ˢ (Finset.univ : Finset (Fin (t * m) → Fin m)) := by
    ext ⟨ωc, ι⟩
    simp [E_c]
  rw [hfilt, Finset.card_product, Finset.card_univ, Fintype.card_fun, Fintype.card_fin,
    Fintype.card_fin, hcardG]
  have hmpos : (0 : ℝ) < (m : ℝ) ^ (t * m) := by positivity
  have hPpos : (0 : ℝ) < ∏ i : Fin m, (Fintype.card (S i) : ℝ) :=
    Finset.prod_pos fun i _ => Nat.cast_pos.mpr (Fintype.card_pos (α := S i))
  push_cast
  rw [mul_div_mul_right _ _ (ne_of_gt hmpos)]
  have hsub : E_c ⊆ Finset.univ.biUnion (fun i : Fin m =>
      Finset.univ.filter fun ωc : (j : Fin m) → S j =>
        Q i (sampleFormula t ht (children i) (ωc i))) := by
    intro ωc hωc
    rcases (Finset.mem_filter.mp hωc).2 with ⟨i, hi⟩
    exact Finset.mem_biUnion.mpr ⟨i, Finset.mem_univ _, Finset.mem_filter.mpr ⟨Finset.mem_univ _, hi⟩⟩
  have hle_card : (E_c.card : ℝ) ≤
      ∑ i : Fin m, ((Finset.univ.filter fun ωc : (j : Fin m) → S j =>
        Q i (sampleFormula t ht (children i) (ωc i))).card : ℝ) := by
    exact_mod_cast le_trans (Finset.card_le_card hsub) Finset.card_biUnion_le
  calc (E_c.card : ℝ) / ∏ i : Fin m, (Fintype.card (S i) : ℝ)
      ≤ (∑ i : Fin m, ((Finset.univ.filter fun ωc : (j : Fin m) → S j =>
          Q i (sampleFormula t ht (children i) (ωc i))).card : ℝ)) /
          ∏ i : Fin m, (Fintype.card (S i) : ℝ) := by gcongr
    _ = ∑ i : Fin m, ((Finset.univ.filter fun ωc : (j : Fin m) → S j =>
          Q i (sampleFormula t ht (children i) (ωc i))).card : ℝ) /
          ∏ j : Fin m, (Fintype.card (S j) : ℝ) := Finset.sum_div _ _ _
    _ = ∑ i : Fin m, probDt t ht (children i) (Q i) := by
        refine Finset.sum_congr rfl fun i _ => ?_
        let B : (j : Fin m) → Finset (S j) := fun j =>
          if hji : j = i then
            hji ▸ (Finset.univ.filter fun s : S i => Q i (sampleFormula t ht (children i) s))
          else Finset.univ
        have hpi : (Finset.univ.filter fun ωc : (j : Fin m) → S j =>
            Q i (sampleFormula t ht (children i) (ωc i))) = Fintype.piFinset B := by
          ext ωc
          simp only [Finset.mem_filter, Finset.mem_univ, true_and, Fintype.mem_piFinset, B]
          constructor
          · intro h j
            split_ifs with hji
            · subst hji; simpa using h
            · exact Finset.mem_univ _
          · intro h
            have := h i
            simpa using this
        rw [hpi, Fintype.card_piFinset, Nat.cast_prod, ← Finset.prod_div_distrib]
        rw [Finset.prod_eq_single i]
        · simp only [B, ↓reduceDIte, probDt, S]
        · intro j _ hji
          simp only [B, hji, ↓reduceDIte, Finset.card_univ]
          exact div_self (Nat.cast_ne_zero.mpr (Fintype.card_pos (α := S j)).ne')
        · intro h; exact absurd (Finset.mem_univ i) h

/-- Marginal probability of an event depending ONLY on the root draw indices `ι`. -/
lemma probDt_of_index_event {k : ℕ} (t : ℕ) (_ht : 1 ≤ t) (op : BinOp) (m : ℕ) (hm : 1 ≤ m)
    (children : Fin m → AC0Formula k) (E : (Fin (t * m) → Fin m) → Prop)
    [inst1 : DecidablePred (fun ω : SampleSpace t (.gate op m hm children) => E ω.2)]
    [inst2 : DecidablePred E] :
    ((@Finset.filter _ _ inst1 Finset.univ).card : ℝ) /
      (Fintype.card (SampleSpace t (.gate op m hm children)) : ℝ) =
      ((@Finset.filter _ _ inst2 Finset.univ).card : ℝ) / ((m : ℝ) ^ (t * m)) := by
  let S : Fin m → Type := fun i => SampleSpace t (children i)
  let _ : ∀ i : Fin m, Fintype (S i) := fun i => instFintypeSampleSpace t (children i)
  have hdec1 : (@Finset.filter _ _ inst1 Finset.univ).card =
      (@Finset.filter (((i : Fin m) → S i) × (Fin (t * m) → Fin m))
        (fun ω => E ω.2) (Classical.decPred _) Finset.univ).card :=
    @card_filter_eq_of_iff (((i : Fin m) → S i) × (Fin (t * m) → Fin m)) _ _ _ inst1
      (Classical.decPred _) (fun _ => Iff.rfl)
  have hdec2 : (@Finset.filter _ _ inst2 Finset.univ).card =
      (@Finset.filter (Fin (t * m) → Fin m) E (Classical.decPred _) Finset.univ).card :=
    @card_filter_eq_of_iff (Fin (t * m) → Fin m) _ _ _ inst2 (Classical.decPred _) (fun _ => Iff.rfl)
  rw [hdec1, hdec2]
  change ((@Finset.filter (((i : Fin m) → S i) × (Fin (t * m) → Fin m))
      (fun ω => E ω.2) (Classical.decPred _) Finset.univ).card : ℝ) /
    (Fintype.card (((i : Fin m) → S i) × (Fin (t * m) → Fin m)) : ℝ) =
    ((@Finset.filter (Fin (t * m) → Fin m) E (Classical.decPred _) Finset.univ).card : ℝ) /
      ((m : ℝ) ^ (t * m))
  have hcardG : Fintype.card (((i : Fin m) → S i) × (Fin (t * m) → Fin m)) =
      Fintype.card ((i : Fin m) → S i) * m ^ (t * m) := by
    rw [Fintype.card_prod, Fintype.card_fun, Fintype.card_fin, Fintype.card_fin]
  have hfilt : (@Finset.filter (((i : Fin m) → S i) × (Fin (t * m) → Fin m))
      (fun ω => E ω.2) (Classical.decPred _) Finset.univ) =
      (Finset.univ : Finset ((i : Fin m) → S i)) ×ˢ
        (@Finset.filter (Fin (t * m) → Fin m) E (Classical.decPred _) Finset.univ) := by
    ext ⟨ωc, ι⟩
    simp
  rw [hfilt, Finset.card_product, Finset.card_univ, hcardG]
  have hpos : (0 : ℝ) < (Fintype.card ((i : Fin m) → S i) : ℝ) :=
    Nat.cast_pos.mpr (Fintype.card_pos)
  push_cast
  rw [mul_div_mul_left _ _ (ne_of_gt hpos)]

/-! ### Explicit Parameterized Counterexample Family `G(r)` (`r ≥ 8`, primary witness `r = 32`) -/

/-- The four monotone clauses on `k = 5` variables (`0..4` representing `x₁..x₅`):
- `0`: `C₁ = x₁ ∨ x₂ ∨ x₃`
- `1`: `C₂ = x₁ ∨ x₃`
- `2`: `C₃ = x₂ ∨ x₄`
- `3`: `C₄ = x₅` -/
def clauseFormula : Fin 4 → AC0Formula 5
  | ⟨0, _⟩ => .gate .or 3 (by omega) ![.posLit 0, .posLit 1, .posLit 2]
  | ⟨1, _⟩ => .gate .or 2 (by omega) ![.posLit 0, .posLit 2]
  | ⟨2, _⟩ => .gate .or 2 (by omega) ![.posLit 1, .posLit 3]
  | ⟨3, _⟩ => .posLit 4

/-- `K_B(r) := 2^r` (at `r = 32`: `2^32`). -/
def KB (r : ℕ) : ℕ := 2 ^ r

/-- `K_m(r) := 4 * 2^r - 2` (at `r = 32`: `2^34 - 2`). -/
def Km (r : ℕ) : ℕ := 4 * 2 ^ r - 2

/-- Fan-in `m(r) := 2^(K_m(r))`. -/
def fanIn (r : ℕ) : ℕ := 2 ^ Km r

/-- Count `B(r) := 2^(K_B(r))` of `C₂`-clauses. -/
def countB (r : ℕ) : ℕ := 2 ^ KB r

/-- Count `A(r) := 2^(K_m(r)) - 2^(K_B(r)) - 2` of `C₁`-clauses. -/
def countA (r : ℕ) : ℕ := fanIn r - countB r - 2

/-- Parameter `t(r) := 2^(r + 7)` (minimal allowed `2^5 * ⌈log₂(|G(r)| + 2)⌉`; at `r = 32`: `2^39`). -/
def paramT (r : ℕ) : ℕ := 2 ^ (r + 7)

/-- Outer binary tree height `H(r) := K_m(r) + r + 7` (`t(r) * m(r) = 2^(H(r))`). -/
def treeHeight (r : ℕ) : ℕ := Km r + r + 7

/-- Scale gap `R(r) := K_m(r) - K_B(r) = 3 * 2^r - 2`. -/
def scaleGap (r : ℕ) : ℕ := Km r - KB r

/-- Clause type assignment `Fin (fanIn r) → Fin 4` partitioning `[m]` into `I₁, I₂, I₃, I₄`
of exact cardinalities `A, B, 1, 1`. -/
def clauseTypeOf (r : ℕ) (i : Fin (fanIn r)) : Fin 4 :=
  if i.val < countA r then 0
  else if i.val < countA r + countB r then 1
  else if i.val < countA r + countB r + 1 then 2
  else 3

/-- The explicit depth-2, 5-variable monotone CNF counterexample `G(r)`. -/
def counterexampleG (r : ℕ) : AC0Formula 5 :=
  .gate .and (fanIn r) (Nat.one_le_pow (Km r) 2 (by omega))
    (fun i => clauseFormula (clauseTypeOf r i))

lemma param_basic_ineq {r : ℕ} (hr : 8 ≤ r) :
    256 ≤ KB r ∧
    KB r + 2 ≤ Km r ∧
    countB r + 2 < fanIn r ∧
    countA r + countB r + 2 = fanIn r ∧
    1 ≤ countA r := by
  have hKB : 256 ≤ KB r := by
    unfold KB
    calc 256 = 2 ^ 8 := by norm_num
      _ ≤ 2 ^ r := Nat.pow_le_pow_right (by omega) hr
  have hKm : KB r + 2 ≤ Km r := by
    have hKB' : 256 ≤ 2 ^ r := hKB
    unfold KB Km
    omega
  have hB2_lt : countB r + 2 < fanIn r := by
    unfold countB fanIn
    have hpow : 2 ^ (KB r + 2) ≤ 2 ^ Km r := Nat.pow_le_pow_right (by omega) hKm
    have h4 : 2 ^ (KB r + 2) = 4 * 2 ^ KB r := by rw [pow_add]; ring
    have hpos : 2 ≤ 2 ^ KB r := by
      calc 2 = 2 ^ 1 := by norm_num
        _ ≤ 2 ^ KB r := Nat.pow_le_pow_right (by omega) (by omega)
    omega
  have hsum : countA r + countB r + 2 = fanIn r := by
    unfold countA
    omega
  have hA1 : 1 ≤ countA r := by
    unfold countA
    omega
  exact ⟨hKB, hKm, hB2_lt, hsum, hA1⟩

lemma card_clauseTypeOf {r : ℕ} (hr : 8 ≤ r) :
    (Finset.univ.filter fun i : Fin (fanIn r) => clauseTypeOf r i = 0).card = countA r ∧
    (Finset.univ.filter fun i : Fin (fanIn r) => clauseTypeOf r i = 1).card = countB r ∧
    (Finset.univ.filter fun i : Fin (fanIn r) => clauseTypeOf r i = 2).card = 1 ∧
    (Finset.univ.filter fun i : Fin (fanIn r) => clauseTypeOf r i = 3).card = 1 := by
  obtain ⟨_, _, _, hsum, _⟩ := param_basic_ineq hr
  refine ⟨?_, ?_, ?_, ?_⟩
  · have hbij : (Finset.univ.filter fun i : Fin (fanIn r) => clauseTypeOf r i = 0).card =
        (Finset.range (countA r)).card := by
      refine Finset.card_bij (fun i _ => i.val) ?_ ?_ ?_
      · intro i hi
        have h0 := (Finset.mem_filter.mp hi).2
        simp only [clauseTypeOf] at h0
        split_ifs at h0 with hlt
        · exact Finset.mem_range.mpr hlt
        all_goals exact absurd h0 (by decide)
      · intro i1 _ i2 _ h; exact Fin.ext h
      · intro j hj
        have hlt := Finset.mem_range.mp hj
        refine ⟨⟨j, by omega⟩, ?_, rfl⟩
        simp [clauseTypeOf, hlt]
    rw [hbij, Finset.card_range]
  · have hbij : (Finset.univ.filter fun i : Fin (fanIn r) => clauseTypeOf r i = 1).card =
        (Finset.Ico (countA r) (countA r + countB r)).card := by
      refine Finset.card_bij (fun i _ => i.val) ?_ ?_ ?_
      · intro i hi
        have h1 := (Finset.mem_filter.mp hi).2
        simp only [clauseTypeOf] at h1
        split_ifs at h1 with ha hb
        · exact absurd h1 (by decide)
        · exact Finset.mem_Ico.mpr ⟨by omega, hb⟩
        all_goals exact absurd h1 (by decide)
      · intro i1 _ i2 _ h; exact Fin.ext h
      · intro j hj
        rcases Finset.mem_Ico.mp hj with ⟨hge, hlt⟩
        refine ⟨⟨j, by omega⟩, ?_, rfl⟩
        simp [clauseTypeOf, show ¬ j < countA r by omega, hlt]
    rw [hbij, Nat.card_Ico]; omega
  · have hset : (Finset.univ.filter fun i : Fin (fanIn r) => clauseTypeOf r i = 2) =
        {⟨countA r + countB r, by omega⟩} := by
      ext i
      simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_singleton]
      dsimp only [clauseTypeOf]
      constructor
      · intro h2
        split_ifs at h2 with ha hb hc
        · exact absurd h2 (by decide)
        · exact absurd h2 (by decide)
        · exact Fin.ext (by dsimp only; omega)
        · exact absurd h2 (by decide)
      · rintro rfl
        have h1 : ¬ (countA r + countB r < countA r) := by omega
        have h3 : countA r + countB r < countA r + countB r + 1 := by omega
        simp [h1, h3]
    rw [hset, Finset.card_singleton]
  · have hset : (Finset.univ.filter fun i : Fin (fanIn r) => clauseTypeOf r i = 3) =
        {⟨countA r + countB r + 1, by omega⟩} := by
      ext i
      simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_singleton]
      dsimp only [clauseTypeOf]
      constructor
      · intro h3
        split_ifs at h3 with ha hb hc
        · exact absurd h3 (by decide)
        · exact absurd h3 (by decide)
        · exact absurd h3 (by decide)
        · have hi := i.isLt
          exact Fin.ext (by dsimp only; omega)
      · rintro rfl
        have h1 : ¬ (countA r + countB r + 1 < countA r) := by omega
        have h2 : ¬ (countA r + countB r + 1 < countA r + countB r) := by omega
        simp [h1, h2]
    rw [hset, Finset.card_singleton]

lemma counterexampleG_depth {r : ℕ} (_hr : 8 ≤ r) : (counterexampleG r).depth ≤ 2 := by
  unfold counterexampleG AC0Formula.depth
  dsimp only
  suffices h : Finset.univ.sup (fun i : Fin (fanIn r) => (clauseFormula (clauseTypeOf r i)).depth) ≤ 1 by
    omega
  refine Finset.sup_le fun i _ => ?_
  generalize clauseTypeOf r i = c
  fin_cases c <;> decide

lemma counterexampleG_leafCount {r : ℕ} (hr : 8 ≤ r) :
    (counterexampleG r).leafCount = 3 * fanIn r - countB r - 3 := by
  obtain ⟨_, _, hB2_lt, hsum, _⟩ := param_basic_ineq hr
  obtain ⟨hc0, hc1, hc2, hc3⟩ := card_clauseTypeOf hr
  unfold counterexampleG AC0Formula.leafCount
  have hcl : ∀ c : Fin 4, (clauseFormula c).leafCount =
      match c with | ⟨0, _⟩ => 3 | ⟨1, _⟩ => 2 | ⟨2, _⟩ => 2 | ⟨3, _⟩ => 1 := by
    intro c; fin_cases c <;> decide
  have hpart := Finset.sum_fiberwise_of_maps_to
    (s := (Finset.univ : Finset (Fin (fanIn r))))
    (t := (Finset.univ : Finset (Fin 4)))
    (g := clauseTypeOf r)
    (f := fun i => (clauseFormula (clauseTypeOf r i)).leafCount)
    (fun _ _ => Finset.mem_univ _)
  rw [← hpart]
  have hterm : ∀ c : Fin 4,
      ∑ i ∈ Finset.univ.filter (fun i : Fin (fanIn r) => clauseTypeOf r i = c),
        (clauseFormula (clauseTypeOf r i)).leafCount =
      (Finset.univ.filter (fun i : Fin (fanIn r) => clauseTypeOf r i = c)).card *
        (clauseFormula c).leafCount := by
    intro c
    have hcongr : ∀ i ∈ Finset.univ.filter (fun i : Fin (fanIn r) => clauseTypeOf r i = c),
        (clauseFormula (clauseTypeOf r i)).leafCount = (clauseFormula c).leafCount := by
      intro i hi; rw [(Finset.mem_filter.mp hi).2]
    rw [Finset.sum_congr rfl hcongr, Finset.sum_const, smul_eq_mul]
  simp_rw [hterm]
  rw [Fin.sum_univ_four]
  simp only [hc0, hc1, hc2, hc3, hcl]
  omega

lemma counterexampleG_clog_and_paramT {r : ℕ} (hr : 8 ≤ r) :
    Nat.clog 2 ((counterexampleG r).leafCount + 2) = Km r + 2 ∧
    paramT r = 2 ^ 5 * Nat.clog 2 ((counterexampleG r).leafCount + 2) ∧
    paramT r * fanIn r = 2 ^ treeHeight r := by
  obtain ⟨_, _, hB2_lt, _, _⟩ := param_basic_ineq hr
  have hlc := counterexampleG_leafCount hr
  have hgt : 2 ^ (Km r + 1) < (counterexampleG r).leafCount + 2 := by
    rw [hlc]
    have hpow : 2 ^ (Km r + 1) = 2 * fanIn r := by unfold fanIn; rw [pow_succ]; ring
    omega
  have hle : (counterexampleG r).leafCount + 2 ≤ 2 ^ (Km r + 2) := by
    rw [hlc]
    have hpow : 2 ^ (Km r + 2) = 4 * fanIn r := by unfold fanIn; rw [pow_add]; ring
    omega
  have hclog : Nat.clog 2 ((counterexampleG r).leafCount + 2) = Km r + 2 := by
    apply le_antisymm
    · exact Nat.clog_le_of_le_pow hle
    · by_contra hlt
      have hle' : Nat.clog 2 ((counterexampleG r).leafCount + 2) ≤ Km r + 1 := by omega
      have hpow_le : (counterexampleG r).leafCount + 2 ≤ 2 ^ (Km r + 1) :=
        le_trans (Nat.le_pow_clog (by omega : 1 < 2) _) (Nat.pow_le_pow_right (by omega) hle')
      omega
  have ht_eq : paramT r = 2 ^ 5 * Nat.clog 2 ((counterexampleG r).leafCount + 2) := by
    rw [hclog]
    unfold paramT Km
    have h1 : 4 * 2 ^ r - 2 + 2 = 2 ^ 2 * 2 ^ r := by
      have : 2 ≤ 4 * 2 ^ r := by
        have := Nat.one_le_pow r 2 (by omega)
        omega
      omega
    rw [h1, ← pow_add, ← pow_add]
    congr 1; ring
  have hN_eq : paramT r * fanIn r = 2 ^ treeHeight r := by
    unfold paramT fanIn treeHeight
    rw [← pow_add]
    congr 1; ring
  exact ⟨hclog, ht_eq, hN_eq⟩

/-! ### Lemma 3: Exact Support Table of Clause-Type Subsets (Verified by Kernel `decide`) -/

/-- Exact Boolean function of each clause type `0..3`. -/
def clauseFn : Fin 4 → (Fin 5 → Bool) → Bool
  | ⟨0, _⟩, x => x 0 || x 1 || x 2
  | ⟨1, _⟩, x => x 0 || x 2
  | ⟨2, _⟩, x => x 1 || x 3
  | ⟨3, _⟩, x => x 4

/-- Conjunction `F_M = ⋀_{c ∈ M} C_c` for a subset `M ⊆ {0, 1, 2, 3}`. -/
def conjFn (M : Finset (Fin 4)) (x : Fin 5 → Bool) : Bool :=
  decide (∀ c ∈ M, clauseFn c x = true)

lemma eval_clauseFormula (c : Fin 4) (x : Fin 5 → Bool) :
    (clauseFormula c).eval x = clauseFn c x := by
  fin_cases c
  · simp [clauseFormula, clauseFn, AC0Formula.eval, Fin.exists_fin_succ, Bool.or_assoc]
  · simp [clauseFormula, clauseFn, AC0Formula.eval, Fin.exists_fin_succ]
  · simp [clauseFormula, clauseFn, AC0Formula.eval, Fin.exists_fin_succ]
  · simp [clauseFormula, clauseFn, AC0Formula.eval]

/-- Fast tuple representation of `Fin 5 → Bool` so kernel `decide` avoids `Fintype.piFinset`. -/
def bits5 (b0 b1 b2 b3 b4 : Bool) : Fin 5 → Bool
  | ⟨0, _⟩ => b0
  | ⟨1, _⟩ => b1
  | ⟨2, _⟩ => b2
  | ⟨3, _⟩ => b3
  | ⟨4, _⟩ => b4

lemma bits5_of_fun (y : Fin 5 → Bool) : bits5 (y 0) (y 1) (y 2) (y 3) (y 4) = y := by
  ext i; fin_cases i <;> rfl

lemma mem_funcSupp_iff_bits5 (f : (Fin 5 → Bool) → Bool) (i : Fin 5) :
    i ∈ funcSupp f ↔
      ∃ b0 b1 b2 b3 b4 : Bool, f (bits5 b0 b1 b2 b3 b4) ≠ f (flipBit (bits5 b0 b1 b2 b3 b4) i) := by
  simp only [funcSupp, Finset.mem_filter, Finset.mem_univ, true_and]
  constructor
  · rintro ⟨y, hy⟩
    refine ⟨y 0, y 1, y 2, y 3, y 4, ?_⟩
    rwa [bits5_of_fun]
  · rintro ⟨b0, b1, b2, b3, b4, h⟩
    exact ⟨bits5 b0 b1 b2 b3 b4, h⟩

/-- Fast bit-tuple representation of `M : Finset (Fin 4)` for instant kernel `decide`. -/
def finset4OfBits (m0 m1 m2 m3 : Bool) : Finset (Fin 4) :=
  (if m0 then ({0} : Finset (Fin 4)) else ∅) ∪
  (if m1 then ({1} : Finset (Fin 4)) else ∅) ∪
  (if m2 then ({2} : Finset (Fin 4)) else ∅) ∪
  (if m3 then ({3} : Finset (Fin 4)) else ∅)

lemma mem_ite_singleton {α : Type*} [DecidableEq α] (p : Prop) [Decidable p] (a b : α) :
    a ∈ (if p then ({b} : Finset α) else ∅) ↔ p ∧ a = b := by
  split_ifs with hp <;> simp [hp]

lemma finset4OfBits_eq (M : Finset (Fin 4)) :
    finset4OfBits (decide ((0 : Fin 4) ∈ M)) (decide ((1 : Fin 4) ∈ M))
      (decide ((2 : Fin 4) ∈ M)) (decide ((3 : Fin 4) ∈ M)) = M := by
  ext c
  fin_cases c <;>
    simp [finset4OfBits, mem_ite_singleton]

def hasFlip5 (f : (Fin 5 → Bool) → Bool) (i : Fin 5) : Bool :=
  decide (∃ b0 b1 b2 b3 b4 : Bool,
    f (bits5 b0 b1 b2 b3 b4) ≠ f (flipBit (bits5 b0 b1 b2 b3 b4) i))

def fastSupp (f : (Fin 5 → Bool) → Bool) : Finset (Fin 5) :=
  (if hasFlip5 f 0 then ({0} : Finset (Fin 5)) else ∅) ∪
  (if hasFlip5 f 1 then ({1} : Finset (Fin 5)) else ∅) ∪
  (if hasFlip5 f 2 then ({2} : Finset (Fin 5)) else ∅) ∪
  (if hasFlip5 f 3 then ({3} : Finset (Fin 5)) else ∅) ∪
  (if hasFlip5 f 4 then ({4} : Finset (Fin 5)) else ∅)

lemma funcSupp_eq_fastSupp (f : (Fin 5 → Bool) → Bool) : funcSupp f = fastSupp f := by
  ext i
  rw [mem_funcSupp_iff_bits5]
  fin_cases i <;>
    (conv_rhs =>
      simp only [fastSupp, Finset.mem_union, mem_ite_singleton, Fin.ext_iff]
      norm_num
      simp only [hasFlip5, decide_eq_true_eq]) <;>
    rfl

lemma conjFn_eq_bits (m0 m1 m2 m3 : Bool) :
    conjFn (finset4OfBits m0 m1 m2 m3) =
      fun x => ((!m0 || clauseFn 0 x) && (!m1 || clauseFn 1 x) &&
                (!m2 || clauseFn 2 x) && (!m3 || clauseFn 3 x)) := by
  funext x
  cases m0 <;> cases m1 <;> cases m2 <;> cases m3 <;>
    simp [conjFn, finset4OfBits, Bool.and_assoc]

lemma eval_counterexampleG {r : ℕ} (hr : 8 ≤ r) (x : Fin 5 → Bool) :
    (counterexampleG r).eval x = conjFn Finset.univ x := by
  obtain ⟨hc0, hc1, hc2, hc3⟩ := card_clauseTypeOf hr
  obtain ⟨_, _, _, _, hA1⟩ := param_basic_ineq hr
  have hsurj : ∀ c : Fin 4, ∃ i : Fin (fanIn r), clauseTypeOf r i = c := by
    intro c
    fin_cases c
    · obtain ⟨i, hi⟩ := Finset.card_pos.mp (by omega : 0 < (Finset.univ.filter fun i : Fin (fanIn r) => clauseTypeOf r i = 0).card)
      exact ⟨i, (Finset.mem_filter.mp hi).2⟩
    · obtain ⟨i, hi⟩ := Finset.card_pos.mp (by
        rw [hc1]; exact Nat.one_le_pow _ 2 (by omega))
      exact ⟨i, (Finset.mem_filter.mp hi).2⟩
    · obtain ⟨i, hi⟩ := Finset.card_pos.mp (by omega : 0 < (Finset.univ.filter fun i : Fin (fanIn r) => clauseTypeOf r i = 2).card)
      exact ⟨i, (Finset.mem_filter.mp hi).2⟩
    · obtain ⟨i, hi⟩ := Finset.card_pos.mp (by omega : 0 < (Finset.univ.filter fun i : Fin (fanIn r) => clauseTypeOf r i = 3).card)
      exact ⟨i, (Finset.mem_filter.mp hi).2⟩
  unfold counterexampleG AC0Formula.eval conjFn
  simp only [eval_clauseFormula, decide_eq_decide]
  constructor
  · intro h c _
    rcases hsurj c with ⟨i, rfl⟩
    exact h i
  · intro h i
    exact h (clauseTypeOf r i) (Finset.mem_univ _)

/-- Full support `Supp(G(r)) = [5]` (Section 2.3). -/
lemma counterexampleG_supp {r : ℕ} (hr : 8 ≤ r) : (counterexampleG r).supp = Finset.univ := by
  unfold AC0Formula.supp
  have hev : (counterexampleG r).eval = conjFn Finset.univ := funext (eval_counterexampleG hr)
  rw [hev, funcSupp_eq_fastSupp]
  have huniv : (Finset.univ : Finset (Fin 4)) = finset4OfBits true true true true := by decide
  rw [huniv]
  simp only [conjFn_eq_bits]
  decide

/-- The two key child supports `H₁ = {0, 1, 2, 3}` (`{1,2,3,4}`) and `H₂ = {0, 2, 4}` (`{1,3,5}`). -/
def H1 : Finset (Fin 5) := {0, 1, 2, 3}
def H2 : Finset (Fin 5) := {0, 2, 4}

/-- **Lemma 3 (Support Table — Kernel-Verified Across All 16 Subsets `M ⊆ {C₁,C₂,C₃,C₄}`):**
1. Singleton subsets never have support `[5]`, `H₁`, or `H₂`.
2. `Supp(F_M) = [5]` implies `{C₃, C₄} ⊆ M`, and `{C₁, C₂, C₃, C₄}` has support `[5]`.
3. `Supp(F_{0,1,2}) = H₁`, `Supp(F_{0,1,3}) = H₂`.
4. For `M ⊆ {C₁, C₂, C₃}` (`{0, 1, 2}`): `Supp(F_M) = H₁` iff `C₃ ∈ M` and `M ∩ {C₁, C₂} ≠ ∅`,
   `Supp(F_{C₃}) = {1, 3}`, `Supp(F_{C₁}) = {0, 1, 2}`.
5. Under `H₂`-restriction for nonempty `M ⊆ {C₁, C₂, C₄}` (`{0, 1, 3}`):
   - if `M ⊆ {0, 1}`: support is `{0, 2}`;
   - if `M = {3}`: support is `{4}`;
   - if `3 ∈ M` and `(0 ∈ M ∨ 1 ∈ M)`: support is `H₂`. -/
lemma lemma3_singleton_not_full :
    ∀ c : Fin 4, funcSupp (conjFn {c}) ≠ Finset.univ := by
  intro c
  rw [funcSupp_eq_fastSupp]
  fin_cases c
  · change fastSupp (conjFn {0}) ≠ Finset.univ
    have h : ({0} : Finset (Fin 4)) = finset4OfBits true false false false := by decide
    rw [h, conjFn_eq_bits]; decide
  · change fastSupp (conjFn {1}) ≠ Finset.univ
    have h : ({1} : Finset (Fin 4)) = finset4OfBits false true false false := by decide
    rw [h, conjFn_eq_bits]; decide
  · change fastSupp (conjFn {2}) ≠ Finset.univ
    have h : ({2} : Finset (Fin 4)) = finset4OfBits false false true false := by decide
    rw [h, conjFn_eq_bits]; decide
  · change fastSupp (conjFn {3}) ≠ Finset.univ
    have h : ({3} : Finset (Fin 4)) = finset4OfBits false false false true := by decide
    rw [h, conjFn_eq_bits]; decide

lemma lemma3_full_supp_imp :
    ∀ M : Finset (Fin 4), funcSupp (conjFn M) = Finset.univ →
      (2 : Fin 4) ∈ M ∧ (3 : Fin 4) ∈ M := by
  intro M
  rw [← finset4OfBits_eq M, funcSupp_eq_fastSupp]
  generalize decide ((0 : Fin 4) ∈ M) = m0
  generalize decide ((1 : Fin 4) ∈ M) = m1
  generalize decide ((2 : Fin 4) ∈ M) = m2
  generalize decide ((3 : Fin 4) ∈ M) = m3
  simp only [conjFn_eq_bits]
  revert m0 m1 m2 m3
  decide

lemma lemma3_full_set_supp :
    funcSupp (conjFn {0, 1, 2, 3}) = Finset.univ := by
  rw [funcSupp_eq_fastSupp]
  have h : ({0, 1, 2, 3} : Finset (Fin 4)) = finset4OfBits true true true true := by decide
  rw [h]; simp only [conjFn_eq_bits]; decide

lemma lemma3_uL_uR_supp :
    funcSupp (conjFn {0, 1, 2}) = H1 ∧ funcSupp (conjFn {0, 1, 3}) = H2 := by
  rw [funcSupp_eq_fastSupp, funcSupp_eq_fastSupp]
  have h1 : ({0, 1, 2} : Finset (Fin 4)) = finset4OfBits true true true false := by decide
  have h2 : ({0, 1, 3} : Finset (Fin 4)) = finset4OfBits true true false true := by decide
  rw [h1, h2]; simp only [conjFn_eq_bits]; decide

lemma lemma3_step2_table :
    ∀ M : Finset (Fin 4), M.Nonempty → M ⊆ {0, 1, 2} →
      (funcSupp (fun y => conjFn M (maskInput H1 y)) = H1 ↔
        (2 : Fin 4) ∈ M ∧ ((0 : Fin 4) ∈ M ∨ (1 : Fin 4) ∈ M)) ∧
      (M = {2} → funcSupp (fun y => conjFn M (maskInput H1 y)) = {1, 3}) ∧
      (M = {0} → funcSupp (fun y => conjFn M (maskInput H1 y)) = {0, 1, 2}) ∧
      (∀ c : Fin 4, M = {c} → funcSupp (fun y => conjFn M (maskInput H1 y)) ≠ H1) := by
  intro M
  rw [← finset4OfBits_eq M, funcSupp_eq_fastSupp]
  generalize decide ((0 : Fin 4) ∈ M) = m0
  generalize decide ((1 : Fin 4) ∈ M) = m1
  generalize decide ((2 : Fin 4) ∈ M) = m2
  generalize decide ((3 : Fin 4) ∈ M) = m3
  simp only [conjFn_eq_bits]
  revert m0 m1 m2 m3
  decide

lemma lemma3_step3_table :
    ∀ M : Finset (Fin 4), M.Nonempty → M ⊆ {0, 1, 3} →
      (M ⊆ {0, 1} → funcSupp (fun y => conjFn M (maskInput H2 y)) = {0, 2}) ∧
      (M = {3} → funcSupp (fun y => conjFn M (maskInput H2 y)) = {4}) ∧
      ((3 : Fin 4) ∈ M → ((0 : Fin 4) ∈ M ∨ (1 : Fin 4) ∈ M) →
        funcSupp (fun y => conjFn M (maskInput H2 y)) = H2) := by
  intro M
  rw [← finset4OfBits_eq M, funcSupp_eq_fastSupp]
  generalize decide ((0 : Fin 4) ∈ M) = m0
  generalize decide ((1 : Fin 4) ∈ M) = m1
  generalize decide ((2 : Fin 4) ∈ M) = m2
  generalize decide ((3 : Fin 4) ∈ M) = m3
  simp only [conjFn_eq_bits]
  revert m0 m1 m2 m3
  decide

/-! ### Lemma 2(2): Child-Equivalence Event `E_equiv` and Probability Bound -/

/-- The child-equivalence event `E_equiv := ∀ i ∈ [m], g_i ≡ G_i`. -/
def Eequiv {r : ℕ} (ω : SampleSpace (paramT r) (counterexampleG r)) : Prop :=
  ∀ i : Fin (fanIn r),
    FuncEquiv (sampleFormula (paramT r) (Nat.one_le_pow _ 2 (by omega))
      (clauseFormula (clauseTypeOf r i)) (ω.1 i))
      (clauseFormula (clauseTypeOf r i))

/-- Generic coupon-collector upper bound for a positive-literal OR clause of fan-in `m ∈ {2, 3}`. -/
lemma probDt_or_posLits_not_equiv (t : ℕ) (ht : 1 ≤ t) (m : ℕ) (hm : 1 ≤ m)
    (v : Fin m → Fin 5) :
    probDt t ht (.gate .or m hm (fun a => .posLit (v a)))
      (fun g => ¬ FuncEquiv g (.gate .or m hm (fun a => .posLit (v a)))) ≤
      (m : ℝ) * (((((m - 1 : ℕ) : ℝ) / (m : ℝ)) ^ m) ^ t) := by
  let G : AC0Formula 5 := .gate .or m hm (fun a => .posLit (v a))
  have hsub : ∀ ω : SampleSpace t G,
      ¬ FuncEquiv (sampleFormula t ht G ω) G →
      ∃ a : Fin m, ∀ j : Fin (t * m), ω.2 j ≠ a := by
    rintro ⟨ωc, ι⟩ hne
    by_contra hall
    push Not at hall
    apply hne
    intro x
    change (balTree .or (t * m) (Nat.mul_pos ht hm)
      (fun j => sampleFormula t ht (.posLit (v (ι j))) (ωc (ι j)))).eval x =
      decide (∃ a : Fin m, (AC0Formula.posLit (v a)).eval x = true)
    apply Bool.eq_iff_iff.mpr
    rw [eval_balTree_or, decide_eq_true_eq]
    constructor
    · rintro ⟨j, hj⟩
      exact ⟨ι j, by simpa [sampleFormula, DeMorganFormula.eval, AC0Formula.eval] using hj⟩
    · rintro ⟨a, ha⟩
      rcases hall a with ⟨j, hj⟩
      refine ⟨j, ?_⟩
      dsimp only at hj
      rw [hj]
      simpa [sampleFormula, DeMorganFormula.eval, AC0Formula.eval] using ha
  have hle1 : probDt t ht G (fun g => ¬ FuncEquiv g G) ≤
      ((Finset.univ.filter fun ι : Fin (t * m) → Fin m =>
          ∃ a : Fin m, ∀ j : Fin (t * m), ι j ≠ a).card : ℝ) / ((m : ℝ) ^ (t * m)) := by
    rw [← probDt_of_index_event t ht .or m hm (fun a => .posLit (v a))
      (fun ι => ∃ a : Fin m, ∀ j : Fin (t * m), ι j ≠ a)]
    unfold probDt
    dsimp only [G]
    gcongr with ω
    exact hsub ω
  have hunion :
      ((Finset.univ.filter fun ι : Fin (t * m) → Fin m =>
          ∃ a : Fin m, ∀ j : Fin (t * m), ι j ≠ a).card : ℝ) / ((m : ℝ) ^ (t * m)) ≤
      ∑ a : Fin m, ((Finset.univ.filter fun ι : Fin (t * m) → Fin m =>
          ∀ j ∈ (Finset.univ : Finset (Fin (t * m))), ι j ∈ (Finset.univ.erase a)).card : ℝ) /
          ((m : ℝ) ^ (t * m)) := by
    rw [← Finset.sum_div]
    gcongr
    have hs : (Finset.univ.filter fun ι : Fin (t * m) → Fin m =>
        ∃ a : Fin m, ∀ j : Fin (t * m), ι j ≠ a) ⊆
        Finset.univ.biUnion (fun a : Fin m =>
          Finset.univ.filter fun ι : Fin (t * m) → Fin m =>
            ∀ j ∈ (Finset.univ : Finset (Fin (t * m))), ι j ∈ (Finset.univ.erase a)) := by
      intro ι hι
      rcases (Finset.mem_filter.mp hι).2 with ⟨a, ha⟩
      exact Finset.mem_biUnion.mpr ⟨a, Finset.mem_univ _, Finset.mem_filter.mpr
        ⟨Finset.mem_univ _, fun j _ => Finset.mem_erase.mpr ⟨ha j, Finset.mem_univ _⟩⟩⟩
    exact_mod_cast le_trans (Finset.card_le_card hs) Finset.card_biUnion_le
  have hterm : ∀ a : Fin m,
      ((Finset.univ.filter fun ι : Fin (t * m) → Fin m =>
          ∀ j ∈ (Finset.univ : Finset (Fin (t * m))), ι j ∈ (Finset.univ.erase a)).card : ℝ) /
          ((m : ℝ) ^ (t * m)) = ((((m - 1 : ℕ) : ℝ) / (m : ℝ)) ^ m) ^ t := by
    intro a
    rw [card_filter_pi_eq hm Finset.univ (fun _ => Finset.univ.erase a)]
    simp only [Finset.card_erase_of_mem (Finset.mem_univ a), Finset.card_univ, Fintype.card_fin,
      Finset.prod_const]
    rw [← pow_mul, mul_comm]
  calc probDt t ht G (fun g => ¬ FuncEquiv g G) ≤ _ := le_trans hle1 hunion
    _ = ∑ _a : Fin m, ((((m - 1 : ℕ) : ℝ) / (m : ℝ)) ^ m) ^ t :=
        Finset.sum_congr rfl fun a _ => hterm a
    _ = (m : ℝ) * (((((m - 1 : ℕ) : ℝ) / (m : ℝ)) ^ m) ^ t) := by
        simp [Finset.sum_const, nsmul_eq_mul]

lemma probDt_clause_not_equiv (t : ℕ) (ht : 1 ≤ t) (c : Fin 4) :
    probDt t ht (clauseFormula c) (fun g => ¬ FuncEquiv g (clauseFormula c)) ≤
      3 * ((1 / 2 : ℝ) ^ t) := by
  fin_cases c
  · -- C₁ = ⋁(x₀, x₁, x₂)
    change probDt t ht (clauseFormula 0) (fun g => ¬ FuncEquiv g (clauseFormula 0)) ≤ _
    have hch : clauseFormula 0 = .gate .or 3 (by omega) (fun a => .posLit (![0, 1, 2] a)) := by
      change AC0Formula.gate .or 3 _ ![.posLit 0, .posLit 1, .posLit 2] = _
      congr 1; funext a; fin_cases a <;> rfl
    rw [hch]
    have h1 := probDt_or_posLits_not_equiv t ht 3 (by omega) ![0, 1, 2]
    have h2 : (((((3 - 1 : ℕ) : ℝ) / (3 : ℝ)) ^ 3) ^ t) ≤ (1 / 2 : ℝ) ^ t :=
      pow_le_pow_left₀ (by positivity) (by norm_num) t
    calc _ ≤ (3 : ℝ) * (((((3 - 1 : ℕ) : ℝ) / (3 : ℝ)) ^ 3) ^ t) := h1
      _ ≤ 3 * (1 / 2 : ℝ) ^ t := by gcongr
  · -- C₂ = ⋁(x₀, x₂)
    change probDt t ht (clauseFormula 1) (fun g => ¬ FuncEquiv g (clauseFormula 1)) ≤ _
    have hch : clauseFormula 1 = .gate .or 2 (by omega) (fun a => .posLit (![0, 2] a)) := by
      change AC0Formula.gate .or 2 _ ![.posLit 0, .posLit 2] = _
      congr 1; funext a; fin_cases a <;> rfl
    rw [hch]
    have h1 := probDt_or_posLits_not_equiv t ht 2 (by omega) ![0, 2]
    have h2 : (((((2 - 1 : ℕ) : ℝ) / (2 : ℝ)) ^ 2) ^ t) ≤ (1 / 2 : ℝ) ^ t :=
      pow_le_pow_left₀ (by positivity) (by norm_num) t
    calc _ ≤ (2 : ℝ) * (((((2 - 1 : ℕ) : ℝ) / (2 : ℝ)) ^ 2) ^ t) := h1
      _ ≤ 2 * (1 / 2 : ℝ) ^ t := by gcongr
      _ ≤ 3 * (1 / 2 : ℝ) ^ t := by linarith [pow_nonneg (by norm_num : (0 : ℝ) ≤ 1 / 2) t]
  · -- C₃ = ⋁(x₁, x₃)
    change probDt t ht (clauseFormula 2) (fun g => ¬ FuncEquiv g (clauseFormula 2)) ≤ _
    have hch : clauseFormula 2 = .gate .or 2 (by omega) (fun a => .posLit (![1, 3] a)) := by
      change AC0Formula.gate .or 2 _ ![.posLit 1, .posLit 3] = _
      congr 1; funext a; fin_cases a <;> rfl
    rw [hch]
    have h1 := probDt_or_posLits_not_equiv t ht 2 (by omega) ![1, 3]
    have h2 : (((((2 - 1 : ℕ) : ℝ) / (2 : ℝ)) ^ 2) ^ t) ≤ (1 / 2 : ℝ) ^ t :=
      pow_le_pow_left₀ (by positivity) (by norm_num) t
    calc _ ≤ (2 : ℝ) * (((((2 - 1 : ℕ) : ℝ) / (2 : ℝ)) ^ 2) ^ t) := h1
      _ ≤ 2 * (1 / 2 : ℝ) ^ t := by gcongr
      _ ≤ 3 * (1 / 2 : ℝ) ^ t := by linarith [pow_nonneg (by norm_num : (0 : ℝ) ≤ 1 / 2) t]
  · -- C₄ = x₄ (depth 0)
    change probDt t ht (.posLit 4) (fun g => ¬ FuncEquiv g (.posLit 4)) ≤ _
    rw [probDt_posLit]
    have htriv : FuncEquiv (.posLit 4 : DeMorganFormula 5) (.posLit 4) := fun _ => rfl
    simp only [htriv, not_true_eq_false, ↓reduceIte]
    positivity

/-- **Lemma 2(2):** For every `r ≥ 8`, `Pr[¬ E_equiv] < 2^(-(2^(r - 2) + 2))`. -/
lemma lemma2_prob_not_Eequiv {r : ℕ} (hr : 8 ≤ r) :
    ((Finset.univ.filter fun ω : SampleSpace (paramT r) (counterexampleG r) =>
        ¬ Eequiv ω).card : ℝ) /
      (Fintype.card (SampleSpace (paramT r) (counterexampleG r)) : ℝ) <
      ((2 : ℝ) ^ (2 ^ (r - 2) + 2))⁻¹ := by
  have ht : 1 ≤ paramT r := Nat.one_le_pow _ 2 (by omega)
  have hnot : (Finset.univ.filter fun ω : SampleSpace (paramT r) (counterexampleG r) => ¬ Eequiv ω) =
      Finset.univ.filter fun ω : SampleSpace (paramT r) (counterexampleG r) =>
        ∃ i : Fin (fanIn r),
          ¬ FuncEquiv (sampleFormula (paramT r) ht (clauseFormula (clauseTypeOf r i)) (ω.1 i))
            (clauseFormula (clauseTypeOf r i)) := by
    ext ω
    simp [Eequiv]
  rw [hnot]
  have hle1 :
      ((Finset.univ.filter fun ω : SampleSpace (paramT r) (counterexampleG r) =>
        ∃ i : Fin (fanIn r),
          ¬ FuncEquiv (sampleFormula (paramT r) ht (clauseFormula (clauseTypeOf r i)) (ω.1 i))
            (clauseFormula (clauseTypeOf r i))).card : ℝ) /
        (Fintype.card (SampleSpace (paramT r) (counterexampleG r)) : ℝ) ≤
      ∑ i : Fin (fanIn r),
        probDt (paramT r) ht (clauseFormula (clauseTypeOf r i))
          (fun g => ¬ FuncEquiv g (clauseFormula (clauseTypeOf r i))) := by
    unfold counterexampleG
    exact probDt_exists_child_le (paramT r) ht .and (fanIn r)
      (Nat.one_le_pow (Km r) 2 (by omega))
      (fun i => clauseFormula (clauseTypeOf r i))
      (fun i g => ¬ FuncEquiv g (clauseFormula (clauseTypeOf r i)))
  have hsum : ∑ i : Fin (fanIn r),
      probDt (paramT r) ht (clauseFormula (clauseTypeOf r i))
        (fun g => ¬ FuncEquiv g (clauseFormula (clauseTypeOf r i))) ≤
      3 * (fanIn r : ℝ) * ((1 / 2 : ℝ) ^ paramT r) := by
    calc ∑ i : Fin (fanIn r), probDt (paramT r) ht (clauseFormula (clauseTypeOf r i))
          (fun g => ¬ FuncEquiv g (clauseFormula (clauseTypeOf r i)))
        ≤ ∑ _i : Fin (fanIn r), (3 * ((1 / 2 : ℝ) ^ paramT r)) :=
          Finset.sum_le_sum fun i _ => probDt_clause_not_equiv (paramT r) ht (clauseTypeOf r i)
      _ = 3 * (fanIn r : ℝ) * ((1 / 2 : ℝ) ^ paramT r) := by
          simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
          ring
  have hlt4 : 3 * (fanIn r : ℝ) * ((1 / 2 : ℝ) ^ paramT r) <
      4 * (fanIn r : ℝ) * ((1 / 2 : ℝ) ^ paramT r) := by
    have hpos : (0 : ℝ) < (fanIn r : ℝ) * ((1 / 2 : ℝ) ^ paramT r) := by
      have hmpos : 0 < fanIn r := Nat.one_le_pow _ 2 (by omega)
      positivity
    linarith
  have hexp_ge : Km r + 2 + (2 ^ (r - 2) + 2) ≤ paramT r := by
    unfold Km paramT
    have h1 : 2 ^ r = 4 * 2 ^ (r - 2) := by
      conv_lhs => rw [show r = (r - 2) + 2 by omega]
      rw [pow_add]; ring
    have h2 : 2 ^ (r + 7) = 128 * 2 ^ r := by rw [pow_add]; norm_num; ring
    have h3 : 4 ≤ 2 ^ r := by
      calc 4 = 2 ^ 2 := by norm_num
        _ ≤ 2 ^ r := Nat.pow_le_pow_right (by omega) (by omega)
    omega
  have h4eq : 4 * (fanIn r : ℝ) * ((1 / 2 : ℝ) ^ paramT r) ≤
      ((2 : ℝ) ^ (2 ^ (r - 2) + 2))⁻¹ := by
    have h4m : 4 * (fanIn r : ℝ) = (2 : ℝ) ^ (Km r + 2) := by
      unfold fanIn
      push_cast
      rw [pow_add]; ring
    rw [h4m, one_div, inv_pow, ← div_eq_mul_inv, inv_eq_one_div,
      div_le_div_iff₀ (by positivity) (by positivity), one_mul, ← pow_add]
    exact pow_le_pow_right₀ (by norm_num) hexp_ge
  calc ((Finset.univ.filter fun ω : SampleSpace (paramT r) (counterexampleG r) =>
          ∃ i : Fin (fanIn r),
            ¬ FuncEquiv (sampleFormula (paramT r) ht (clauseFormula (clauseTypeOf r i)) (ω.1 i))
              (clauseFormula (clauseTypeOf r i))).card : ℝ) /
        (Fintype.card (SampleSpace (paramT r) (counterexampleG r)) : ℝ)
      ≤ ∑ i : Fin (fanIn r),
          probDt (paramT r) ht (clauseFormula (clauseTypeOf r i))
            (fun g => ¬ FuncEquiv g (clauseFormula (clauseTypeOf r i))) := hle1
    _ ≤ 3 * (fanIn r : ℝ) * ((1 / 2 : ℝ) ^ paramT r) := hsum
    _ < 4 * (fanIn r : ℝ) * ((1 / 2 : ℝ) ^ paramT r) := hlt4
    _ ≤ ((2 : ℝ) ^ (2 ^ (r - 2) + 2))⁻¹ := h4eq

/-! ## Section 3: Lemmas 4 & 5 (Deterministic Strict Support Tree Shape and `bracketDepth ≥ 3`) -/

/-- Clause types appearing inside node `(h, idx)` for an outer draw vector `ι : Fin (2^H) → Fin m`. -/
def nodeTypes {r : ℕ} (ι : Fin (2 ^ treeHeight r) → Fin (fanIn r)) (h idx : ℕ) : Finset (Fin 4) :=
  (blockSet (treeHeight r) h idx).image (fun pos => clauseTypeOf r (ι pos))

/-- Bad event `B₁`: some internal node `w = (w_L, w_R)` contains `{C₃, C₄}` while a child misses
`C₁` or `C₂`. -/
def EventB1 {r : ℕ} (ι : Fin (2 ^ treeHeight r) → Fin (fanIn r)) : Prop :=
  ∃ (j : Fin (treeHeight r)) (idx : Fin (2 ^ (treeHeight r - (j.val + 1)))),
    (2 : Fin 4) ∈ nodeTypes ι (j.val + 1) idx.val ∧
    (3 : Fin 4) ∈ nodeTypes ι (j.val + 1) idx.val ∧
    ((0 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val) ∨
     (1 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val) ∨
     (0 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val + 1) ∨
     (1 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val + 1))

/-- Bad event `B₂`: some internal node `v = (v_L, v_R)` has `C₂` in one child while the sibling
contains `C₃` and misses `C₁`. -/
def EventB2 {r : ℕ} (ι : Fin (2 ^ treeHeight r) → Fin (fanIn r)) : Prop :=
  ∃ (j : Fin (treeHeight r)) (idx : Fin (2 ^ (treeHeight r - (j.val + 1)))),
    ((1 : Fin 4) ∈ nodeTypes ι j.val (2 * idx.val) ∧
     (2 : Fin 4) ∈ nodeTypes ι j.val (2 * idx.val + 1) ∧
     (0 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val + 1)) ∨
    ((1 : Fin 4) ∈ nodeTypes ι j.val (2 * idx.val + 1) ∧
     (2 : Fin 4) ∈ nodeTypes ι j.val (2 * idx.val) ∧
     (0 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val))

/-- Target structural property from Lemma 4(1)–(2): `T = ⟨T_a, T_b⟩` where `{T_a, T_b} = {T_L, T_R}`
with `T_L` splitting `{0,1,2,3}` into `{0,1,2}` and `{1,3}`, and `T_R` splitting `{0,2,4}` into
`{0,2}` and the leaf `edgeLeaf 4`. -/
def HasForcedShape (T : JoinTree 5) : Prop :=
  ∃ (Ta Tb TL TR cL1 cL2 cR1 cR2 : JoinTree 5),
    T = .node Ta Tb ∧
    ((Ta = TL ∧ Tb = TR) ∨ (Ta = TR ∧ Tb = TL)) ∧
    TL = .node cL1 cL2 ∧
    ((cL1.label = ({0, 1, 2} : Finset (Fin 5)) ∧ cL2.label = ({1, 3} : Finset (Fin 5))) ∨
     (cL1.label = ({1, 3} : Finset (Fin 5)) ∧ cL2.label = ({0, 1, 2} : Finset (Fin 5)))) ∧
    TR = .node cR1 cR2 ∧
    ((cR1.label = ({0, 2} : Finset (Fin 5)) ∧ cR2 = .edgeLeaf 4) ∨
     (cR1 = .edgeLeaf 4 ∧ cR2.label = ({0, 2} : Finset (Fin 5))))

lemma nodeTypes_nonempty {r : ℕ} (ι : Fin (2 ^ treeHeight r) → Fin (fanIn r))
    (h : ℕ) (hh : h ≤ treeHeight r) (idx : Fin (2 ^ (treeHeight r - h))) :
    (nodeTypes ι h idx.val).Nonempty := by
  unfold nodeTypes
  apply Finset.Nonempty.image
  rw [← Finset.card_pos, card_blockSet _ h hh idx]
  exact Nat.one_le_pow h 2 (by omega)

lemma nodeTypes_succ {r : ℕ} (ι : Fin (2 ^ treeHeight r) → Fin (fanIn r)) (h idx : ℕ) :
    nodeTypes ι (h + 1) idx = nodeTypes ι h (2 * idx) ∪ nodeTypes ι h (2 * idx + 1) := by
  unfold nodeTypes
  rw [blockSet_succ_eq_union, Finset.image_union]

lemma nodeTypes_zero {r : ℕ} (ι : Fin (2 ^ treeHeight r) → Fin (fanIn r))
    (idx : Fin (2 ^ (treeHeight r - 0))) :
    nodeTypes ι 0 idx.val = {clauseTypeOf r (ι ⟨idx.val, idx.isLt⟩)} := by
  unfold nodeTypes
  rw [blockSet_zero, Finset.image_singleton]

/-- On `E_equiv`, the support of any restricted subformula `f_w ↾ K` depends ONLY on `nodeTypes`. -/
lemma supp_restrict_subformulaAt {r : ℕ} (_hr : 8 ≤ r)
    (ω : SampleSpace (paramT r) (counterexampleG r)) (hEq : Eequiv ω)
    (hN : paramT r * fanIn r = 2 ^ treeHeight r)
    (h : ℕ) (hh : h ≤ treeHeight r) (idx : Fin (2 ^ (treeHeight r - h))) (K : Finset (Fin 5)) :
    let ι : Fin (2 ^ treeHeight r) → Fin (fanIn r) := fun pos => ω.2 (Fin.cast hN.symm pos)
    let A : Fin (2 ^ treeHeight r) → DeMorganFormula 5 :=
      fun pos => sampleFormula (paramT r) (Nat.one_le_pow _ 2 (by omega))
        (clauseFormula (clauseTypeOf r (ι pos))) (ω.1 (ι pos))
    ((subformulaAt .and A h hh idx).restrict K).supp =
      funcSupp (fun y => conjFn (nodeTypes ι h idx.val) (maskInput K y)) := by
  intro ι A
  suffices hev : ∀ y : Fin 5 → Bool,
      ((subformulaAt .and A h hh idx).restrict K).eval y =
      conjFn (nodeTypes ι h idx.val) (maskInput K y) by
    unfold DeMorganFormula.supp
    rw [show ((subformulaAt .and A h hh idx).restrict K).eval =
      fun y => conjFn (nodeTypes ι h idx.val) (maskInput K y) from funext hev]
  intro y
  rw [eval_restrict]
  apply Bool.eq_iff_iff.mpr
  rw [eval_subformulaAt_and]
  unfold conjFn
  rw [decide_eq_true_eq]
  have hAeval : ∀ pos : Fin (2 ^ treeHeight r),
      (A pos).eval (maskInput K y) = clauseFn (clauseTypeOf r (ι pos)) (maskInput K y) := by
    intro pos
    have h1 := hEq (ι pos) (maskInput K y)
    simpa [A, eval_clauseFormula] using h1
  simp_rw [hAeval]
  constructor
  · intro hall c hc
    rcases Finset.mem_image.mp hc with ⟨pos, hpos, rfl⟩
    exact hall pos hpos
  · intro hall pos hpos
    exact hall (clauseTypeOf r (ι pos)) (Finset.mem_image_of_mem _ hpos)

/-- **Lemma 4 (Step 2):** Descent inside `u_L` at `H₁ = {0, 1, 2, 3}` when `¬ B₂` holds. -/
lemma lemma4_step2 {r : ℕ} (hr : 8 ≤ r)
    (ω : SampleSpace (paramT r) (counterexampleG r)) (hEq : Eequiv ω)
    (hN : paramT r * fanIn r = 2 ^ treeHeight r)
    (hnotB2 : ¬ EventB2 (fun pos => ω.2 (Fin.cast hN.symm pos))) :
    let ι : Fin (2 ^ treeHeight r) → Fin (fanIn r) := fun pos => ω.2 (Fin.cast hN.symm pos)
    let A : Fin (2 ^ treeHeight r) → DeMorganFormula 5 :=
      fun pos => sampleFormula (paramT r) (Nat.one_le_pow _ 2 (by omega))
        (clauseFormula (clauseTypeOf r (ι pos))) (ω.1 (ι pos))
    ∀ (h : ℕ) (hh : h ≤ treeHeight r) (idx : Fin (2 ^ (treeHeight r - h))),
      nodeTypes ι h idx.val ⊆ {0, 1, 2} →
      ((subformulaAt .and A h hh idx).restrict H1).supp = H1 →
      ∃ cL1 cL2 : JoinTree 5,
        strictSupportTree ((subformulaAt .and A h hh idx).restrict H1) = .node cL1 cL2 ∧
        ((cL1.label = ({0, 1, 2} : Finset (Fin 5)) ∧ cL2.label = ({1, 3} : Finset (Fin 5))) ∨
         (cL1.label = ({1, 3} : Finset (Fin 5)) ∧ cL2.label = ({0, 1, 2} : Finset (Fin 5)))) := by
  intro ι A h
  induction h with
  | zero =>
    intro hh idx hsub hsupp
    exfalso
    rw [supp_restrict_subformulaAt hr ω hEq hN 0 hh idx H1] at hsupp
    have h0 := nodeTypes_zero ι idx
    have hne := nodeTypes_nonempty ι 0 hh idx
    have := (lemma3_step2_table (nodeTypes ι 0 idx.val) hne hsub).2.2.2
      (clauseTypeOf r (ι ⟨idx.val, idx.isLt⟩)) h0
    exact this hsupp
  | succ h ih =>
    intro hh idx hsub hsupp
    set f := subformulaAt .and A (h + 1) hh idx
    let idxL : Fin (2 ^ (treeHeight r - h)) := ⟨2 * idx.val, by
      have : 2 ^ (treeHeight r - h) = 2 * 2 ^ (treeHeight r - (h + 1)) := by
        rw [show treeHeight r - h = (treeHeight r - (h + 1)) + 1 by omega, pow_succ, mul_comm]
      have := idx.isLt; omega⟩
    let idxR : Fin (2 ^ (treeHeight r - h)) := ⟨2 * idx.val + 1, by
      have : 2 ^ (treeHeight r - h) = 2 * 2 ^ (treeHeight r - (h + 1)) := by
        rw [show treeHeight r - h = (treeHeight r - (h + 1)) + 1 by omega, pow_succ, mul_comm]
      have := idx.isLt; omega⟩
    set fL := subformulaAt .and A h (by omega) idxL
    set fR := subformulaAt .and A h (by omega) idxR
    have hf : f = .bin .and fL fR := subformulaAt_succ .and A h hh idx
    have hsubL : nodeTypes ι h idxL.val ⊆ {0, 1, 2} :=
      Finset.Subset.trans (by rw [nodeTypes_succ]; exact Finset.subset_union_left) hsub
    have hsubR : nodeTypes ι h idxR.val ⊆ {0, 1, 2} :=
      Finset.Subset.trans (by rw [nodeTypes_succ]; exact Finset.subset_union_right) hsub
    have htree : supportTree (f.restrict H1) =
        .node (supportTree (fL.restrict H1)) (supportTree (fR.restrict H1)) := by
      have hfR : f.restrict H1 = .bin .and (fL.restrict H1) (fR.restrict H1) := by
        rw [hf]; rfl
      rw [hfR]
      conv_lhs => unfold supportTree
      have hsH1 : (DeMorganFormula.bin .and (fL.restrict H1) (fR.restrict H1)).supp = H1 := by
        rwa [← hfR]
      simp only [hsH1, restrict_restrict (Finset.Subset.refl H1)]
    have hlabL : (supportTree (fL.restrict H1)).label = (fL.restrict H1).supp :=
      supportTree_label _
    have hlabR : (supportTree (fR.restrict H1)).label = (fR.restrict H1).supp :=
      supportTree_label _
    have hunion_lab : (fL.restrict H1).supp ∪ (fR.restrict H1).supp = H1 := by
      have h1 := supportTree_label (f.restrict H1)
      rw [htree, JoinTree.label, hlabL, hlabR] at h1
      exact h1.trans hsupp
    unfold strictSupportTree
    rw [htree]
    unfold JoinTree.strictify
    simp only [hlabL, hlabR, hunion_lab]
    split_ifs with hL_eq hR_eq
    · exact ih (by omega) idxL hsubL hL_eq
    · exact ih (by omega) idxR hsubR hR_eq
    · -- Neither child has support H1; use Lemma 3 + ¬ B₂ to identify exact child sets `{2}` and `{0}`.
      refine ⟨strictSupportTree (fL.restrict H1), strictSupportTree (fR.restrict H1), rfl, ?_⟩
      rw [strictSupportTree_label, strictSupportTree_label]
      have hML_supp := supp_restrict_subformulaAt hr ω hEq hN h (by omega) idxL H1
      have hMR_supp := supp_restrict_subformulaAt hr ω hEq hN h (by omega) idxR H1
      have hM_supp := supp_restrict_subformulaAt hr ω hEq hN (h + 1) hh idx H1
      have hM_ne := nodeTypes_nonempty ι (h + 1) hh idx
      have hML_ne := nodeTypes_nonempty ι h (by omega) idxL
      have hMR_ne := nodeTypes_nonempty ι h (by omega) idxR
      have hM_tab := lemma3_step2_table (nodeTypes ι (h + 1) idx.val) hM_ne hsub
      have hML_tab := lemma3_step2_table (nodeTypes ι h idxL.val) hML_ne hsubL
      have hMR_tab := lemma3_step2_table (nodeTypes ι h idxR.val) hMR_ne hsubR
      have hM_has2 : (2 : Fin 4) ∈ nodeTypes ι (h + 1) idx.val :=
        (hM_tab.1.mp (hM_supp.symm.trans hsupp)).1
      have hM_has01 : (0 : Fin 4) ∈ nodeTypes ι (h + 1) idx.val ∨
          (1 : Fin 4) ∈ nodeTypes ι (h + 1) idx.val :=
        (hM_tab.1.mp (hM_supp.symm.trans hsupp)).2
      rw [nodeTypes_succ] at hM_has2 hM_has01
      have hML_notH1 : ¬ ((2 : Fin 4) ∈ nodeTypes ι h idxL.val ∧
          ((0 : Fin 4) ∈ nodeTypes ι h idxL.val ∨ (1 : Fin 4) ∈ nodeTypes ι h idxL.val)) :=
        fun h => hL_eq (hML_supp.trans (hML_tab.1.mpr h))
      have hMR_notH1 : ¬ ((2 : Fin 4) ∈ nodeTypes ι h idxR.val ∧
          ((0 : Fin 4) ∈ nodeTypes ι h idxR.val ∨ (1 : Fin 4) ∈ nodeTypes ι h idxR.val)) :=
        fun h => hR_eq (hMR_supp.trans (hMR_tab.1.mpr h))
      -- Case split on which child contains C₃ (type 2)
      rcases Finset.mem_union.mp hM_has2 with h2L | h2R
      · -- Left child has C₃, so left = {2}; right must contain 0 or 1, and ¬ B₂ forbids 1 ∈ right!
        have hL_eq2 : nodeTypes ι h idxL.val = {2} := by
          ext c
          simp only [Finset.mem_singleton]
          constructor
          · intro hc
            have hc' := hsubL hc
            simp only [Finset.mem_insert, Finset.mem_singleton] at hc'
            rcases hc' with rfl | rfl | rfl
            · exact absurd ⟨h2L, Or.inl hc⟩ hML_notH1
            · exact absurd ⟨h2L, Or.inr hc⟩ hML_notH1
            · rfl
          · rintro rfl; exact h2L
        have h0_notL : (0 : Fin 4) ∉ nodeTypes ι h idxL.val := by rw [hL_eq2]; decide
        have h1_notL : (1 : Fin 4) ∉ nodeTypes ι h idxL.val := by rw [hL_eq2]; decide
        have hR_has01 : (0 : Fin 4) ∈ nodeTypes ι h idxR.val ∨ (1 : Fin 4) ∈ nodeTypes ι h idxR.val := by
          rcases hM_has01 with h0 | h1
          · exact Or.inl ((Finset.mem_union.mp h0).resolve_left h0_notL)
          · exact Or.inr ((Finset.mem_union.mp h1).resolve_left h1_notL)
        have h2_notR : (2 : Fin 4) ∉ nodeTypes ι h idxR.val := fun h2R => hMR_notH1 ⟨h2R, hR_has01⟩
        have h1_notR : (1 : Fin 4) ∉ nodeTypes ι h idxR.val := fun h1R =>
          hnotB2 ⟨⟨h, by omega⟩, idx, Or.inr ⟨h1R, h2L, h0_notL⟩⟩
        have h0_inR : (0 : Fin 4) ∈ nodeTypes ι h idxR.val := hR_has01.resolve_right h1_notR
        have hR_eq0 : nodeTypes ι h idxR.val = {0} := by
          ext c
          simp only [Finset.mem_singleton]
          constructor
          · intro hc
            have hc' := hsubR hc
            simp only [Finset.mem_insert, Finset.mem_singleton] at hc'
            rcases hc' with rfl | rfl | rfl
            · rfl
            · exact absurd hc h1_notR
            · exact absurd hc h2_notR
          · rintro rfl; exact h0_inR
        exact Or.inr ⟨hML_supp.trans (hML_tab.2.1 hL_eq2), hMR_supp.trans (hMR_tab.2.2.1 hR_eq0)⟩
      · -- Right child has C₃, symmetric
        have hR_eq2 : nodeTypes ι h idxR.val = {2} := by
          ext c
          simp only [Finset.mem_singleton]
          constructor
          · intro hc
            have hc' := hsubR hc
            simp only [Finset.mem_insert, Finset.mem_singleton] at hc'
            rcases hc' with rfl | rfl | rfl
            · exact absurd ⟨h2R, Or.inl hc⟩ hMR_notH1
            · exact absurd ⟨h2R, Or.inr hc⟩ hMR_notH1
            · rfl
          · rintro rfl; exact h2R
        have h0_notR : (0 : Fin 4) ∉ nodeTypes ι h idxR.val := by rw [hR_eq2]; decide
        have h1_notR : (1 : Fin 4) ∉ nodeTypes ι h idxR.val := by rw [hR_eq2]; decide
        have hL_has01 : (0 : Fin 4) ∈ nodeTypes ι h idxL.val ∨ (1 : Fin 4) ∈ nodeTypes ι h idxL.val := by
          rcases hM_has01 with h0 | h1
          · exact Or.inl ((Finset.mem_union.mp h0).resolve_right h0_notR)
          · exact Or.inr ((Finset.mem_union.mp h1).resolve_right h1_notR)
        have h2_notL : (2 : Fin 4) ∉ nodeTypes ι h idxL.val := fun h2L => hML_notH1 ⟨h2L, hL_has01⟩
        have h1_notL : (1 : Fin 4) ∉ nodeTypes ι h idxL.val := fun h1L =>
          hnotB2 ⟨⟨h, by omega⟩, idx, Or.inl ⟨h1L, h2R, h0_notR⟩⟩
        have h0_inL : (0 : Fin 4) ∈ nodeTypes ι h idxL.val := hL_has01.resolve_right h1_notL
        have hL_eq0 : nodeTypes ι h idxL.val = {0} := by
          ext c
          simp only [Finset.mem_singleton]
          constructor
          · intro hc
            have hc' := hsubL hc
            simp only [Finset.mem_insert, Finset.mem_singleton] at hc'
            rcases hc' with rfl | rfl | rfl
            · rfl
            · exact absurd hc h1_notL
            · exact absurd hc h2_notL
          · rintro rfl; exact h0_inL
        exact Or.inl ⟨hML_supp.trans (hML_tab.2.2.1 hL_eq0), hMR_supp.trans (hMR_tab.2.1 hR_eq2)⟩

/-- **Lemma 4 (Step 3):** Descent inside `u_R` at `H₂ = {0, 2, 4}`. -/
lemma lemma4_step3 {r : ℕ} (hr : 8 ≤ r)
    (ω : SampleSpace (paramT r) (counterexampleG r)) (hEq : Eequiv ω)
    (hN : paramT r * fanIn r = 2 ^ treeHeight r) :
    let ι : Fin (2 ^ treeHeight r) → Fin (fanIn r) := fun pos => ω.2 (Fin.cast hN.symm pos)
    let A : Fin (2 ^ treeHeight r) → DeMorganFormula 5 :=
      fun pos => sampleFormula (paramT r) (Nat.one_le_pow _ 2 (by omega))
        (clauseFormula (clauseTypeOf r (ι pos))) (ω.1 (ι pos))
    ∀ (h : ℕ) (hh : h ≤ treeHeight r) (idx : Fin (2 ^ (treeHeight r - h))),
      nodeTypes ι h idx.val ⊆ {0, 1, 3} →
      ((subformulaAt .and A h hh idx).restrict H2).supp = H2 →
      ∃ cR1 cR2 : JoinTree 5,
        strictSupportTree ((subformulaAt .and A h hh idx).restrict H2) = .node cR1 cR2 ∧
        ((cR1.label = ({0, 2} : Finset (Fin 5)) ∧ cR2 = .edgeLeaf 4) ∨
         (cR1 = .edgeLeaf 4 ∧ cR2.label = ({0, 2} : Finset (Fin 5)))) := by
  intro ι A h
  induction h with
  | zero =>
    intro hh idx hsub hsupp
    exfalso
    rw [supp_restrict_subformulaAt hr ω hEq hN 0 hh idx H2] at hsupp
    have h0 := nodeTypes_zero ι idx
    have hne := nodeTypes_nonempty ι 0 hh idx
    have htab := lemma3_step3_table (nodeTypes ι 0 idx.val) hne hsub
    rw [h0] at hsub hsupp htab
    set c := clauseTypeOf r (ι ⟨idx.val, idx.isLt⟩)
    have hc : c ∈ ({0, 1, 3} : Finset (Fin 4)) := hsub (Finset.mem_singleton_self c)
    simp only [Finset.mem_insert, Finset.mem_singleton] at hc
    rcases hc with hc | hc | hc
    · have h01 : ({c} : Finset (Fin 4)) ⊆ {0, 1} := by rw [hc]; decide
      rw [htab.1 h01] at hsupp
      exact absurd hsupp (by decide)
    · have h01 : ({c} : Finset (Fin 4)) ⊆ {0, 1} := by rw [hc]; decide
      rw [htab.1 h01] at hsupp
      exact absurd hsupp (by decide)
    · have h3 : ({c} : Finset (Fin 4)) = {3} := by rw [hc]
      rw [htab.2.1 h3] at hsupp
      exact absurd hsupp (by decide)
  | succ h ih =>
    intro hh idx hsub hsupp
    set f := subformulaAt .and A (h + 1) hh idx
    let idxL : Fin (2 ^ (treeHeight r - h)) := ⟨2 * idx.val, by
      have : 2 ^ (treeHeight r - h) = 2 * 2 ^ (treeHeight r - (h + 1)) := by
        rw [show treeHeight r - h = (treeHeight r - (h + 1)) + 1 by omega, pow_succ, mul_comm]
      have := idx.isLt; omega⟩
    let idxR : Fin (2 ^ (treeHeight r - h)) := ⟨2 * idx.val + 1, by
      have : 2 ^ (treeHeight r - h) = 2 * 2 ^ (treeHeight r - (h + 1)) := by
        rw [show treeHeight r - h = (treeHeight r - (h + 1)) + 1 by omega, pow_succ, mul_comm]
      have := idx.isLt; omega⟩
    set fL := subformulaAt .and A h (by omega) idxL
    set fR := subformulaAt .and A h (by omega) idxR
    have hf : f = .bin .and fL fR := subformulaAt_succ .and A h hh idx
    have hsubL : nodeTypes ι h idxL.val ⊆ {0, 1, 3} :=
      Finset.Subset.trans (by rw [nodeTypes_succ]; exact Finset.subset_union_left) hsub
    have hsubR : nodeTypes ι h idxR.val ⊆ {0, 1, 3} :=
      Finset.Subset.trans (by rw [nodeTypes_succ]; exact Finset.subset_union_right) hsub
    have htree : supportTree (f.restrict H2) =
        .node (supportTree (fL.restrict H2)) (supportTree (fR.restrict H2)) := by
      have hfR : f.restrict H2 = .bin .and (fL.restrict H2) (fR.restrict H2) := by
        rw [hf]; rfl
      rw [hfR]
      conv_lhs => unfold supportTree
      have hsH2 : (DeMorganFormula.bin .and (fL.restrict H2) (fR.restrict H2)).supp = H2 := by
        rwa [← hfR]
      simp only [hsH2, restrict_restrict (Finset.Subset.refl H2)]
    have hlabL : (supportTree (fL.restrict H2)).label = (fL.restrict H2).supp :=
      supportTree_label _
    have hlabR : (supportTree (fR.restrict H2)).label = (fR.restrict H2).supp :=
      supportTree_label _
    have hunion_lab : (fL.restrict H2).supp ∪ (fR.restrict H2).supp = H2 := by
      have h1 := supportTree_label (f.restrict H2)
      rw [htree, JoinTree.label, hlabL, hlabR] at h1
      exact h1.trans hsupp
    unfold strictSupportTree
    rw [htree]
    unfold JoinTree.strictify
    simp only [hlabL, hlabR, hunion_lab]
    split_ifs with hL_eq hR_eq
    · exact ih (by omega) idxL hsubL hL_eq
    · exact ih (by omega) idxR hsubR hR_eq
    · refine ⟨strictSupportTree (fL.restrict H2), strictSupportTree (fR.restrict H2), rfl, ?_⟩
      have hML_supp := supp_restrict_subformulaAt hr ω hEq hN h (by omega) idxL H2
      have hMR_supp := supp_restrict_subformulaAt hr ω hEq hN h (by omega) idxR H2
      have hML_ne := nodeTypes_nonempty ι h (by omega) idxL
      have hMR_ne := nodeTypes_nonempty ι h (by omega) idxR
      have hML_tab := lemma3_step3_table (nodeTypes ι h idxL.val) hML_ne hsubL
      have hMR_tab := lemma3_step3_table (nodeTypes ι h idxR.val) hMR_ne hsubR
      -- Classify left and right supports as either {0, 2} or {4}
      have hclassify : ∀ (M : Finset (Fin 4)), M.Nonempty → M ⊆ {0, 1, 3} →
          funcSupp (fun y => conjFn M (maskInput H2 y)) ≠ H2 →
          funcSupp (fun y => conjFn M (maskInput H2 y)) = {0, 2} ∨
          funcSupp (fun y => conjFn M (maskInput H2 y)) = {4} := by
        intro M hne hs hnotH2
        have htab := lemma3_step3_table M hne hs
        by_cases h3 : (3 : Fin 4) ∈ M
        · have hnot01 : ¬ ((0 : Fin 4) ∈ M ∨ (1 : Fin 4) ∈ M) := fun h => hnotH2 (htab.2.2 h3 h)
          have hMeq3 : M = {3} := by
            ext c; simp only [Finset.mem_singleton]
            constructor
            · intro hc
              have hc' := hs hc
              simp only [Finset.mem_insert, Finset.mem_singleton] at hc'
              rcases hc' with rfl | rfl | rfl
              · exact absurd (Or.inl hc) hnot01
              · exact absurd (Or.inr hc) hnot01
              · rfl
            · rintro rfl; exact h3
          exact Or.inr (htab.2.1 hMeq3)
        · have hM01 : M ⊆ {0, 1} := by
            intro c hc
            have hc' := hs hc
            simp only [Finset.mem_insert, Finset.mem_singleton] at hc' ⊢
            rcases hc' with rfl | rfl | rfl
            · exact Or.inl rfl
            · exact Or.inr rfl
            · exact absurd hc h3
          exact Or.inl (htab.1 hM01)
      have hL_cls := hclassify _ hML_ne hsubL (by rwa [← hML_supp])
      have hR_cls := hclassify _ hMR_ne hsubR (by rwa [← hMR_supp])
      rw [← hML_supp] at hL_cls
      rw [← hMR_supp] at hR_cls
      rcases hL_cls with hL02 | hL4 <;> rcases hR_cls with hR02 | hR4
      · rw [hL02, hR02] at hunion_lab; exact absurd hunion_lab (by decide)
      · left
        refine ⟨by rw [strictSupportTree_label, hL02], ?_⟩
        exact eq_edgeLeaf_of_isStrict_singleton (strictSupportTree_isStrict _)
          (by rw [strictSupportTree_label, hR4])
      · right
        refine ⟨?_, by rw [strictSupportTree_label, hR02]⟩
        exact eq_edgeLeaf_of_isStrict_singleton (strictSupportTree_isStrict _)
          (by rw [strictSupportTree_label, hL4])
      · rw [hL4, hR4] at hunion_lab; exact absurd hunion_lab (by decide)

/-- **Lemma 4 (Complete Deterministic Shape):** On `E_equiv \ (B₁ ∪ B₂)`, whenever `g ≡ G(r)`,
`strict(S(g))` satisfies `HasForcedShape`. -/
theorem lemma4_forced_shape {r : ℕ} (hr : 8 ≤ r)
    (ω : SampleSpace (paramT r) (counterexampleG r)) (hEq : Eequiv ω)
    (hN : paramT r * fanIn r = 2 ^ treeHeight r)
    (hnotB1 : ¬ EventB1 (fun pos => ω.2 (Fin.cast hN.symm pos)))
    (hnotB2 : ¬ EventB2 (fun pos => ω.2 (Fin.cast hN.symm pos)))
    (hgequiv : FuncEquiv (sampleFormula (paramT r) (Nat.one_le_pow _ 2 (by omega))
      (counterexampleG r) ω) (counterexampleG r)) :
    HasForcedShape (strictSupportTree (sampleFormula (paramT r) (Nat.one_le_pow _ 2 (by omega))
      (counterexampleG r) ω)) := by
  let ι : Fin (2 ^ treeHeight r) → Fin (fanIn r) := fun pos => ω.2 (Fin.cast hN.symm pos)
  let A : Fin (2 ^ treeHeight r) → DeMorganFormula 5 :=
    fun pos => sampleFormula (paramT r) (Nat.one_le_pow _ 2 (by omega))
      (clauseFormula (clauseTypeOf r (ι pos))) (ω.1 (ι pos))
  have hroot_eq : sampleFormula (paramT r) (Nat.one_le_pow _ 2 (by omega)) (counterexampleG r) ω =
      subformulaAt .and A (treeHeight r) (le_refl _) ⟨0, by simp⟩ := by
    rw [subformulaAt_root]
    have hsf : sampleFormula (paramT r) (Nat.one_le_pow _ 2 (by omega)) (counterexampleG r) ω =
        balTree .and (paramT r * fanIn r) (Nat.mul_pos (Nat.one_le_pow _ 2 (by omega))
          (Nat.one_le_pow (Km r) 2 (by omega)))
          (fun j => sampleFormula (paramT r) (Nat.one_le_pow _ 2 (by omega))
            (clauseFormula (clauseTypeOf r (ω.2 j))) (ω.1 (ω.2 j))) := by
      cases ω; rfl
    rw [hsf]
    dsimp only [A, ι]
    refine balTree_congr .and hN _ _ _ _ fun j hj1 hj2 => ?_
    have hcast : Fin.cast hN.symm ⟨j, hj2⟩ = ⟨j, hj1⟩ := Fin.ext rfl
    rw [hcast]
  have hroot_supp : (subformulaAt .and A (treeHeight r) (le_refl _) ⟨0, by simp⟩).supp = Finset.univ := by
    rw [← hroot_eq]
    have hev : (sampleFormula (paramT r) (Nat.one_le_pow _ 2 (by omega)) (counterexampleG r) ω).eval =
        (counterexampleG r).eval := funext hgequiv
    unfold DeMorganFormula.supp
    rw [hev]
    exact counterexampleG_supp hr
  rw [hroot_eq]
  -- Step 1: Descend along nodes of support `Finset.univ` by induction on `h`
  suffices hstep1 : ∀ (h : ℕ) (hh : h ≤ treeHeight r) (idx : Fin (2 ^ (treeHeight r - h))),
      (subformulaAt .and A h hh idx).supp = Finset.univ →
      HasForcedShape (strictSupportTree (subformulaAt .and A h hh idx)) by
    exact hstep1 (treeHeight r) (le_refl _) ⟨0, by simp⟩ hroot_supp
  intro h
  induction h with
  | zero =>
    intro hh idx hsupp
    exfalso
    have h1 := supp_restrict_subformulaAt hr ω hEq hN 0 hh idx Finset.univ
    dsimp only at h1
    have hrest_univ : ∀ g : DeMorganFormula 5, g.restrict Finset.univ = g := by
      intro g
      induction g with
      | const _ => rfl
      | posLit _ => simp [DeMorganFormula.restrict]
      | negLit _ => simp [DeMorganFormula.restrict]
      | bin _ l r ihl ihr => simp [DeMorganFormula.restrict, ihl, ihr]
    have hmask_univ : ∀ y : Fin 5 → Bool, maskInput Finset.univ y = y := by
      intro y; ext j; simp [maskInput]
    rw [hrest_univ] at h1
    simp_rw [hmask_univ] at h1
    rw [nodeTypes_zero] at h1
    exact lemma3_singleton_not_full _ (h1.symm.trans hsupp)
  | succ h ih =>
    intro hh idx hsupp
    set f := subformulaAt .and A (h + 1) hh idx
    let idxL : Fin (2 ^ (treeHeight r - h)) := ⟨2 * idx.val, by
      have : 2 ^ (treeHeight r - h) = 2 * 2 ^ (treeHeight r - (h + 1)) := by
        rw [show treeHeight r - h = (treeHeight r - (h + 1)) + 1 by omega, pow_succ, mul_comm]
      have := idx.isLt; omega⟩
    let idxR : Fin (2 ^ (treeHeight r - h)) := ⟨2 * idx.val + 1, by
      have : 2 ^ (treeHeight r - h) = 2 * 2 ^ (treeHeight r - (h + 1)) := by
        rw [show treeHeight r - h = (treeHeight r - (h + 1)) + 1 by omega, pow_succ, mul_comm]
      have := idx.isLt; omega⟩
    set fL := subformulaAt .and A h (by omega) idxL
    set fR := subformulaAt .and A h (by omega) idxR
    have hf : f = .bin .and fL fR := subformulaAt_succ .and A h hh idx
    have hrest_univ : ∀ g : DeMorganFormula 5, g.restrict Finset.univ = g := by
      intro g
      induction g with
      | const _ => rfl
      | posLit _ => simp [DeMorganFormula.restrict]
      | negLit _ => simp [DeMorganFormula.restrict]
      | bin _ l r ihl ihr => simp [DeMorganFormula.restrict, ihl, ihr]
    have hmask_univ : ∀ y : Fin 5 → Bool, maskInput Finset.univ y = y := by
      intro y; ext j; simp [maskInput]
    have htree : supportTree f = .node (supportTree fL) (supportTree fR) := by
      rw [hf]
      conv_lhs => unfold supportTree
      have hs : (DeMorganFormula.bin .and fL fR).supp = Finset.univ := by rwa [← hf]
      simp only [hs, hrest_univ]
    have hlabL : (supportTree fL).label = fL.supp := supportTree_label fL
    have hlabR : (supportTree fR).label = fR.supp := supportTree_label fR
    have hunion : fL.supp ∪ fR.supp = Finset.univ := by
      have h1 := supportTree_label f
      rw [htree, JoinTree.label, hlabL, hlabR] at h1
      exact h1.trans hsupp
    unfold strictSupportTree
    rw [htree]
    unfold JoinTree.strictify
    simp only [hlabL, hlabR, hunion]
    split_ifs with hL_eq hR_eq
    · exact ih (by omega) idxL hL_eq
    · exact ih (by omega) idxR hR_eq
    · -- Unique root split at `(h + 1, idx)`!
      have hM_supp : funcSupp (conjFn (nodeTypes ι (h + 1) idx.val)) = Finset.univ := by
        have h1 := supp_restrict_subformulaAt hr ω hEq hN (h + 1) hh idx Finset.univ
        dsimp only at h1
        rw [hrest_univ] at h1
        simp_rw [hmask_univ] at h1
        exact h1.symm.trans hsupp
      have hML_supp : fL.supp = funcSupp (conjFn (nodeTypes ι h idxL.val)) := by
        have h1 := supp_restrict_subformulaAt hr ω hEq hN h (by omega) idxL Finset.univ
        dsimp only at h1
        rw [hrest_univ] at h1
        simp_rw [hmask_univ] at h1
        exact h1
      have hMR_supp : fR.supp = funcSupp (conjFn (nodeTypes ι h idxR.val)) := by
        have h1 := supp_restrict_subformulaAt hr ω hEq hN h (by omega) idxR Finset.univ
        dsimp only at h1
        rw [hrest_univ] at h1
        simp_rw [hmask_univ] at h1
        exact h1
      obtain ⟨h2M, h3M⟩ := lemma3_full_supp_imp _ hM_supp
      -- By `¬ B₁`, both children contain 0 and 1!
      have h01_both : (0 : Fin 4) ∈ nodeTypes ι h idxL.val ∧ (1 : Fin 4) ∈ nodeTypes ι h idxL.val ∧
          (0 : Fin 4) ∈ nodeTypes ι h idxR.val ∧ (1 : Fin 4) ∈ nodeTypes ι h idxR.val := by
        by_contra hbad
        apply hnotB1
        refine ⟨⟨h, by omega⟩, idx, h2M, h3M, ?_⟩
        change ¬ ((0 : Fin 4) ∈ nodeTypes ι h (2 * idx.val) ∧ (1 : Fin 4) ∈ nodeTypes ι h (2 * idx.val) ∧
          (0 : Fin 4) ∈ nodeTypes ι h (2 * idx.val + 1) ∧ (1 : Fin 4) ∈ nodeTypes ι h (2 * idx.val + 1)) at hbad
        push Not at hbad
        by_cases h1 : (0 : Fin 4) ∈ nodeTypes ι h (2 * idx.val)
        · by_cases h2 : (1 : Fin 4) ∈ nodeTypes ι h (2 * idx.val)
          · by_cases h3 : (0 : Fin 4) ∈ nodeTypes ι h (2 * idx.val + 1)
            · exact Or.inr (Or.inr (Or.inr (hbad h1 h2 h3)))
            · exact Or.inr (Or.inr (Or.inl h3))
          · exact Or.inr (Or.inl h2)
        · exact Or.inl h1
      obtain ⟨h0L, h1L, h0R, h1R⟩ := h01_both
      -- Neither child can contain both 2 and 3 (otherwise its support is univ!)
      have hL_not23 : ¬ ((2 : Fin 4) ∈ nodeTypes ι h idxL.val ∧ (3 : Fin 4) ∈ nodeTypes ι h idxL.val) := by
        rintro ⟨h2L, h3L⟩
        have hMeq : nodeTypes ι h idxL.val = {0, 1, 2, 3} := by
          ext c; simp only [Finset.mem_insert, Finset.mem_singleton]
          fin_cases c <;> simp [h0L, h1L, h2L, h3L]
        exact hL_eq (by rw [hML_supp, hMeq, lemma3_full_set_supp])
      have hR_not23 : ¬ ((2 : Fin 4) ∈ nodeTypes ι h idxR.val ∧ (3 : Fin 4) ∈ nodeTypes ι h idxR.val) := by
        rintro ⟨h2R, h3R⟩
        have hMeq : nodeTypes ι h idxR.val = {0, 1, 2, 3} := by
          ext c; simp only [Finset.mem_insert, Finset.mem_singleton]
          fin_cases c <;> simp [h0R, h1R, h2R, h3R]
        exact hR_eq (by rw [hMR_supp, hMeq, lemma3_full_set_supp])
      rw [nodeTypes_succ] at h2M h3M
      rcases Finset.mem_union.mp h2M with h2L | h2R
      · -- Left has 2 (not 3), right has 3 (not 2)
        change (2 : Fin 4) ∈ nodeTypes ι h idxL.val at h2L
        have h3_notL : (3 : Fin 4) ∉ nodeTypes ι h idxL.val := fun h3L => hL_not23 ⟨h2L, h3L⟩
        have h3R : (3 : Fin 4) ∈ nodeTypes ι h idxR.val := (Finset.mem_union.mp h3M).resolve_left h3_notL
        have h2_notR : (2 : Fin 4) ∉ nodeTypes ι h idxR.val := fun h2R => hR_not23 ⟨h2R, h3R⟩
        have hML_eq : nodeTypes ι h idxL.val = {0, 1, 2} := by
          ext c; simp only [Finset.mem_insert, Finset.mem_singleton]
          fin_cases c <;> simp [h0L, h1L, h2L, h3_notL]
        have hMR_eq : nodeTypes ι h idxR.val = {0, 1, 3} := by
          ext c; simp only [Finset.mem_insert, Finset.mem_singleton]
          fin_cases c <;> simp [h0R, h1R, h2_notR, h3R]
        have hfL_supp : fL.supp = H1 := by rw [hML_supp, hML_eq, lemma3_uL_uR_supp.1]
        have hfR_supp : fR.supp = H2 := by rw [hMR_supp, hMR_eq, lemma3_uL_uR_supp.2]
        have hfL_tree : strictSupportTree fL = strictSupportTree (fL.restrict H1) := by
          unfold strictSupportTree; rw [← hfL_supp, supportTree_restrict_supp]
        have hfR_tree : strictSupportTree fR = strictSupportTree (fR.restrict H2) := by
          unfold strictSupportTree; rw [← hfR_supp, supportTree_restrict_supp]
        obtain ⟨cL1, cL2, hcL_eq, hcL_lab⟩ :=
          lemma4_step2 hr ω hEq hN hnotB2 h (by omega) idxL (by rw [hML_eq])
            (by rw [← hfL_supp, supp_restrict_self, hfL_supp])
        obtain ⟨cR1, cR2, hcR_eq, hcR_lab⟩ :=
          lemma4_step3 hr ω hEq hN h (by omega) idxR (by rw [hMR_eq])
            (by rw [← hfR_supp, supp_restrict_self, hfR_supp])
        rw [← hfL_tree] at hcL_eq
        rw [← hfR_tree] at hcR_eq
        exact ⟨strictSupportTree fL, strictSupportTree fR, strictSupportTree fL, strictSupportTree fR,
          cL1, cL2, cR1, cR2, rfl, Or.inl ⟨rfl, rfl⟩, hcL_eq, hcL_lab, hcR_eq, hcR_lab⟩
      · -- Right has 2 (not 3), left has 3 (not 2)
        change (2 : Fin 4) ∈ nodeTypes ι h idxR.val at h2R
        have h3_notR : (3 : Fin 4) ∉ nodeTypes ι h idxR.val := fun h3R => hR_not23 ⟨h2R, h3R⟩
        have h3L : (3 : Fin 4) ∈ nodeTypes ι h idxL.val := (Finset.mem_union.mp h3M).resolve_right h3_notR
        have h2_notL : (2 : Fin 4) ∉ nodeTypes ι h idxL.val := fun h2L => hL_not23 ⟨h2L, h3L⟩
        have hML_eq : nodeTypes ι h idxL.val = {0, 1, 3} := by
          ext c; simp only [Finset.mem_insert, Finset.mem_singleton]
          fin_cases c <;> simp [h0L, h1L, h2_notL, h3L]
        have hMR_eq : nodeTypes ι h idxR.val = {0, 1, 2} := by
          ext c; simp only [Finset.mem_insert, Finset.mem_singleton]
          fin_cases c <;> simp [h0R, h1R, h2R, h3_notR]
        have hfL_supp : fL.supp = H2 := by rw [hML_supp, hML_eq, lemma3_uL_uR_supp.2]
        have hfR_supp : fR.supp = H1 := by rw [hMR_supp, hMR_eq, lemma3_uL_uR_supp.1]
        have hfL_tree : strictSupportTree fL = strictSupportTree (fL.restrict H2) := by
          unfold strictSupportTree; rw [← hfL_supp, supportTree_restrict_supp]
        have hfR_tree : strictSupportTree fR = strictSupportTree (fR.restrict H1) := by
          unfold strictSupportTree; rw [← hfR_supp, supportTree_restrict_supp]
        obtain ⟨cL1, cL2, hcL_eq, hcL_lab⟩ :=
          lemma4_step2 hr ω hEq hN hnotB2 h (by omega) idxR (by rw [hMR_eq])
            (by rw [← hfR_supp, supp_restrict_self, hfR_supp])
        obtain ⟨cR1, cR2, hcR_eq, hcR_lab⟩ :=
          lemma4_step3 hr ω hEq hN h (by omega) idxL (by rw [hML_eq])
            (by rw [← hfL_supp, supp_restrict_self, hfL_supp])
        rw [← hfR_tree] at hcL_eq
        rw [← hfL_tree] at hcR_eq
        exact ⟨strictSupportTree fL, strictSupportTree fR, strictSupportTree fR, strictSupportTree fL,
          cL1, cL2, cR1, cR2, rfl, Or.inr ⟨rfl, rfl⟩, hcL_eq, hcL_lab, hcR_eq, hcR_lab⟩

/-! ### Lemma 5: Deterministic `depth_{⟦·⟧}(T) ≥ 3` Lower Bound -/

lemma bracket_label {k : ℕ} (m : ℕ) (hm : 1 ≤ m) (ts : Fin m → JoinTree k) :
    (bracket m hm ts).label = Finset.univ.biUnion (fun j : Fin m => (ts j).label) := by
  induction m with
  | zero => omega
  | succ m ih =>
    cases m with
    | zero =>
      simp only [bracket]
      ext x
      simp
    | succ m =>
      simp only [bracket, JoinTree.label]
      rw [ih (by omega), ih (by omega)]
      ext x
      simp only [Finset.mem_union, Finset.mem_biUnion, Finset.mem_univ, true_and]
      constructor
      · rintro (⟨j, hj⟩ | ⟨j, hj⟩)
        · exact ⟨⟨j.val, by omega⟩, hj⟩
        · by_cases hlt : j.val < m
          · simp only [hlt, ↓reduceDIte] at hj
            exact ⟨⟨j.val, by omega⟩, hj⟩
          · simp only [hlt, ↓reduceDIte] at hj
            exact ⟨⟨m + 1, by omega⟩, hj⟩
      · rintro ⟨j, hj⟩
        by_cases hlt : j.val < m + 1
        · exact Or.inl ⟨⟨j.val, hlt⟩, hj⟩
        · have heq : j.val = m + 1 := by omega
          refine Or.inr ⟨⟨m, by omega⟩, ?_⟩
          simp only [lt_irrefl, ↓reduceDIte]
          convert hj using 3
          exact Fin.ext heq.symm

lemma bracket_is_node {k : ℕ} (m : ℕ) (hm : 2 ≤ m) (ts : Fin m → JoinTree k) :
    ∃ l r : JoinTree k, bracket m (by omega) ts = .node l r := by
  obtain ⟨n, rfl⟩ : ∃ n, m = n + 2 := ⟨m - 2, by omega⟩
  exact ⟨_, _, rfl⟩

lemma leaf_card_le_one_of_depth_zero {k : ℕ} {T : JoinTree k} (h : HasBracketDepthLe 0 T) :
    T.label.card ≤ 1 := by
  cases h with
  | emptyLeaf => simp [JoinTree.label]
  | edgeLeaf i => simp [JoinTree.label]

/-- **Lemma 5:** Every join tree `T` satisfying `HasForcedShape` has `bracketDepth T ≥ 3`. -/
theorem lemma5_bracketDepth_ge_three {T : JoinTree 5} (hshape : HasForcedShape T) :
    3 ≤ bracketDepth T := by
  by_contra hlt
  have hle2 : HasBracketDepthLe 2 T := (bracketDepth_le_iff T 2).mp (by omega)
  rcases hshape with ⟨Ta, Tb, TL, TR, cL1, cL2, cR1, cR2, hT, hord, hTL, hcL, hTR, hcR⟩
  rw [hT] at hle2
  -- Invert `HasBracketDepthLe 2 (.node Ta Tb)`
  generalize heqT : JoinTree.node Ta Tb = T' at hle2
  cases hle2 with
  | emptyLeaf => cases heqT
  | edgeLeaf => cases heqT
  | bracket _ m hm ts hts =>
    -- Case split on `m = 2`, `m = 3`, `m ≥ 4`
    by_cases hm2 : m = 2
    · -- Case m = 2: `{ts 0, ts 1} = {TL, TR}`, so `HasBracketDepthLe 1 TL`.
      subst hm2
      simp only [bracket, JoinTree.node.injEq] at heqT
      have hTL_d1 : HasBracketDepthLe 1 TL := by
        rcases hord with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
        · rw [heqT.1]; exact hts ⟨0, by omega⟩
        · rw [heqT.2]; exact hts ⟨1, by omega⟩
      rw [hTL] at hTL_d1
      generalize heqL : JoinTree.node cL1 cL2 = L' at hTL_d1
      cases hTL_d1 with
      | emptyLeaf => cases heqL
      | edgeLeaf => cases heqL
      | bracket _ r hr ls hls =>
        obtain ⟨r', rfl⟩ : ∃ r', r = r' + 2 := ⟨r - 2, by omega⟩
        simp only [bracket, JoinTree.node.injEq] at heqL
        have hlab_L : cL1.label ∪ cL2.label = H1 := by
          rcases hcL with ⟨h1, h2⟩ | ⟨h1, h2⟩ <;> (rw [h1, h2]; decide)
        -- `cL1.label ∪ (ls (r' + 1)).label = H1` and `cL2.label ∪ (ls r').label = H1`
        have hcL1_cov : H1 ⊆ cL1.label ∪ (ls ⟨r' + 1, by omega⟩).label := by
          rw [← hlab_L]
          intro x hx
          have hxB : x ∈ (bracket (r' + 2) (by omega) ls).label := by
            simp only [bracket, JoinTree.label, ← heqL.1, ← heqL.2, hx]
          rw [bracket_label] at hxB
          rcases Finset.mem_biUnion.mp hxB with ⟨j, _, hj⟩
          by_cases hjlt : j.val < r' + 1
          · apply Finset.mem_union_left
            rw [heqL.1, bracket_label]
            exact Finset.mem_biUnion.mpr ⟨⟨j.val, hjlt⟩, Finset.mem_univ _, hj⟩
          · apply Finset.mem_union_right
            have heqj : j = ⟨r' + 1, by omega⟩ := Fin.ext (by dsimp only; omega)
            rwa [← heqj]
        have hcL2_cov : H1 ⊆ cL2.label ∪ (ls ⟨r', by omega⟩).label := by
          rw [← hlab_L]
          intro x hx
          have hxB : x ∈ (bracket (r' + 2) (by omega) ls).label := by
            simp only [bracket, JoinTree.label, ← heqL.1, ← heqL.2, hx]
          rw [bracket_label] at hxB
          rcases Finset.mem_biUnion.mp hxB with ⟨j, _, hj⟩
          by_cases hjlt : j.val < r'
          · apply Finset.mem_union_left
            rw [heqL.2, bracket_label]
            refine Finset.mem_biUnion.mpr ⟨⟨j.val, by omega⟩, Finset.mem_univ _, ?_⟩
            simp only [hjlt, ↓reduceDIte]; exact hj
          · by_cases hjeq : j.val = r'
            · apply Finset.mem_union_right
              have heqj : j = ⟨r', by omega⟩ := Fin.ext hjeq
              rwa [← heqj]
            · apply Finset.mem_union_left
              rw [heqL.2, bracket_label]
              refine Finset.mem_biUnion.mpr ⟨⟨r', by omega⟩, Finset.mem_univ _, ?_⟩
              simp only [lt_irrefl, ↓reduceDIte]
              have heqj : j = ⟨r' + 1, by omega⟩ := Fin.ext (by dsimp only; omega)
              rwa [← heqj]
        have hcardH1 : H1.card = 4 := by decide
        have hleaf1 : (ls ⟨r' + 1, by omega⟩).label.card ≤ 1 :=
          leaf_card_le_one_of_depth_zero (hls ⟨r' + 1, by omega⟩)
        have hleaf2 : (ls ⟨r', by omega⟩).label.card ≤ 1 :=
          leaf_card_le_one_of_depth_zero (hls ⟨r', by omega⟩)
        have h3_cL1 : 3 ≤ cL1.label.card := by
          have := le_trans (Finset.card_le_card hcL1_cov) (Finset.card_union_le _ _)
          omega
        have h3_cL2 : 3 ≤ cL2.label.card := by
          have := le_trans (Finset.card_le_card hcL2_cov) (Finset.card_union_le _ _)
          omega
        rcases hcL with ⟨_, h2⟩ | ⟨h1, _⟩
        · rw [h2] at h3_cL2; exact absurd h3_cL2 (by decide)
        · rw [h1] at h3_cL1; exact absurd h3_cL1 (by decide)
    · by_cases hm3 : m = 3
      · -- Case m = 3: `Ta` and `Tb` share the exact same left child `ts 0`, so `cL1 = cR1`!
        subst hm3
        simp only [bracket, JoinTree.node.injEq] at heqT
        have hsame : cL1 = cR1 := by
          rcases hord with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
          · rw [hTL] at heqT; rw [hTR] at heqT
            simp only [JoinTree.node.injEq] at heqT
            exact heqT.1.1.trans heqT.2.1.symm
          · rw [hTL] at heqT; rw [hTR] at heqT
            simp only [JoinTree.node.injEq] at heqT
            exact heqT.2.1.trans heqT.1.1.symm
        have hsame_lab : cL1.label = cR1.label := congrArg JoinTree.label hsame
        rcases hcL with ⟨hL, _⟩ | ⟨hL, _⟩ <;> rcases hcR with ⟨hR, _⟩ | ⟨hR, _⟩
        · rw [hL, hR] at hsame_lab; exact absurd hsame_lab (by decide)
        · rw [hL, hR] at hsame_lab; exact absurd hsame_lab (by decide)
        · rw [hL, hR] at hsame_lab; exact absurd hsame_lab (by decide)
        · rw [hL, hR] at hsame_lab; exact absurd hsame_lab (by decide)
      · -- Case m ≥ 4: both children of `TR` are `bracket (m - 2) _ ...` with `m - 2 ≥ 2`, never a leaf!
        obtain ⟨n, rfl⟩ : ∃ n, m = n + 4 := ⟨m - 4, by omega⟩
        simp only [bracket, JoinTree.node.injEq] at heqT
        have hTR_nodes : (∃ l r, cR1 = .node l r) ∧ (∃ l r, cR2 = .node l r) := by
          rcases hord with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
          · rw [hTR] at heqT
            simp only [JoinTree.node.injEq] at heqT
            exact ⟨⟨_, _, heqT.2.1⟩, ⟨_, _, heqT.2.2⟩⟩
          · rw [hTR] at heqT
            simp only [JoinTree.node.injEq] at heqT
            exact ⟨⟨_, _, heqT.1.1⟩, ⟨_, _, heqT.1.2⟩⟩
        rcases hcR with ⟨_, hleaf⟩ | ⟨hleaf, _⟩
        · rcases hTR_nodes.2 with ⟨l, r, heq⟩
          rw [hleaf] at heq; cases heq
        · rcases hTR_nodes.1 with ⟨l, r, heq⟩
          rw [hleaf] at heq; cases heq

/-! ## Section 4: Lemma 6 (Probability Bounds), Main Theorem, Remark 4(1), and Negation -/

/-! ### Elementary Analytic Bounds (Zero Approximation, Pure Finite Sums) -/

/-- Bernoulli bound: for every integer `M ≥ 2`, `(1 - 1 / M)^M < 1 / 2`. -/
lemma one_sub_inv_pow_lt_half {M : ℕ} (hM : 2 ≤ M) :
    ((1 : ℝ) - 1 / (M : ℝ)) ^ M < 1 / 2 := by
  have hMR : (2 : ℝ) ≤ (M : ℝ) := by exact_mod_cast hM
  have hMpos : (0 : ℝ) < (M : ℝ) := by linarith
  have hM1pos : (0 : ℝ) < (M : ℝ) - 1 := by linarith
  have hinv : ((1 : ℝ) - 1 / (M : ℝ))⁻¹ = 1 + 1 / ((M : ℝ) - 1) := by
    field_simp
    ring
  have hbern : (1 : ℝ) + (M : ℝ) * (1 / ((M : ℝ) - 1)) ≤ (1 + 1 / ((M : ℝ) - 1)) ^ M :=
    one_add_mul_le_pow (by have h0 : (0 : ℝ) ≤ 1 / ((M : ℝ) - 1) := div_nonneg zero_le_one hM1pos.le; linarith) M
  have hgt2 : (2 : ℝ) < (1 : ℝ) + (M : ℝ) * (1 / ((M : ℝ) - 1)) := by
    rw [mul_one_div]
    have : (1 : ℝ) < (M : ℝ) / ((M : ℝ) - 1) := by
      rw [one_lt_div hM1pos]; linarith
    linarith
  have hpow_gt2 : (2 : ℝ) < (((1 : ℝ) - 1 / (M : ℝ)) ^ M)⁻¹ := by
    rw [← inv_pow, hinv]
    linarith
  have hpos_lhs : (0 : ℝ) < ((1 : ℝ) - 1 / (M : ℝ)) ^ M := by
    apply pow_pos
    rw [sub_pos, div_lt_one hMpos]
    linarith
  have h1 : (2 : ℝ) * ((1 : ℝ) - 1 / (M : ℝ)) ^ M < 1 := by
    have hmul := mul_lt_mul_of_pos_right hpow_gt2 hpos_lhs
    rwa [inv_mul_cancel₀ (ne_of_gt hpos_lhs)] at hmul
  linarith

/-- Finite geometric tail sum: `∑ k ∈ range n, (1/2)^k = 2 - 2 * (1/2)^n < 2`. -/
lemma sum_half_pow_eq (n : ℕ) :
    ∑ k ∈ Finset.range n, (1 / 2 : ℝ) ^ k = 2 - 2 * (1 / 2 : ℝ) ^ n := by
  induction n with
  | zero => norm_num
  | succ n ih =>
    rw [Finset.sum_range_succ, ih, pow_succ]
    ring

lemma pow_two_pred_ge_two_mul_sub_two (k : ℕ) (hk : 3 ≤ k) : 2 * k - 2 ≤ 2 ^ (k - 1) := by
  obtain ⟨m, rfl⟩ : ∃ m, k = m + 3 := ⟨k - 3, by omega⟩
  induction m with
  | zero => norm_num
  | succ m ih =>
    have h1 : m + 1 + 3 - 1 = (m + 3 - 1) + 1 := by omega
    rw [h1, pow_succ]
    omega

/-- Finite super-exponential series bound from Lemma 6:
`∑ r ∈ Ico 1 (K + 1), 2^r * (1/2)^(2^(r - 1)) ≤ 3` for every `K : ℕ`. -/
lemma sum_B1_tail_le_three (K : ℕ) :
    ∑ r ∈ Finset.Ico 1 (K + 1), (2 : ℝ) ^ r * ((1 / 2 : ℝ) ^ (2 ^ (r - 1))) ≤ 3 := by
  have hterm : ∀ r : ℕ, 3 ≤ r →
      (2 : ℝ) ^ r * ((1 / 2 : ℝ) ^ (2 ^ (r - 1))) ≤ (1 / 2 : ℝ) ^ (r - 2) := by
    intro r hr
    have hexp : 2 * r - 2 ≤ 2 ^ (r - 1) := pow_two_pred_ge_two_mul_sub_two r hr
    have hle : (1 / 2 : ℝ) ^ (2 ^ (r - 1)) ≤ (1 / 2 : ℝ) ^ (2 * r - 2) :=
      pow_le_pow_of_le_one (by norm_num) (by norm_num) hexp
    have hprod : (2 : ℝ) ^ r * ((1 / 2 : ℝ) ^ (2 * r - 2)) = (1 / 2 : ℝ) ^ (r - 2) := by
      have hsub : 2 * r - 2 = r + (r - 2) := by omega
      rw [hsub, pow_add, ← mul_assoc, ← mul_pow]
      norm_num
    calc (2 : ℝ) ^ r * ((1 / 2 : ℝ) ^ (2 ^ (r - 1)))
        ≤ (2 : ℝ) ^ r * ((1 / 2 : ℝ) ^ (2 * r - 2)) := by gcongr
      _ = (1 / 2 : ℝ) ^ (r - 2) := hprod
  by_cases hK0 : K = 0
  · subst hK0; simp
  · by_cases hK1 : K = 1
    · subst hK1; norm_num [Finset.sum_Ico_succ_top]
    · by_cases hK2 : K = 2
      · subst hK2
        have hI : Finset.Ico 1 3 = {1, 2} := by decide
        rw [hI]; norm_num
      · have hK3 : 3 ≤ K := by omega
        have hsplit : Finset.Ico 1 (K + 1) = ({1, 2} : Finset ℕ) ∪ Finset.Ico 3 (K + 1) := by
          ext x
          simp only [Finset.mem_Ico, Finset.mem_union, Finset.mem_insert, Finset.mem_singleton]
          omega
        have hdisj : Disjoint ({1, 2} : Finset ℕ) (Finset.Ico 3 (K + 1)) := by
          rw [Finset.disjoint_left]
          intro x hx1 hx2
          simp only [Finset.mem_insert, Finset.mem_singleton] at hx1
          simp only [Finset.mem_Ico] at hx2
          omega
        rw [hsplit, Finset.sum_union hdisj]
        have h12 : ∑ r ∈ ({1, 2} : Finset ℕ), (2 : ℝ) ^ r * ((1 / 2 : ℝ) ^ (2 ^ (r - 1))) = 2 := by
          norm_num
        have htail_le :
            ∑ r ∈ Finset.Ico 3 (K + 1), (2 : ℝ) ^ r * ((1 / 2 : ℝ) ^ (2 ^ (r - 1))) ≤
            ∑ r ∈ Finset.Ico 3 (K + 1), (1 / 2 : ℝ) ^ (r - 2) :=
          Finset.sum_le_sum fun r hr => hterm r (Finset.mem_Ico.mp hr).1
        have hshift :
            ∑ r ∈ Finset.Ico 3 (K + 1), (1 / 2 : ℝ) ^ (r - 2) =
            (1 / 2 : ℝ) * ∑ j ∈ Finset.range (K - 2), (1 / 2 : ℝ) ^ j := by
          rw [Finset.mul_sum]
          symm
          refine Finset.sum_bij (fun j _ => j + 3) ?_ ?_ ?_ ?_
          · intro j hj; rw [Finset.mem_range] at hj; rw [Finset.mem_Ico]; omega
          · intro j1 _ j2 _ h; omega
          · intro r hr; rw [Finset.mem_Ico] at hr; exact ⟨r - 3, Finset.mem_range.mpr (by omega), by omega⟩
          · intro j _
            rw [show j + 3 - 2 = j + 1 by omega, pow_succ, mul_comm]
        rw [h12]
        have htail_lt1 : ∑ r ∈ Finset.Ico 3 (K + 1), (1 / 2 : ℝ) ^ (r - 2) ≤ 1 := by
          rw [hshift, sum_half_pow_eq]
          have hnn : 0 ≤ (1 / 2 : ℝ) ^ (K - 2) := by positivity
          linarith
        linarith

/-- Finite geometric bound for `B₂`: `∑ j ∈ range H, 2^j * (1/4)^(2^j - 1) < 2`. -/
lemma sum_B2_series_lt_two (H : ℕ) :
    ∑ j ∈ Finset.range H, (2 : ℝ) ^ j * ((1 / 4 : ℝ) ^ (2 ^ j - 1)) < 2 := by
  have hterm : ∀ j : ℕ, (2 : ℝ) ^ j * ((1 / 4 : ℝ) ^ (2 ^ j - 1)) ≤ (1 / 2 : ℝ) ^ j := by
    intro j
    by_cases hj : j = 0
    · subst hj; norm_num
    · have hjle : j ≤ 2 ^ j - 1 := by
        have := Nat.lt_pow_self (n := j) (by omega : 1 < 2)
        omega
      have h1 : (1 / 4 : ℝ) ^ (2 ^ j - 1) ≤ (1 / 4 : ℝ) ^ j :=
        pow_le_pow_of_le_one (by norm_num) (by norm_num) hjle
      have h2 : (2 : ℝ) ^ j * ((1 / 4 : ℝ) ^ j) = (1 / 2 : ℝ) ^ j := by
        rw [← mul_pow]; norm_num
      calc (2 : ℝ) ^ j * ((1 / 4 : ℝ) ^ (2 ^ j - 1))
          ≤ (2 : ℝ) ^ j * ((1 / 4 : ℝ) ^ j) := by gcongr
        _ = (1 / 2 : ℝ) ^ j := h2
  calc ∑ j ∈ Finset.range H, (2 : ℝ) ^ j * ((1 / 4 : ℝ) ^ (2 ^ j - 1))
      ≤ ∑ j ∈ Finset.range H, (1 / 2 : ℝ) ^ j := Finset.sum_le_sum fun j _ => hterm j
    _ = 2 - 2 * (1 / 2 : ℝ) ^ H := sum_half_pow_eq H
    _ < 2 := by
        have hpos : (0 : ℝ) < (1 / 2 : ℝ) ^ H := by positivity
        linarith

/-! ### Lemma 6: Upper Bounds on `Pr[B₁]` and `Pr[B₂]` -/

lemma exponent_B1_B2_gaps {r : ℕ} (hr : 8 ≤ r) :
    2 ^ (r - 2) + 2 + (r + 13) ≤ KB r ∧
    2 ^ (r - 2) + 2 + (r + 10) ≤ 3 * KB r := by
  have hmain : ∀ k : ℕ, 8 ≤ k → k + 15 ≤ 3 * 2 ^ (k - 2) := by
    intro k hk
    obtain ⟨m, rfl⟩ : ∃ m, k = m + 8 := ⟨k - 8, by omega⟩
    induction m with
    | zero => norm_num
    | succ m ih =>
      have h1 : m + 1 + 8 - 2 = (m + 8 - 2) + 1 := by omega
      rw [h1, pow_succ]
      omega
  have h3 := hmain r hr
  have hKB4 : KB r = 4 * 2 ^ (r - 2) := by
    unfold KB
    conv_lhs => rw [show r = (r - 2) + 2 by omega]
    rw [pow_add]; ring
  omega

/-- **Lemma 6 (Part 1):** For every `r ≥ 8`, `Pr[B₁] < 2^(-(2^(r - 2) + 2))`. -/
lemma lemma6_prob_B1 {r : ℕ} (hr : 8 ≤ r) :
    ((Finset.univ.filter fun ι : Fin (2 ^ treeHeight r) → Fin (fanIn r) => EventB1 ι).card : ℝ) /
      ((fanIn r : ℝ) ^ (2 ^ treeHeight r)) <
      ((2 : ℝ) ^ (2 ^ (r - 2) + 2))⁻¹ := by
  obtain ⟨hKB256, hKm_ge, hB2_lt, hsumAB, hA1⟩ := param_basic_ineq hr
  obtain ⟨hc0, hc1, hc2, hc3⟩ := card_clauseTypeOf hr
  set H := treeHeight r
  set m := fanIn r
  set N := 2 ^ H
  set R := scaleGap r
  have hm1 : 1 ≤ m := Nat.one_le_pow (Km r) 2 (by omega)
  have hmR : (0 : ℝ) < (m : ℝ) := by positivity
  set I1 : Finset (Fin m) := Finset.univ.filter fun i => clauseTypeOf r i = 0
  set I2 : Finset (Fin m) := Finset.univ.filter fun i => clauseTypeOf r i = 1
  set I3 : Finset (Fin m) := Finset.univ.filter fun i => clauseTypeOf r i = 2
  set I4 : Finset (Fin m) := Finset.univ.filter fun i => clauseTypeOf r i = 3
  set p1 : ℝ := (countA r : ℝ) / (m : ℝ)
  set p2 : ℝ := (countB r : ℝ) / (m : ℝ)
  set p3 : ℝ := (1 : ℝ) / (m : ℝ)
  have hp2_eq : p2 = ((2 : ℝ) ^ R)⁻¹ := by
    have h2r : 256 ≤ 2 ^ r := hKB256
    simp only [p2, countB, m, fanIn, R, scaleGap, Km, KB]
    push_cast
    have hsub : 4 * 2 ^ r - 2 = (4 * 2 ^ r - 2 - 2 ^ r) + 2 ^ r := by omega
    conv_lhs => rw [hsub, pow_add]
    have hpos1 : (0 : ℝ) < (2 : ℝ) ^ (2 ^ r) := by positivity
    have hpos2 : (0 : ℝ) < (2 : ℝ) ^ (4 * 2 ^ r - 2 - 2 ^ r) := by positivity
    field_simp
  have hp1_gt_p2 : p2 ≤ p1 := by
    simp only [p1, p2]
    gcongr
    have : countB r ≤ countA r := by
      unfold countA countB fanIn
      have h4 : 2 ^ (KB r + 2) ≤ 2 ^ Km r := Nat.pow_le_pow_right (by omega) hKm_ge
      have hmul : 2 ^ (KB r + 2) = 4 * 2 ^ KB r := by rw [pow_add]; ring
      have hpos : 2 ≤ 2 ^ KB r := by
        calc 2 = 2 ^ 1 := by norm_num
          _ ≤ 2 ^ KB r := Nat.pow_le_pow_right (by omega) (by omega)
      omega
    exact_mod_cast this
  have h1mp2_nonneg : 0 ≤ 1 - p2 := by
    have : countB r ≤ m := by omega
    have hle1 : p2 ≤ 1 := by
      simp only [p2]; rw [div_le_one hmR]; exact_mod_cast this
    linarith
  have h1mp2_le1 : 1 - p2 ≤ 1 := by
    have : 0 ≤ p2 := by positivity
    linarith
  -- Bound a single sub-event `{2 ∈ M(w) ∧ 3 ∈ M(w) ∧ c ∉ M(child)}` for `c ∈ {0, 1}`
  have hsub_ev : ∀ (w child : Finset (Fin N)) (s : ℕ) (hs_w : w.card = 2 * s)
      (hs_c : child.card = s) (c : Fin 4) (hc_le : ((Finset.univ.filter fun i : Fin m =>
        clauseTypeOf r i = c).card : ℝ) / (m : ℝ) ≥ p2) (hc_ne2 : c ≠ 2) (hc_ne3 : c ≠ 3),
      ((Finset.univ.filter fun ι : Fin N → Fin m =>
        (2 : Fin 4) ∈ w.image (fun pos => clauseTypeOf r (ι pos)) ∧
        (3 : Fin 4) ∈ w.image (fun pos => clauseTypeOf r (ι pos)) ∧
        c ∉ child.image (fun pos => clauseTypeOf r (ι pos))).card : ℝ) / ((m : ℝ) ^ N) ≤
      4 * (s : ℝ) ^ 2 * p3 * p3 * (1 - p2) ^ (s - 2) := by
    intro w child s hs_w hs_c c hc_le hc_ne2 hc_ne3
    set Ic : Finset (Fin m) := Finset.univ.filter fun i => clauseTypeOf r i = c
    set Pairs : Finset (Fin N × Fin N) := (w ×ˢ w).filter fun p => p.1 ≠ p.2
    have hcover :
        (Finset.univ.filter fun ι : Fin N → Fin m =>
          (2 : Fin 4) ∈ w.image (fun pos => clauseTypeOf r (ι pos)) ∧
          (3 : Fin 4) ∈ w.image (fun pos => clauseTypeOf r (ι pos)) ∧
          c ∉ child.image (fun pos => clauseTypeOf r (ι pos))) ⊆
        Pairs.biUnion (fun uv =>
          Finset.univ.filter fun ι : Fin N → Fin m =>
            ∀ pos ∈ ({uv.1, uv.2} ∪ ((child.erase uv.1).erase uv.2) : Finset (Fin N)),
              ι pos ∈ (if pos = uv.1 then I3 else if pos = uv.2 then I4 else Finset.univ \ Ic)) := by
      intro ι hι
      rcases (Finset.mem_filter.mp hι).2 with ⟨h2, h3, hnc⟩
      rcases Finset.mem_image.mp h2 with ⟨u, huw, hu2⟩
      rcases Finset.mem_image.mp h3 with ⟨v, hvw, hv3⟩
      have huv : u ≠ v := by
        intro h; subst h; rw [hu2] at hv3; exact absurd hv3 (by decide)
      refine Finset.mem_biUnion.mpr ⟨(u, v),
        Finset.mem_filter.mpr ⟨Finset.mem_product.mpr ⟨huw, hvw⟩, huv⟩,
        Finset.mem_filter.mpr ⟨Finset.mem_univ _, fun pos hpos => ?_⟩⟩
      by_cases hp1 : pos = u
      · subst hp1; simp [I3, hu2]
      · by_cases hp2 : pos = v
        · subst hp2; simp [hp1, I4, hv3]
        · simp only [hp1, hp2, ↓reduceIte, Finset.mem_sdiff, Finset.mem_univ, true_and, Ic,
            Finset.mem_filter]
          simp only [Finset.mem_union, Finset.mem_insert, Finset.mem_singleton, Finset.mem_erase,
            hp1, hp2, false_or] at hpos
          intro hce
          exact hnc (Finset.mem_image.mpr ⟨pos, hpos.2.2, hce⟩)
    have hpair_bound : ∀ uv ∈ Pairs,
        ((Finset.univ.filter fun ι : Fin N → Fin m =>
            ∀ pos ∈ ({uv.1, uv.2} ∪ ((child.erase uv.1).erase uv.2) : Finset (Fin N)),
              ι pos ∈ (if pos = uv.1 then I3 else if pos = uv.2 then I4 else Finset.univ \ Ic)).card : ℝ) /
          ((m : ℝ) ^ N) ≤ p3 * p3 * (1 - p2) ^ (s - 2) := by
      intro ⟨u, v⟩ huv
      have hne : u ≠ v := (Finset.mem_filter.mp huv).2
      set S_rest : Finset (Fin N) := (child.erase u).erase v
      rw [card_filter_pi_eq hm1]
      have hdisj1 : Disjoint ({u, v} : Finset (Fin N)) S_rest := by
        rw [Finset.disjoint_left]
        intro x hx1 hx2
        simp only [Finset.mem_insert, Finset.mem_singleton] at hx1
        simp only [S_rest, Finset.mem_erase] at hx2
        rcases hx1 with rfl | rfl
        · exact hx2.2.1 rfl
        · exact hx2.1 rfl
      rw [Finset.prod_union hdisj1, Finset.prod_pair hne]
      simp only [↓reduceIte, hne.symm]
      have hI3 : (I3.card : ℝ) / (m : ℝ) = p3 := by simp [I3, hc2, p3]
      have hI4 : (I4.card : ℝ) / (m : ℝ) = p3 := by simp [I4, hc3, p3]
      have hrest : ∀ pos ∈ S_rest,
          (((if pos = u then I3 else if pos = v then I4 else Finset.univ \ Ic).card : ℝ) / (m : ℝ)) =
          1 - (Ic.card : ℝ) / (m : ℝ) := by
        intro pos hpos
        simp only [S_rest, Finset.mem_erase] at hpos
        simp only [hpos.1, hpos.2.1, ↓reduceIte]
        rw [Finset.card_sdiff, Finset.inter_eq_left.mpr (Finset.subset_univ Ic),
          Finset.card_univ, Fintype.card_fin]
        have hle_m : Ic.card ≤ m := by
          have := Finset.card_le_univ Ic
          rwa [Fintype.card_fin] at this
        rw [Nat.cast_sub hle_m, sub_div, div_self (ne_of_gt hmR)]
      rw [Finset.prod_congr rfl hrest, Finset.prod_const, hI3, hI4]
      have hcard_ge : s - 2 ≤ S_rest.card := by
        change s - 2 ≤ ((child.erase u).erase v).card
        have h1 : child.card - 1 ≤ (child.erase u).card := by
          by_cases hu : u ∈ child
          · rw [Finset.card_erase_of_mem hu]
          · rw [Finset.erase_eq_of_notMem hu]; omega
        have h2 : (child.erase u).card - 1 ≤ ((child.erase u).erase v).card := by
          by_cases hv : v ∈ child.erase u
          · rw [Finset.card_erase_of_mem hv]
          · rw [Finset.erase_eq_of_notMem hv]; omega
        omega
      have h1mc_le : 1 - (Ic.card : ℝ) / (m : ℝ) ≤ 1 - p2 := by linarith
      have h1mc_nn : 0 ≤ 1 - (Ic.card : ℝ) / (m : ℝ) := by
        have hle_m : Ic.card ≤ m := by
          have := Finset.card_le_univ Ic; rwa [Fintype.card_fin] at this
        have : (Ic.card : ℝ) / (m : ℝ) ≤ 1 := by
          rw [div_le_one hmR]; exact_mod_cast hle_m
        linarith
      have hpow_le : (1 - (Ic.card : ℝ) / (m : ℝ)) ^ S_rest.card ≤ (1 - p2) ^ (s - 2) := by
        calc (1 - (Ic.card : ℝ) / (m : ℝ)) ^ S_rest.card
            ≤ (1 - p2) ^ S_rest.card := pow_le_pow_left₀ h1mc_nn h1mc_le _
          _ ≤ (1 - p2) ^ (s - 2) := pow_le_pow_of_le_one h1mp2_nonneg h1mp2_le1 hcard_ge
      gcongr
    have hPairs_card : (Pairs.card : ℝ) ≤ 4 * (s : ℝ) ^ 2 := by
      have hsubP : Pairs ⊆ w ×ˢ w := Finset.filter_subset _ _
      have hle : Pairs.card ≤ (2 * s) * (2 * s) := by
        calc Pairs.card ≤ (w ×ˢ w).card := Finset.card_le_card hsubP
          _ = w.card * w.card := Finset.card_product w w
          _ = (2 * s) * (2 * s) := by rw [hs_w]
      have hleR : (Pairs.card : ℝ) ≤ ((2 * s) * (2 * s) : ℕ) := by exact_mod_cast hle
      push_cast at hleR
      linarith
    have hunion :
        ((Finset.univ.filter fun ι : Fin N → Fin m =>
          (2 : Fin 4) ∈ w.image (fun pos => clauseTypeOf r (ι pos)) ∧
          (3 : Fin 4) ∈ w.image (fun pos => clauseTypeOf r (ι pos)) ∧
          c ∉ child.image (fun pos => clauseTypeOf r (ι pos))).card : ℝ) / ((m : ℝ) ^ N) ≤
        ∑ uv ∈ Pairs, ((Finset.univ.filter fun ι : Fin N → Fin m =>
          ∀ pos ∈ ({uv.1, uv.2} ∪ ((child.erase uv.1).erase uv.2) : Finset (Fin N)),
            ι pos ∈ (if pos = uv.1 then I3 else if pos = uv.2 then I4 else Finset.univ \ Ic)).card : ℝ) /
          ((m : ℝ) ^ N) := by
      rw [← Finset.sum_div]
      gcongr
      exact_mod_cast le_trans (Finset.card_le_card hcover) Finset.card_biUnion_le
    calc ((Finset.univ.filter fun ι : Fin N → Fin m =>
          (2 : Fin 4) ∈ w.image (fun pos => clauseTypeOf r (ι pos)) ∧
          (3 : Fin 4) ∈ w.image (fun pos => clauseTypeOf r (ι pos)) ∧
          c ∉ child.image (fun pos => clauseTypeOf r (ι pos))).card : ℝ) / ((m : ℝ) ^ N)
        ≤ _ := hunion
      _ ≤ ∑ _uv ∈ Pairs, (p3 * p3 * (1 - p2) ^ (s - 2)) := Finset.sum_le_sum hpair_bound
      _ = (Pairs.card : ℝ) * (p3 * p3 * (1 - p2) ^ (s - 2)) := by
          rw [Finset.sum_const, nsmul_eq_mul]
      _ ≤ (4 * (s : ℝ) ^ 2) * (p3 * p3 * (1 - p2) ^ (s - 2)) := by
          gcongr
      _ = 4 * (s : ℝ) ^ 2 * p3 * p3 * (1 - p2) ^ (s - 2) := by ring
  -- Union bound over all `(j, idx)` and the 4 child-missing cases
  have hB1_node : ∀ (j : Fin H) (idx : Fin (2 ^ (H - (j.val + 1)))),
      ((Finset.univ.filter fun ι : Fin N → Fin m =>
        (2 : Fin 4) ∈ nodeTypes ι (j.val + 1) idx.val ∧
        (3 : Fin 4) ∈ nodeTypes ι (j.val + 1) idx.val ∧
        ((0 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val) ∨
         (1 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val) ∨
         (0 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val + 1) ∨
         (1 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val + 1))).card : ℝ) / ((m : ℝ) ^ N) ≤
      16 * ((2 ^ j.val : ℕ) : ℝ) ^ 2 * p3 * p3 * (1 - p2) ^ (2 ^ j.val - 2) := by
    intro j idx
    have hw_card : (blockSet H (j.val + 1) idx.val).card = 2 * 2 ^ j.val := by
      rw [card_blockSet H (j.val + 1) (by omega) idx, pow_succ, mul_comm]
    let idxL : Fin (2 ^ (H - j.val)) := ⟨2 * idx.val, by
      have : 2 ^ (H - j.val) = 2 * 2 ^ (H - (j.val + 1)) := by
        rw [show H - j.val = (H - (j.val + 1)) + 1 by omega, pow_succ, mul_comm]
      have := idx.isLt; omega⟩
    let idxR : Fin (2 ^ (H - j.val)) := ⟨2 * idx.val + 1, by
      have : 2 ^ (H - j.val) = 2 * 2 ^ (H - (j.val + 1)) := by
        rw [show H - j.val = (H - (j.val + 1)) + 1 by omega, pow_succ, mul_comm]
      have := idx.isLt; omega⟩
    have hcL_card : (blockSet H j.val (2 * idx.val)).card = 2 ^ j.val :=
      card_blockSet H j.val (by omega) idxL
    have hcR_card : (blockSet H j.val (2 * idx.val + 1)).card = 2 ^ j.val :=
      card_blockSet H j.val (by omega) idxR
    have h0ge : ((Finset.univ.filter fun i : Fin m => clauseTypeOf r i = 0).card : ℝ) / (m : ℝ) ≥ p2 := by
      rw [hc0]; exact hp1_gt_p2
    have h1ge : ((Finset.univ.filter fun i : Fin m => clauseTypeOf r i = 1).card : ℝ) / (m : ℝ) ≥ p2 := by
      rw [hc1]
    have hb1 := hsub_ev (blockSet H (j.val + 1) idx.val) (blockSet H j.val (2 * idx.val))
      (2 ^ j.val) hw_card hcL_card 0 h0ge (by decide) (by decide)
    have hb2 := hsub_ev (blockSet H (j.val + 1) idx.val) (blockSet H j.val (2 * idx.val))
      (2 ^ j.val) hw_card hcL_card 1 h1ge (by decide) (by decide)
    have hb3 := hsub_ev (blockSet H (j.val + 1) idx.val) (blockSet H j.val (2 * idx.val + 1))
      (2 ^ j.val) hw_card hcR_card 0 h0ge (by decide) (by decide)
    have hb4 := hsub_ev (blockSet H (j.val + 1) idx.val) (blockSet H j.val (2 * idx.val + 1))
      (2 ^ j.val) hw_card hcR_card 1 h1ge (by decide) (by decide)
    -- Union of the 4 events (matching `hb1..hb4` syntactically to avoid `whnf` unfolding)
    set S1 := Finset.univ.filter fun ι : Fin N → Fin m =>
      (2 : Fin 4) ∈ (blockSet H (j.val + 1) idx.val).image (fun pos => clauseTypeOf r (ι pos)) ∧
      (3 : Fin 4) ∈ (blockSet H (j.val + 1) idx.val).image (fun pos => clauseTypeOf r (ι pos)) ∧
      (0 : Fin 4) ∉ (blockSet H j.val (2 * idx.val)).image (fun pos => clauseTypeOf r (ι pos))
    set S2 := Finset.univ.filter fun ι : Fin N → Fin m =>
      (2 : Fin 4) ∈ (blockSet H (j.val + 1) idx.val).image (fun pos => clauseTypeOf r (ι pos)) ∧
      (3 : Fin 4) ∈ (blockSet H (j.val + 1) idx.val).image (fun pos => clauseTypeOf r (ι pos)) ∧
      (1 : Fin 4) ∉ (blockSet H j.val (2 * idx.val)).image (fun pos => clauseTypeOf r (ι pos))
    set S3 := Finset.univ.filter fun ι : Fin N → Fin m =>
      (2 : Fin 4) ∈ (blockSet H (j.val + 1) idx.val).image (fun pos => clauseTypeOf r (ι pos)) ∧
      (3 : Fin 4) ∈ (blockSet H (j.val + 1) idx.val).image (fun pos => clauseTypeOf r (ι pos)) ∧
      (0 : Fin 4) ∉ (blockSet H j.val (2 * idx.val + 1)).image (fun pos => clauseTypeOf r (ι pos))
    set S4 := Finset.univ.filter fun ι : Fin N → Fin m =>
      (2 : Fin 4) ∈ (blockSet H (j.val + 1) idx.val).image (fun pos => clauseTypeOf r (ι pos)) ∧
      (3 : Fin 4) ∈ (blockSet H (j.val + 1) idx.val).image (fun pos => clauseTypeOf r (ι pos)) ∧
      (1 : Fin 4) ∉ (blockSet H j.val (2 * idx.val + 1)).image (fun pos => clauseTypeOf r (ι pos))
    have hcov : (Finset.univ.filter fun ι : Fin N → Fin m =>
        (2 : Fin 4) ∈ nodeTypes ι (j.val + 1) idx.val ∧
        (3 : Fin 4) ∈ nodeTypes ι (j.val + 1) idx.val ∧
        ((0 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val) ∨
         (1 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val) ∨
         (0 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val + 1) ∨
         (1 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val + 1))) ⊆
        ((S1 ∪ S2) ∪ S3) ∪ S4 := by
      intro ι hι
      simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_union,
        S1, S2, S3, S4] at hι ⊢
      simp only [nodeTypes] at hι
      rcases hι with ⟨h2, h3, h0L | h1L | h0R | h1R⟩
      · exact Or.inl (Or.inl (Or.inl ⟨h2, h3, h0L⟩))
      · exact Or.inl (Or.inl (Or.inr ⟨h2, h3, h1L⟩))
      · exact Or.inl (Or.inr ⟨h2, h3, h0R⟩)
      · exact Or.inr ⟨h2, h3, h1R⟩
    have hcard_le : (((Finset.univ.filter fun ι : Fin N → Fin m =>
        (2 : Fin 4) ∈ nodeTypes ι (j.val + 1) idx.val ∧
        (3 : Fin 4) ∈ nodeTypes ι (j.val + 1) idx.val ∧
        ((0 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val) ∨
         (1 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val) ∨
         (0 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val + 1) ∨
         (1 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val + 1))).card : ℝ)) ≤
        (S1.card : ℝ) + (S2.card : ℝ) + (S3.card : ℝ) + (S4.card : ℝ) := by
      have h1 := Finset.card_le_card hcov
      have h2 := Finset.card_union_le ((S1 ∪ S2) ∪ S3) S4
      have h3 := Finset.card_union_le (S1 ∪ S2) S3
      have h4 := Finset.card_union_le S1 S2
      exact_mod_cast le_trans h1 (by omega)
    have hdiv_le : ((Finset.univ.filter fun ι : Fin N → Fin m =>
        (2 : Fin 4) ∈ nodeTypes ι (j.val + 1) idx.val ∧
        (3 : Fin 4) ∈ nodeTypes ι (j.val + 1) idx.val ∧
        ((0 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val) ∨
         (1 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val) ∨
         (0 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val + 1) ∨
         (1 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val + 1))).card : ℝ) / ((m : ℝ) ^ N) ≤
        (S1.card : ℝ) / ((m : ℝ) ^ N) + (S2.card : ℝ) / ((m : ℝ) ^ N) +
        (S3.card : ℝ) / ((m : ℝ) ^ N) + (S4.card : ℝ) / ((m : ℝ) ^ N) := by
      rw [← add_div, ← add_div, ← add_div]
      gcongr
    calc ((Finset.univ.filter fun ι : Fin N → Fin m =>
          (2 : Fin 4) ∈ nodeTypes ι (j.val + 1) idx.val ∧
          (3 : Fin 4) ∈ nodeTypes ι (j.val + 1) idx.val ∧
          ((0 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val) ∨
           (1 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val) ∨
           (0 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val + 1) ∨
           (1 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val + 1))).card : ℝ) / ((m : ℝ) ^ N)
        ≤ (S1.card : ℝ) / ((m : ℝ) ^ N) + (S2.card : ℝ) / ((m : ℝ) ^ N) +
          (S3.card : ℝ) / ((m : ℝ) ^ N) + (S4.card : ℝ) / ((m : ℝ) ^ N) := hdiv_le
      _ ≤ 4 * ((2 ^ j.val : ℕ) : ℝ) ^ 2 * p3 * p3 * (1 - p2) ^ (2 ^ j.val - 2) +
          4 * ((2 ^ j.val : ℕ) : ℝ) ^ 2 * p3 * p3 * (1 - p2) ^ (2 ^ j.val - 2) +
          4 * ((2 ^ j.val : ℕ) : ℝ) ^ 2 * p3 * p3 * (1 - p2) ^ (2 ^ j.val - 2) +
          4 * ((2 ^ j.val : ℕ) : ℝ) ^ 2 * p3 * p3 * (1 - p2) ^ (2 ^ j.val - 2) :=
          add_le_add (add_le_add (add_le_add hb1 hb2) hb3) hb4
      _ = 16 * ((2 ^ j.val : ℕ) : ℝ) ^ 2 * p3 * p3 * (1 - p2) ^ (2 ^ j.val - 2) := by ring
  -- Sum over all `j : Fin H` and `idx : Fin (2^(H - (j + 1)))`
  have hB1_sum :
      ((Finset.univ.filter fun ι : Fin N → Fin m => EventB1 ι).card : ℝ) / ((m : ℝ) ^ N) ≤
      8 * (N : ℝ) * p3 * p3 * ∑ j ∈ Finset.range H, (2 : ℝ) ^ j * (1 - p2) ^ (2 ^ j - 2) := by
    have hcov : (Finset.univ.filter fun ι : Fin N → Fin m => EventB1 ι) ⊆
        Finset.univ.biUnion (fun j : Fin H =>
          Finset.univ.biUnion (fun idx : Fin (2 ^ (H - (j.val + 1))) =>
            Finset.univ.filter fun ι : Fin N → Fin m =>
              (2 : Fin 4) ∈ nodeTypes ι (j.val + 1) idx.val ∧
              (3 : Fin 4) ∈ nodeTypes ι (j.val + 1) idx.val ∧
              ((0 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val) ∨
               (1 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val) ∨
               (0 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val + 1) ∨
               (1 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val + 1)))) := by
      intro ι hι
      rcases (Finset.mem_filter.mp hι).2 with ⟨j, idx, h⟩
      exact Finset.mem_biUnion.mpr ⟨j, Finset.mem_univ _,
        Finset.mem_biUnion.mpr ⟨idx, Finset.mem_univ _, Finset.mem_filter.mpr ⟨Finset.mem_univ _, h⟩⟩⟩
    have hcard_le : ((Finset.univ.filter fun ι : Fin N → Fin m => EventB1 ι).card : ℝ) ≤
        ∑ j : Fin H, ∑ idx : Fin (2 ^ (H - (j.val + 1))),
          ((Finset.univ.filter fun ι : Fin N → Fin m =>
            (2 : Fin 4) ∈ nodeTypes ι (j.val + 1) idx.val ∧
            (3 : Fin 4) ∈ nodeTypes ι (j.val + 1) idx.val ∧
            ((0 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val) ∨
             (1 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val) ∨
             (0 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val + 1) ∨
             (1 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val + 1))).card : ℝ) := by
      have h1 := le_trans (Finset.card_le_card hcov) Finset.card_biUnion_le
      have h2 : ∑ j : Fin H, (Finset.univ.biUnion fun idx : Fin (2 ^ (H - (j.val + 1))) =>
            Finset.univ.filter fun ι : Fin N → Fin m =>
              (2 : Fin 4) ∈ nodeTypes ι (j.val + 1) idx.val ∧
              (3 : Fin 4) ∈ nodeTypes ι (j.val + 1) idx.val ∧
              ((0 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val) ∨
               (1 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val) ∨
               (0 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val + 1) ∨
               (1 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val + 1))).card ≤
          ∑ j : Fin H, ∑ idx : Fin (2 ^ (H - (j.val + 1))),
            (Finset.univ.filter fun ι : Fin N → Fin m =>
              (2 : Fin 4) ∈ nodeTypes ι (j.val + 1) idx.val ∧
              (3 : Fin 4) ∈ nodeTypes ι (j.val + 1) idx.val ∧
              ((0 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val) ∨
               (1 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val) ∨
               (0 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val + 1) ∨
               (1 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val + 1))).card :=
        Finset.sum_le_sum fun j _ => Finset.card_biUnion_le
      exact_mod_cast le_trans h1 h2
    calc ((Finset.univ.filter fun ι : Fin N → Fin m => EventB1 ι).card : ℝ) / ((m : ℝ) ^ N)
        ≤ (∑ j : Fin H, ∑ idx : Fin (2 ^ (H - (j.val + 1))),
            ((Finset.univ.filter fun ι : Fin N → Fin m => _).card : ℝ)) / ((m : ℝ) ^ N) := by
            gcongr
      _ = ∑ j : Fin H, ∑ idx : Fin (2 ^ (H - (j.val + 1))),
            ((Finset.univ.filter fun ι : Fin N → Fin m => _).card : ℝ) / ((m : ℝ) ^ N) := by
            rw [Finset.sum_div]; refine Finset.sum_congr rfl fun j _ => Finset.sum_div _ _ _
      _ ≤ ∑ j : Fin H, ∑ _idx : Fin (2 ^ (H - (j.val + 1))),
            (16 * ((2 ^ j.val : ℕ) : ℝ) ^ 2 * p3 * p3 * (1 - p2) ^ (2 ^ j.val - 2)) :=
            Finset.sum_le_sum fun j _ => Finset.sum_le_sum fun idx _ => hB1_node j idx
      _ = ∑ j : Fin H, (8 * (N : ℝ) * p3 * p3 * ((2 : ℝ) ^ j.val * (1 - p2) ^ (2 ^ j.val - 2))) := by
            refine Finset.sum_congr rfl fun j _ => ?_
            rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
            have hpowN : ((2 ^ (H - (j.val + 1)) : ℕ) : ℝ) * (2 : ℝ) * (2 : ℝ) ^ j.val = (N : ℝ) := by
              push_cast
              have hexp : H - (j.val + 1) + 1 + j.val = H := by omega
              calc (2 : ℝ) ^ (H - (j.val + 1)) * 2 * (2 : ℝ) ^ j.val
                  = (2 : ℝ) ^ (H - (j.val + 1) + 1 + j.val) := by rw [pow_add, pow_succ]
                _ = (2 : ℝ) ^ H := by rw [hexp]
                _ = (N : ℝ) := by simp [N]
            push_cast
            calc (2 : ℝ) ^ (H - (j.val + 1)) *
                  (16 * ((2 : ℝ) ^ j.val) ^ 2 * p3 * p3 * (1 - p2) ^ (2 ^ j.val - 2))
                = 8 * ((2 : ℝ) ^ (H - (j.val + 1)) * 2 * (2 : ℝ) ^ j.val) * p3 * p3 *
                    ((2 : ℝ) ^ j.val * (1 - p2) ^ (2 ^ j.val - 2)) := by ring
              _ = 8 * (N : ℝ) * p3 * p3 * ((2 : ℝ) ^ j.val * (1 - p2) ^ (2 ^ j.val - 2)) := by
                  rw [show ((2 : ℝ) ^ (H - (j.val + 1)) * 2 * (2 : ℝ) ^ j.val) = (N : ℝ) by
                    simpa using hpowN]
      _ = 8 * (N : ℝ) * p3 * p3 * ∑ j ∈ Finset.range H, (2 : ℝ) ^ j * (1 - p2) ^ (2 ^ j - 2) := by
            rw [← Finset.mul_sum,
              Fin.sum_univ_eq_sum_range (fun j => (2 : ℝ) ^ j * (1 - p2) ^ (2 ^ j - 2)) H]
  -- Split the sum over `j ∈ range H` at `R + 1`: `0..R` (< 2 * 2^R) and `R+1..H-1` (≤ 3 * 2^R)
  have hR_lt_H : R + 1 ≤ H := by
    have h2r : 256 ≤ 2 ^ r := hKB256
    unfold R scaleGap H treeHeight Km KB
    omega
  have hR_ge2 : 2 ≤ R := by
    have h2r : 256 ≤ 2 ^ r := hKB256
    unfold R scaleGap Km KB
    omega
  have hsum_split :
      ∑ j ∈ Finset.range H, (2 : ℝ) ^ j * (1 - p2) ^ (2 ^ j - 2) < 5 * (2 : ℝ) ^ R := by
    have hpart : Finset.range H = Finset.range (R + 1) ∪ Finset.Ico (R + 1) H := by
      ext j; simp only [Finset.mem_range, Finset.mem_union, Finset.mem_Ico]; omega
    have hdisj : Disjoint (Finset.range (R + 1)) (Finset.Ico (R + 1) H) := by
      rw [Finset.disjoint_left]; intro j h1 h2
      rw [Finset.mem_range] at h1; rw [Finset.mem_Ico] at h2; omega
    rw [hpart, Finset.sum_union hdisj]
    have hlow : ∑ j ∈ Finset.range (R + 1), (2 : ℝ) ^ j * (1 - p2) ^ (2 ^ j - 2) < 2 * (2 : ℝ) ^ R := by
      have hle : ∑ j ∈ Finset.range (R + 1), (2 : ℝ) ^ j * (1 - p2) ^ (2 ^ j - 2) ≤
          ∑ j ∈ Finset.range (R + 1), (2 : ℝ) ^ j := by
        refine Finset.sum_le_sum fun j _ => ?_
        have h1 : (1 - p2) ^ (2 ^ j - 2) ≤ 1 := pow_le_one₀ h1mp2_nonneg h1mp2_le1
        have h2 : (0 : ℝ) ≤ (2 : ℝ) ^ j := by positivity
        nlinarith
      have hgeom : ∑ j ∈ Finset.range (R + 1), (2 : ℝ) ^ j = 2 * (2 : ℝ) ^ R - 1 := by
        have haux : ∀ M : ℕ, ∑ j ∈ Finset.range (M + 1), (2 : ℝ) ^ j = 2 * (2 : ℝ) ^ M - 1 := by
          intro M
          induction M with
          | zero => norm_num
          | succ n ih =>
            rw [Finset.sum_range_succ, ih, pow_succ]
            ring
        exact haux R
      linarith
    have hhigh : ∑ j ∈ Finset.Ico (R + 1) H, (2 : ℝ) ^ j * (1 - p2) ^ (2 ^ j - 2) ≤ 3 * (2 : ℝ) ^ R := by
      have hbern : (1 - p2) ^ (2 ^ R) < 1 / 2 := by
        rw [hp2_eq, ← one_div]
        have h2R_ge2 : 2 ≤ 2 ^ R := by
          calc 2 = 2 ^ 1 := by norm_num
            _ ≤ 2 ^ R := Nat.pow_le_pow_right (by omega) (by omega)
        have := one_sub_inv_pow_lt_half h2R_ge2
        simpa using this
      have hshift :
          ∑ j ∈ Finset.Ico (R + 1) H, (2 : ℝ) ^ j * (1 - p2) ^ (2 ^ j - 2) =
          ∑ k ∈ Finset.Ico 1 (H - R), (2 : ℝ) ^ (R + k) * (1 - p2) ^ (2 ^ (R + k) - 2) := by
        refine Finset.sum_bij (fun j _ => j - R) ?_ ?_ ?_ ?_
        · intro j hj; rw [Finset.mem_Ico] at hj ⊢; omega
        · intro j1 hj1 j2 hj2 heq; rw [Finset.mem_Ico] at hj1 hj2; omega
        · intro k hk; rw [Finset.mem_Ico] at hk
          exact ⟨R + k, Finset.mem_Ico.mpr (by omega), by omega⟩
        · intro j hj; rw [Finset.mem_Ico] at hj; rw [Nat.add_sub_cancel' (by omega)]
      rw [hshift]
      have hterm_le : ∀ k ∈ Finset.Ico 1 (H - R),
          (2 : ℝ) ^ (R + k) * (1 - p2) ^ (2 ^ (R + k) - 2) ≤
          (2 : ℝ) ^ R * ((2 : ℝ) ^ k * ((1 / 2 : ℝ) ^ (2 ^ (k - 1)))) := by
        intro k hk
        have hk1 : 1 ≤ k := (Finset.mem_Ico.mp hk).1
        have hexp_ge : 2 ^ R * 2 ^ (k - 1) ≤ 2 ^ (R + k) - 2 := by
          have h2R4 : 4 ≤ 2 ^ R := by
            calc 4 = 2 ^ 2 := by norm_num
              _ ≤ 2 ^ R := Nat.pow_le_pow_right (by omega) hR_ge2
          have h1 : 2 ^ (R + k) = 2 * (2 ^ R * 2 ^ (k - 1)) := by
            rw [show R + k = R + (k - 1) + 1 by omega, pow_succ, pow_add]; ring
          have h2 : 2 ≤ 2 ^ R * 2 ^ (k - 1) := by
            have := Nat.one_le_pow (k - 1) 2 (by omega)
            nlinarith
          omega
        have hpow_le : (1 - p2) ^ (2 ^ (R + k) - 2) ≤ (1 / 2 : ℝ) ^ (2 ^ (k - 1)) :=
          calc (1 - p2) ^ (2 ^ (R + k) - 2)
              ≤ (1 - p2) ^ (2 ^ R * 2 ^ (k - 1)) :=
                pow_le_pow_of_le_one h1mp2_nonneg h1mp2_le1 hexp_ge
            _ = ((1 - p2) ^ (2 ^ R)) ^ (2 ^ (k - 1)) := pow_mul _ _ _
            _ ≤ (1 / 2 : ℝ) ^ (2 ^ (k - 1)) :=
                pow_le_pow_left₀ (by positivity) hbern.le _
        rw [pow_add, mul_assoc]
        gcongr
      calc ∑ k ∈ Finset.Ico 1 (H - R), (2 : ℝ) ^ (R + k) * (1 - p2) ^ (2 ^ (R + k) - 2)
          ≤ ∑ k ∈ Finset.Ico 1 (H - R),
              (2 : ℝ) ^ R * ((2 : ℝ) ^ k * ((1 / 2 : ℝ) ^ (2 ^ (k - 1)))) :=
            Finset.sum_le_sum hterm_le
        _ = (2 : ℝ) ^ R * ∑ k ∈ Finset.Ico 1 (H - R), (2 : ℝ) ^ k * ((1 / 2 : ℝ) ^ (2 ^ (k - 1))) :=
            (Finset.mul_sum _ _ _).symm
        _ ≤ (2 : ℝ) ^ R * 3 := by
            have hHR : H - R = (H - R - 1) + 1 := by omega
            rw [hHR]
            have := sum_B1_tail_le_three (H - R - 1)
            gcongr
        _ = 3 * (2 : ℝ) ^ R := by ring
    linarith
  -- Combine: `Pr[B₁] < 8 * N * p3^2 * (5 * 2^R) = 40 * t / B < 2^(-(2^(r-2) + 2))`
  have hfinal : 8 * (N : ℝ) * p3 * p3 * (5 * (2 : ℝ) ^ R) ≤ ((2 : ℝ) ^ (2 ^ (r - 2) + 2))⁻¹ := by
    have hN_eq : (N : ℝ) = (paramT r : ℝ) * (m : ℝ) := by
      have := (counterexampleG_clog_and_paramT hr).2.2
      exact_mod_cast this.symm
    have hsimp : 8 * (N : ℝ) * p3 * p3 * (5 * (2 : ℝ) ^ R) =
        40 * (paramT r : ℝ) / (countB r : ℝ) := by
      rw [hN_eq]
      have h2R : (2 : ℝ) ^ R = (m : ℝ) / (countB r : ℝ) := by
        have h1 := hp2_eq
        simp only [p2] at h1
        have hBpos : (0 : ℝ) < (countB r : ℝ) := by
          unfold countB; positivity
        rw [eq_div_iff (ne_of_gt hBpos)]
        have := congrArg Inv.inv h1
        simp only [inv_inv, inv_div] at this
        rw [← this]
        field_simp
      rw [h2R]
      simp only [p3]
      have hBpos : (0 : ℝ) < (countB r : ℝ) := by unfold countB; positivity
      field_simp
      ring
    rw [hsimp]
    have h40 : (40 : ℝ) * (paramT r : ℝ) ≤ (2 : ℝ) ^ (r + 13) := by
      unfold paramT
      push_cast
      conv_rhs => rw [show r + 13 = (r + 7) + 6 by omega, pow_add]
      have hpos : (0 : ℝ) < (2 : ℝ) ^ (r + 7) := by positivity
      linarith [show (2 : ℝ) ^ 6 = 64 by norm_num]
    have hB_cast : (countB r : ℝ) = (2 : ℝ) ^ KB r := by unfold countB; push_cast; rfl
    rw [hB_cast, inv_eq_one_div, div_le_div_iff₀ (by positivity) (by positivity), one_mul]
    calc 40 * (paramT r : ℝ) * (2 : ℝ) ^ (2 ^ (r - 2) + 2)
        ≤ (2 : ℝ) ^ (r + 13) * (2 : ℝ) ^ (2 ^ (r - 2) + 2) := by gcongr
      _ = (2 : ℝ) ^ (2 ^ (r - 2) + 2 + (r + 13)) := by rw [← pow_add, add_comm]
      _ ≤ (2 : ℝ) ^ KB r := pow_le_pow_right₀ (by norm_num) (exponent_B1_B2_gaps hr).1
  have h8pos : (0 : ℝ) < 8 * (N : ℝ) * p3 * p3 := by positivity
  calc ((Finset.univ.filter fun ι : Fin N → Fin m => EventB1 ι).card : ℝ) / ((m : ℝ) ^ N)
      ≤ 8 * (N : ℝ) * p3 * p3 * ∑ j ∈ Finset.range H, (2 : ℝ) ^ j * (1 - p2) ^ (2 ^ j - 2) := hB1_sum
    _ < 8 * (N : ℝ) * p3 * p3 * (5 * (2 : ℝ) ^ R) := mul_lt_mul_of_pos_left hsum_split h8pos
    _ ≤ ((2 : ℝ) ^ (2 ^ (r - 2) + 2))⁻¹ := hfinal

/-- **Lemma 6 (Part 2):** For every `r ≥ 8`, `Pr[B₂] < 2^(-(2^(r - 2) + 2))`. -/
lemma lemma6_prob_B2 {r : ℕ} (hr : 8 ≤ r) :
    ((Finset.univ.filter fun ι : Fin (2 ^ treeHeight r) → Fin (fanIn r) => EventB2 ι).card : ℝ) /
      ((fanIn r : ℝ) ^ (2 ^ treeHeight r)) <
      ((2 : ℝ) ^ (2 ^ (r - 2) + 2))⁻¹ := by
  obtain ⟨hKB256, hKm_ge, hB2_lt, hsumAB, hA1⟩ := param_basic_ineq hr
  obtain ⟨hc0, hc1, hc2, hc3⟩ := card_clauseTypeOf hr
  set H := treeHeight r
  set m := fanIn r
  set N := 2 ^ H
  have hm1 : 1 ≤ m := Nat.one_le_pow (Km r) 2 (by omega)
  have hmR : (0 : ℝ) < (m : ℝ) := by positivity
  set I1 : Finset (Fin m) := Finset.univ.filter fun i => clauseTypeOf r i = 0
  set I2 : Finset (Fin m) := Finset.univ.filter fun i => clauseTypeOf r i = 1
  set I3 : Finset (Fin m) := Finset.univ.filter fun i => clauseTypeOf r i = 2
  set p1 : ℝ := (countA r : ℝ) / (m : ℝ)
  set p2 : ℝ := (countB r : ℝ) / (m : ℝ)
  set p3 : ℝ := (1 : ℝ) / (m : ℝ)
  have h1mp1_lt : 1 - p1 ≤ 1 / 4 := by
    have h4 : 4 * (countB r + 2) ≤ m := by
      have h2r : 256 ≤ 2 ^ r := hKB256
      unfold countB m fanIn
      have hpow : 2 ^ (KB r + 3) ≤ 2 ^ Km r := Nat.pow_le_pow_right (by omega) (by
        unfold Km KB; omega)
      have h8 : 2 ^ (KB r + 3) = 8 * 2 ^ KB r := by rw [pow_add]; ring
      have hpos : 2 ≤ 2 ^ KB r := by
        calc 2 = 2 ^ 1 := by norm_num
          _ ≤ 2 ^ KB r := Nat.pow_le_pow_right (by omega) (by omega)
      omega
    have hdiff : 1 - p1 = ((countB r + 2 : ℕ) : ℝ) / (m : ℝ) := by
      simp only [p1]
      rw [one_sub_div (ne_of_gt hmR)]
      congr 1
      have hcast : (countA r : ℝ) + (countB r : ℝ) + 2 = (m : ℝ) := by exact_mod_cast hsumAB
      push_cast
      linarith
    rw [hdiff, div_le_iff₀ hmR]
    have h4R : (4 : ℝ) * ((countB r + 2 : ℕ) : ℝ) ≤ (m : ℝ) := by exact_mod_cast h4
    linarith
  have h1mp1_nn : 0 ≤ 1 - p1 := by
    have hle : countA r ≤ m := by omega
    have : p1 ≤ 1 := by simp only [p1]; rw [div_le_one hmR]; exact_mod_cast hle
    linarith
  -- Bound a single directed pair `(cA, cB)` of disjoint blocks of size `s`:
  -- `{1 ∈ M(cA) ∧ 2 ∈ M(cB) ∧ 0 ∉ M(cB)}` has prob ≤ `s^2 * p2 * p3 * (1 - p1)^(s - 1)`
  have hdir_bound : ∀ (cA cB : Finset (Fin N)) (s : ℕ) (hdisj : Disjoint cA cB)
      (hcA : cA.card = s) (hcB : cB.card = s),
      ((Finset.univ.filter fun ι : Fin N → Fin m =>
        (1 : Fin 4) ∈ cA.image (fun pos => clauseTypeOf r (ι pos)) ∧
        (2 : Fin 4) ∈ cB.image (fun pos => clauseTypeOf r (ι pos)) ∧
        (0 : Fin 4) ∉ cB.image (fun pos => clauseTypeOf r (ι pos))).card : ℝ) / ((m : ℝ) ^ N) ≤
      (s : ℝ) ^ 2 * p2 * p3 * (1 - p1) ^ (s - 1) := by
    intro cA cB s hdisj hcA hcB
    have hcover :
        (Finset.univ.filter fun ι : Fin N → Fin m =>
          (1 : Fin 4) ∈ cA.image (fun pos => clauseTypeOf r (ι pos)) ∧
          (2 : Fin 4) ∈ cB.image (fun pos => clauseTypeOf r (ι pos)) ∧
          (0 : Fin 4) ∉ cB.image (fun pos => clauseTypeOf r (ι pos))) ⊆
        (cA ×ˢ cB).biUnion (fun uv =>
          Finset.univ.filter fun ι : Fin N → Fin m =>
            ∀ pos ∈ ({uv.1, uv.2} ∪ (cB.erase uv.2) : Finset (Fin N)),
              ι pos ∈ (if pos = uv.1 then I2 else if pos = uv.2 then I3 else Finset.univ \ I1)) := by
      intro ι hι
      rcases (Finset.mem_filter.mp hι).2 with ⟨h1, h2, hn0⟩
      rcases Finset.mem_image.mp h1 with ⟨u, huA, hu1⟩
      rcases Finset.mem_image.mp h2 with ⟨v, hvB, hv2⟩
      have huv : u ≠ v := fun h => Finset.disjoint_left.mp hdisj huA (h ▸ hvB)
      refine Finset.mem_biUnion.mpr ⟨(u, v), Finset.mem_product.mpr ⟨huA, hvB⟩,
        Finset.mem_filter.mpr ⟨Finset.mem_univ _, fun pos hpos => ?_⟩⟩
      by_cases hp1 : pos = u
      · subst hp1; simp [I2, hu1]
      · by_cases hp2 : pos = v
        · subst hp2; simp [hp1, I3, hv2]
        · simp only [hp1, hp2, ↓reduceIte, Finset.mem_sdiff, Finset.mem_univ, true_and, I1,
            Finset.mem_filter]
          simp only [Finset.mem_union, Finset.mem_insert, Finset.mem_singleton, Finset.mem_erase,
            hp1, hp2, false_or] at hpos
          intro h0
          exact hn0 (Finset.mem_image.mpr ⟨pos, hpos.2, h0⟩)
    have hpair_eq : ∀ uv ∈ cA ×ˢ cB,
        ((Finset.univ.filter fun ι : Fin N → Fin m =>
            ∀ pos ∈ ({uv.1, uv.2} ∪ (cB.erase uv.2) : Finset (Fin N)),
              ι pos ∈ (if pos = uv.1 then I2 else if pos = uv.2 then I3 else Finset.univ \ I1)).card : ℝ) /
          ((m : ℝ) ^ N) = p2 * p3 * (1 - p1) ^ (s - 1) := by
      intro ⟨u, v⟩ huv
      rcases Finset.mem_product.mp huv with ⟨huA, hvB⟩
      have huv_ne : u ≠ v := fun h => Finset.disjoint_left.mp hdisj huA (h ▸ hvB)
      rw [card_filter_pi_eq hm1]
      have hdisj_u : Disjoint ({u, v} : Finset (Fin N)) (cB.erase v) := by
        rw [Finset.disjoint_left]
        intro x hx1 hx2
        simp only [Finset.mem_insert, Finset.mem_singleton] at hx1
        simp only [Finset.mem_erase] at hx2
        rcases hx1 with rfl | rfl
        · exact Finset.disjoint_left.mp hdisj huA hx2.2
        · exact hx2.1 rfl
      rw [Finset.prod_union hdisj_u, Finset.prod_pair huv_ne]
      simp only [↓reduceIte, huv_ne.symm]
      have hI2 : (I2.card : ℝ) / (m : ℝ) = p2 := by simp [I2, hc1, p2]
      have hI3 : (I3.card : ℝ) / (m : ℝ) = p3 := by simp [I3, hc2, p3]
      have hrest : ∀ pos ∈ cB.erase v,
          (((if pos = u then I2 else if pos = v then I3 else Finset.univ \ I1).card : ℝ) / (m : ℝ)) =
          1 - p1 := by
        intro pos hpos
        have hpv : pos ≠ v := (Finset.mem_erase.mp hpos).1
        have hpu : pos ≠ u := fun h => Finset.disjoint_left.mp hdisj (h ▸ huA) (Finset.mem_erase.mp hpos).2
        simp only [hpu, hpv, ↓reduceIte]
        rw [Finset.card_sdiff, Finset.inter_eq_left.mpr (Finset.subset_univ I1),
          Finset.card_univ, Fintype.card_fin]
        have hI1 : I1.card = countA r := hc0
        rw [hI1, Nat.cast_sub (by omega : countA r ≤ m), sub_div, div_self (ne_of_gt hmR)]
      rw [Finset.prod_congr rfl hrest, Finset.prod_const, Finset.card_erase_of_mem hvB, hcB, hI2, hI3]
    have hunion :
        ((Finset.univ.filter fun ι : Fin N → Fin m =>
          (1 : Fin 4) ∈ cA.image (fun pos => clauseTypeOf r (ι pos)) ∧
          (2 : Fin 4) ∈ cB.image (fun pos => clauseTypeOf r (ι pos)) ∧
          (0 : Fin 4) ∉ cB.image (fun pos => clauseTypeOf r (ι pos))).card : ℝ) / ((m : ℝ) ^ N) ≤
        ∑ uv ∈ cA ×ˢ cB,
          ((Finset.univ.filter fun ι : Fin N → Fin m =>
            ∀ pos ∈ ({uv.1, uv.2} ∪ (cB.erase uv.2) : Finset (Fin N)),
              ι pos ∈ (if pos = uv.1 then I2 else if pos = uv.2 then I3 else Finset.univ \ I1)).card : ℝ) /
          ((m : ℝ) ^ N) := by
      rw [← Finset.sum_div]
      gcongr
      exact_mod_cast le_trans (Finset.card_le_card hcover) Finset.card_biUnion_le
    calc _ ≤ _ := hunion
      _ = ∑ _uv ∈ cA ×ˢ cB, (p2 * p3 * (1 - p1) ^ (s - 1)) := Finset.sum_congr rfl hpair_eq
      _ = ((cA ×ˢ cB).card : ℝ) * (p2 * p3 * (1 - p1) ^ (s - 1)) := by
          rw [Finset.sum_const, nsmul_eq_mul]
      _ = (s : ℝ) ^ 2 * p2 * p3 * (1 - p1) ^ (s - 1) := by
          rw [Finset.card_product, hcA, hcB]; push_cast; ring
  -- Bound each node `(j, idx)` by `2 * (2^j)^2 * p2 * p3 * (1 - p1)^(2^j - 1)`
  have hB2_node : ∀ (j : Fin H) (idx : Fin (2 ^ (H - (j.val + 1)))),
      ((Finset.univ.filter fun ι : Fin N → Fin m =>
        ((1 : Fin 4) ∈ nodeTypes ι j.val (2 * idx.val) ∧
         (2 : Fin 4) ∈ nodeTypes ι j.val (2 * idx.val + 1) ∧
         (0 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val + 1)) ∨
        ((1 : Fin 4) ∈ nodeTypes ι j.val (2 * idx.val + 1) ∧
         (2 : Fin 4) ∈ nodeTypes ι j.val (2 * idx.val) ∧
         (0 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val))).card : ℝ) / ((m : ℝ) ^ N) ≤
      2 * ((2 ^ j.val : ℕ) : ℝ) ^ 2 * p2 * p3 * (1 - p1) ^ (2 ^ j.val - 1) := by
    intro j idx
    let idxL : Fin (2 ^ (H - j.val)) := ⟨2 * idx.val, by
      have : 2 ^ (H - j.val) = 2 * 2 ^ (H - (j.val + 1)) := by
        rw [show H - j.val = (H - (j.val + 1)) + 1 by omega, pow_succ, mul_comm]
      have := idx.isLt; omega⟩
    let idxR : Fin (2 ^ (H - j.val)) := ⟨2 * idx.val + 1, by
      have : 2 ^ (H - j.val) = 2 * 2 ^ (H - (j.val + 1)) := by
        rw [show H - j.val = (H - (j.val + 1)) + 1 by omega, pow_succ, mul_comm]
      have := idx.isLt; omega⟩
    have hcL := card_blockSet H j.val (by omega) idxL
    have hcR := card_blockSet H j.val (by omega) idxR
    have hdisj := disjoint_blockSet_children H j.val idx.val
    have hb1 := hdir_bound _ _ (2 ^ j.val) hdisj hcL hcR
    have hb2 := hdir_bound _ _ (2 ^ j.val) hdisj.symm hcR hcL
    set S1 := Finset.univ.filter fun ι : Fin N → Fin m =>
      (1 : Fin 4) ∈ (blockSet H j.val (2 * idx.val)).image (fun pos => clauseTypeOf r (ι pos)) ∧
      (2 : Fin 4) ∈ (blockSet H j.val (2 * idx.val + 1)).image (fun pos => clauseTypeOf r (ι pos)) ∧
      (0 : Fin 4) ∉ (blockSet H j.val (2 * idx.val + 1)).image (fun pos => clauseTypeOf r (ι pos))
    set S2 := Finset.univ.filter fun ι : Fin N → Fin m =>
      (1 : Fin 4) ∈ (blockSet H j.val (2 * idx.val + 1)).image (fun pos => clauseTypeOf r (ι pos)) ∧
      (2 : Fin 4) ∈ (blockSet H j.val (2 * idx.val)).image (fun pos => clauseTypeOf r (ι pos)) ∧
      (0 : Fin 4) ∉ (blockSet H j.val (2 * idx.val)).image (fun pos => clauseTypeOf r (ι pos))
    have hcov : (Finset.univ.filter fun ι : Fin N → Fin m =>
        ((1 : Fin 4) ∈ nodeTypes ι j.val (2 * idx.val) ∧
         (2 : Fin 4) ∈ nodeTypes ι j.val (2 * idx.val + 1) ∧
         (0 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val + 1)) ∨
        ((1 : Fin 4) ∈ nodeTypes ι j.val (2 * idx.val + 1) ∧
         (2 : Fin 4) ∈ nodeTypes ι j.val (2 * idx.val) ∧
         (0 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val))) ⊆ S1 ∪ S2 := by
      intro ι hι
      simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_union,
        S1, S2] at hι ⊢
      simp only [nodeTypes] at hι
      exact hι
    have hdiv_le : ((Finset.univ.filter fun ι : Fin N → Fin m =>
        ((1 : Fin 4) ∈ nodeTypes ι j.val (2 * idx.val) ∧
         (2 : Fin 4) ∈ nodeTypes ι j.val (2 * idx.val + 1) ∧
         (0 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val + 1)) ∨
        ((1 : Fin 4) ∈ nodeTypes ι j.val (2 * idx.val + 1) ∧
         (2 : Fin 4) ∈ nodeTypes ι j.val (2 * idx.val) ∧
         (0 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val))).card : ℝ) / ((m : ℝ) ^ N) ≤
        (S1.card : ℝ) / ((m : ℝ) ^ N) + (S2.card : ℝ) / ((m : ℝ) ^ N) := by
      rw [← add_div]
      gcongr
      exact_mod_cast le_trans (Finset.card_le_card hcov) (Finset.card_union_le S1 S2)
    calc ((Finset.univ.filter fun ι : Fin N → Fin m =>
          ((1 : Fin 4) ∈ nodeTypes ι j.val (2 * idx.val) ∧
           (2 : Fin 4) ∈ nodeTypes ι j.val (2 * idx.val + 1) ∧
           (0 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val + 1)) ∨
          ((1 : Fin 4) ∈ nodeTypes ι j.val (2 * idx.val + 1) ∧
           (2 : Fin 4) ∈ nodeTypes ι j.val (2 * idx.val) ∧
           (0 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val))).card : ℝ) / ((m : ℝ) ^ N)
        ≤ (S1.card : ℝ) / ((m : ℝ) ^ N) + (S2.card : ℝ) / ((m : ℝ) ^ N) := hdiv_le
      _ ≤ ((2 ^ j.val : ℕ) : ℝ) ^ 2 * p2 * p3 * (1 - p1) ^ (2 ^ j.val - 1) +
          ((2 ^ j.val : ℕ) : ℝ) ^ 2 * p2 * p3 * (1 - p1) ^ (2 ^ j.val - 1) := add_le_add hb1 hb2
      _ = 2 * ((2 ^ j.val : ℕ) : ℝ) ^ 2 * p2 * p3 * (1 - p1) ^ (2 ^ j.val - 1) := by ring
  -- Sum over all `j : Fin H` and `idx : Fin (2^(H - (j + 1)))`
  have hB2_sum :
      ((Finset.univ.filter fun ι : Fin N → Fin m => EventB2 ι).card : ℝ) / ((m : ℝ) ^ N) ≤
      (N : ℝ) * p2 * p3 * ∑ j ∈ Finset.range H, (2 : ℝ) ^ j * (1 - p1) ^ (2 ^ j - 1) := by
    have hcov : (Finset.univ.filter fun ι : Fin N → Fin m => EventB2 ι) ⊆
        Finset.univ.biUnion (fun j : Fin H =>
          Finset.univ.biUnion (fun idx : Fin (2 ^ (H - (j.val + 1))) =>
            Finset.univ.filter fun ι : Fin N → Fin m =>
              ((1 : Fin 4) ∈ nodeTypes ι j.val (2 * idx.val) ∧
               (2 : Fin 4) ∈ nodeTypes ι j.val (2 * idx.val + 1) ∧
               (0 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val + 1)) ∨
              ((1 : Fin 4) ∈ nodeTypes ι j.val (2 * idx.val + 1) ∧
               (2 : Fin 4) ∈ nodeTypes ι j.val (2 * idx.val) ∧
               (0 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val)))) := by
      intro ι hι
      rcases (Finset.mem_filter.mp hι).2 with ⟨j, idx, h⟩
      exact Finset.mem_biUnion.mpr ⟨j, Finset.mem_univ _,
        Finset.mem_biUnion.mpr ⟨idx, Finset.mem_univ _, Finset.mem_filter.mpr ⟨Finset.mem_univ _, h⟩⟩⟩
    have hcard_le : ((Finset.univ.filter fun ι : Fin N → Fin m => EventB2 ι).card : ℝ) ≤
        ∑ j : Fin H, ∑ idx : Fin (2 ^ (H - (j.val + 1))),
          ((Finset.univ.filter fun ι : Fin N → Fin m =>
            ((1 : Fin 4) ∈ nodeTypes ι j.val (2 * idx.val) ∧
             (2 : Fin 4) ∈ nodeTypes ι j.val (2 * idx.val + 1) ∧
             (0 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val + 1)) ∨
            ((1 : Fin 4) ∈ nodeTypes ι j.val (2 * idx.val + 1) ∧
             (2 : Fin 4) ∈ nodeTypes ι j.val (2 * idx.val) ∧
             (0 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val))).card : ℝ) := by
      have h1 := le_trans (Finset.card_le_card hcov) Finset.card_biUnion_le
      have h2 : ∑ j : Fin H, (Finset.univ.biUnion fun idx : Fin (2 ^ (H - (j.val + 1))) =>
            Finset.univ.filter fun ι : Fin N → Fin m =>
              ((1 : Fin 4) ∈ nodeTypes ι j.val (2 * idx.val) ∧
               (2 : Fin 4) ∈ nodeTypes ι j.val (2 * idx.val + 1) ∧
               (0 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val + 1)) ∨
              ((1 : Fin 4) ∈ nodeTypes ι j.val (2 * idx.val + 1) ∧
               (2 : Fin 4) ∈ nodeTypes ι j.val (2 * idx.val) ∧
               (0 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val))).card ≤
          ∑ j : Fin H, ∑ idx : Fin (2 ^ (H - (j.val + 1))),
            (Finset.univ.filter fun ι : Fin N → Fin m =>
              ((1 : Fin 4) ∈ nodeTypes ι j.val (2 * idx.val) ∧
               (2 : Fin 4) ∈ nodeTypes ι j.val (2 * idx.val + 1) ∧
               (0 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val + 1)) ∨
              ((1 : Fin 4) ∈ nodeTypes ι j.val (2 * idx.val + 1) ∧
               (2 : Fin 4) ∈ nodeTypes ι j.val (2 * idx.val) ∧
               (0 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val))).card :=
        Finset.sum_le_sum fun j _ => Finset.card_biUnion_le
      exact_mod_cast le_trans h1 h2
    calc ((Finset.univ.filter fun ι : Fin N → Fin m => EventB2 ι).card : ℝ) / ((m : ℝ) ^ N)
        ≤ (∑ j : Fin H, ∑ idx : Fin (2 ^ (H - (j.val + 1))),
            ((Finset.univ.filter fun ι : Fin N → Fin m =>
              ((1 : Fin 4) ∈ nodeTypes ι j.val (2 * idx.val) ∧
               (2 : Fin 4) ∈ nodeTypes ι j.val (2 * idx.val + 1) ∧
               (0 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val + 1)) ∨
              ((1 : Fin 4) ∈ nodeTypes ι j.val (2 * idx.val + 1) ∧
               (2 : Fin 4) ∈ nodeTypes ι j.val (2 * idx.val) ∧
               (0 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val))).card : ℝ)) / ((m : ℝ) ^ N) := by
            gcongr
      _ = ∑ j : Fin H, ∑ idx : Fin (2 ^ (H - (j.val + 1))),
            ((Finset.univ.filter fun ι : Fin N → Fin m =>
              ((1 : Fin 4) ∈ nodeTypes ι j.val (2 * idx.val) ∧
               (2 : Fin 4) ∈ nodeTypes ι j.val (2 * idx.val + 1) ∧
               (0 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val + 1)) ∨
              ((1 : Fin 4) ∈ nodeTypes ι j.val (2 * idx.val + 1) ∧
               (2 : Fin 4) ∈ nodeTypes ι j.val (2 * idx.val) ∧
               (0 : Fin 4) ∉ nodeTypes ι j.val (2 * idx.val))).card : ℝ) / ((m : ℝ) ^ N) := by
            rw [Finset.sum_div]; refine Finset.sum_congr rfl fun j _ => Finset.sum_div _ _ _
      _ ≤ ∑ j : Fin H, ∑ _idx : Fin (2 ^ (H - (j.val + 1))),
            (2 * ((2 ^ j.val : ℕ) : ℝ) ^ 2 * p2 * p3 * (1 - p1) ^ (2 ^ j.val - 1)) :=
            Finset.sum_le_sum fun j _ => Finset.sum_le_sum fun idx _ => hB2_node j idx
      _ = ∑ j : Fin H, ((N : ℝ) * p2 * p3 * ((2 : ℝ) ^ j.val * (1 - p1) ^ (2 ^ j.val - 1))) := by
            refine Finset.sum_congr rfl fun j _ => ?_
            rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
            have hpowN : (2 : ℝ) ^ (H - (j.val + 1)) * 2 * (2 : ℝ) ^ j.val = (N : ℝ) := by
              have hexp : H - (j.val + 1) + 1 + j.val = H := by omega
              calc (2 : ℝ) ^ (H - (j.val + 1)) * 2 * (2 : ℝ) ^ j.val
                  = (2 : ℝ) ^ (H - (j.val + 1) + 1 + j.val) := by rw [pow_add, pow_succ]
                _ = (2 : ℝ) ^ H := by rw [hexp]
                _ = (N : ℝ) := by simp [N]
            push_cast
            calc (2 : ℝ) ^ (H - (j.val + 1)) *
                  (2 * ((2 : ℝ) ^ j.val) ^ 2 * p2 * p3 * (1 - p1) ^ (2 ^ j.val - 1))
                = ((2 : ℝ) ^ (H - (j.val + 1)) * 2 * (2 : ℝ) ^ j.val) * p2 * p3 *
                    ((2 : ℝ) ^ j.val * (1 - p1) ^ (2 ^ j.val - 1)) := by ring
              _ = (N : ℝ) * p2 * p3 * ((2 : ℝ) ^ j.val * (1 - p1) ^ (2 ^ j.val - 1)) := by
                  rw [hpowN]
      _ = (N : ℝ) * p2 * p3 * ∑ j ∈ Finset.range H, (2 : ℝ) ^ j * (1 - p1) ^ (2 ^ j - 1) := by
            rw [← Finset.mul_sum,
              Fin.sum_univ_eq_sum_range (fun j => (2 : ℝ) ^ j * (1 - p1) ^ (2 ^ j - 1)) H]
  have hser_lt : ∑ j ∈ Finset.range H, (2 : ℝ) ^ j * (1 - p1) ^ (2 ^ j - 1) < 2 := by
    calc ∑ j ∈ Finset.range H, (2 : ℝ) ^ j * (1 - p1) ^ (2 ^ j - 1)
        ≤ ∑ j ∈ Finset.range H, (2 : ℝ) ^ j * (1 / 4 : ℝ) ^ (2 ^ j - 1) :=
          Finset.sum_le_sum fun j _ => by gcongr
      _ < 2 := sum_B2_series_lt_two H
  have hNp_pos : (0 : ℝ) < (N : ℝ) * p2 * p3 := by
    have hBpos : (0 : ℝ) < (countB r : ℝ) := by unfold countB; positivity
    positivity
  have hfinal : (N : ℝ) * p2 * p3 * 2 ≤ ((2 : ℝ) ^ (2 ^ (r - 2) + 2))⁻¹ := by
    have hN_eq : (N : ℝ) = (paramT r : ℝ) * (m : ℝ) := by
      have := (counterexampleG_clog_and_paramT hr).2.2
      exact_mod_cast this.symm
    have hsimp : (N : ℝ) * p2 * p3 * 2 = 2 * (paramT r : ℝ) * (countB r : ℝ) / (m : ℝ) := by
      rw [hN_eq]
      simp only [p2, p3]
      field_simp
    rw [hsimp]
    have hnum : 2 * (paramT r : ℝ) * (countB r : ℝ) = (2 : ℝ) ^ (r + 8 + KB r) := by
      unfold paramT countB
      push_cast
      conv_rhs => rw [show r + 8 + KB r = 1 + (r + 7) + KB r by omega, pow_add, pow_add, pow_one]
    have hden : (m : ℝ) = (2 : ℝ) ^ Km r := by unfold m fanIn; push_cast; rfl
    rw [hnum, hden, inv_eq_one_div, div_le_div_iff₀ (by positivity) (by positivity), one_mul,
      ← pow_add]
    have hexp : r + 8 + KB r + (2 ^ (r - 2) + 2) ≤ Km r := by
      have hgap := (exponent_B1_B2_gaps hr).2
      unfold Km KB at *
      omega
    exact pow_le_pow_right₀ (by norm_num) hexp
  calc ((Finset.univ.filter fun ι : Fin N → Fin m => EventB2 ι).card : ℝ) / ((m : ℝ) ^ N)
      ≤ (N : ℝ) * p2 * p3 * ∑ j ∈ Finset.range H, (2 : ℝ) ^ j * (1 - p1) ^ (2 ^ j - 1) := hB2_sum
    _ < (N : ℝ) * p2 * p3 * 2 := mul_lt_mul_of_pos_left hser_lt hNp_pos
    _ ≤ ((2 : ℝ) ^ (2 ^ (r - 2) + 2))⁻¹ := hfinal

/-! ### Main Theorems: Unified Family (`r ≥ 8`), Concrete Witness (`r = 32`), Remark 4(1), and Negation -/

lemma card_filter_cast_eq {N₁ N₂ m : ℕ} (hN : N₁ = N₂)
    (E : (Fin N₂ → Fin m) → Prop)
    [inst1 : DecidablePred (fun ι : Fin N₁ → Fin m => E (fun pos => ι (Fin.cast hN.symm pos)))]
    [inst2 : DecidablePred E] :
    (@Finset.filter _ _ inst1 Finset.univ).card = (@Finset.filter _ E inst2 Finset.univ).card := by
  subst hN
  exact @card_filter_eq_of_iff (Fin N₁ → Fin m) _ _ _ inst1 inst2 (fun _ => Iff.rfl)

/-- **Unified Main Refutation Theorem (All `r ≥ 8`):**
For every `r ≥ 8`, the depth-`2`, `5`-variable monotone CNF `G(r)` has `Supp(G(r)) = [5]`,
minimal parameter `t(r) = 2^5 * ⌈log₂(|G(r)| + 2)⌉ = 2^(r + 7)`, and satisfies
`Pr_{g ~ D_{t(r)}(G(r))}[g ≡ G(r) ∧ depth_{⟦·⟧}(strict(S(g))) ≤ 2] < (3 / 4) * 2^(-2^(r - 2))`. -/
theorem refutation_family {r : ℕ} (hr : 8 ≤ r) :
    (counterexampleG r).depth ≤ 2 ∧
    (counterexampleG r).supp = Finset.univ ∧
    paramT r = 2 ^ 5 * Nat.clog 2 ((counterexampleG r).leafCount + 2) ∧
    probDt (paramT r) (Nat.one_le_pow _ 2 (by omega)) (counterexampleG r)
      (fun g => FuncEquiv g (counterexampleG r) ∧ bracketDepth (strictSupportTree g) ≤ 2) <
      (3 / 4 : ℝ) * (2 : ℝ) ^ (-(2 ^ (r - 2) : ℝ)) := by
  have ht : 1 ≤ paramT r := Nat.one_le_pow _ 2 (by omega)
  have hclog := counterexampleG_clog_and_paramT hr
  have hN : paramT r * fanIn r = 2 ^ treeHeight r := hclog.2.2
  refine ⟨counterexampleG_depth hr, counterexampleG_supp hr, hclog.2.1, ?_⟩
  rw [rpow_neg_two_pow_eq_inv]
  -- Containment: `{g ≡ G ∧ depth ≤ 2} ⊆ (¬ E_equiv) ∪ B₁ ∪ B₂`
  let B1_on : SampleSpace (paramT r) (counterexampleG r) → Prop :=
    fun ω => EventB1 (fun pos => ω.2 (Fin.cast hN.symm pos))
  let B2_on : SampleSpace (paramT r) (counterexampleG r) → Prop :=
    fun ω => EventB2 (fun pos => ω.2 (Fin.cast hN.symm pos))
  have hunion :
      probDt (paramT r) ht (counterexampleG r)
        (fun g => FuncEquiv g (counterexampleG r) ∧ bracketDepth (strictSupportTree g) ≤ 2) ≤
      ((Finset.univ.filter fun ω : SampleSpace (paramT r) (counterexampleG r) => ¬ Eequiv ω).card : ℝ) /
        (Fintype.card (SampleSpace (paramT r) (counterexampleG r)) : ℝ) +
      ((Finset.univ.filter fun ω : SampleSpace (paramT r) (counterexampleG r) => B1_on ω).card : ℝ) /
        (Fintype.card (SampleSpace (paramT r) (counterexampleG r)) : ℝ) +
      ((Finset.univ.filter fun ω : SampleSpace (paramT r) (counterexampleG r) => B2_on ω).card : ℝ) /
        (Fintype.card (SampleSpace (paramT r) (counterexampleG r)) : ℝ) := by
    unfold probDt
    rw [← add_div, ← add_div]
    gcongr
    rw [← Nat.cast_add, ← Nat.cast_add, Nat.cast_le]
    refine le_trans (Finset.card_le_card ?_)
      (le_trans (Finset.card_union_le _ _) (Nat.add_le_add_right (Finset.card_union_le _ _) _))
    intro ω hω
    rcases mem_filter_univ_iff.mp hω with ⟨hgequiv, hdepth⟩
    simp only [Finset.mem_union, Finset.mem_filter, Finset.mem_univ, true_and]
    by_contra hnone
    push Not at hnone
    rcases hnone with ⟨⟨hEq, hnotB1⟩, hnotB2⟩
    have hshape := lemma4_forced_shape hr ω hEq hN hnotB1 hnotB2 hgequiv
    have hge3 := lemma5_bracketDepth_ge_three hshape
    omega
  -- Convert `B1_on` and `B2_on` to `Fin (2^H) → Fin m` via `probDt_of_index_event` + `Fin.cast`
  have hcast_prob : ∀ (E : (Fin (2 ^ treeHeight r) → Fin (fanIn r)) → Prop)
      [inst1 : DecidablePred (fun ω : SampleSpace (paramT r) (counterexampleG r) =>
          E (fun pos => ω.2 (Fin.cast hN.symm pos)))]
      [inst2 : DecidablePred E],
      ((@Finset.filter _ _ inst1 Finset.univ).card : ℝ) /
        (Fintype.card (SampleSpace (paramT r) (counterexampleG r)) : ℝ) =
      ((@Finset.filter _ _ inst2 Finset.univ).card : ℝ) /
        ((fanIn r : ℝ) ^ (2 ^ treeHeight r)) := by
    intro E inst1 inst2
    unfold counterexampleG
    rw [@probDt_of_index_event 5 (paramT r) ht .and (fanIn r) (Nat.one_le_pow (Km r) 2 (by omega))
      (fun i => clauseFormula (clauseTypeOf r i)) (fun ι => E (fun pos => ι (Fin.cast hN.symm pos)))
      inst1 (Classical.decPred _)]
    have hcard_num := @card_filter_cast_eq (paramT r * fanIn r) (2 ^ treeHeight r) (fanIn r)
      hN E (Classical.decPred _) inst2
    rw [hcard_num, hN]
  have hE_lt := lemma2_prob_not_Eequiv hr
  have hB1_lt : ((Finset.univ.filter fun ω : SampleSpace (paramT r) (counterexampleG r) =>
        B1_on ω).card : ℝ) / (Fintype.card (SampleSpace (paramT r) (counterexampleG r)) : ℝ) <
      ((2 : ℝ) ^ (2 ^ (r - 2) + 2))⁻¹ := by
    rw [hcast_prob EventB1]
    exact lemma6_prob_B1 hr
  have hB2_lt : ((Finset.univ.filter fun ω : SampleSpace (paramT r) (counterexampleG r) =>
        B2_on ω).card : ℝ) / (Fintype.card (SampleSpace (paramT r) (counterexampleG r)) : ℝ) <
      ((2 : ℝ) ^ (2 ^ (r - 2) + 2))⁻¹ := by
    rw [hcast_prob EventB2]
    exact lemma6_prob_B2 hr
  have h34 : ((2 : ℝ) ^ (2 ^ (r - 2) + 2))⁻¹ + ((2 : ℝ) ^ (2 ^ (r - 2) + 2))⁻¹ +
      ((2 : ℝ) ^ (2 ^ (r - 2) + 2))⁻¹ = (3 / 4 : ℝ) * ((2 : ℝ) ^ (2 ^ (r - 2)))⁻¹ := by
    rw [pow_add, mul_inv]
    norm_num
    ring
  calc probDt (paramT r) ht (counterexampleG r)
        (fun g => FuncEquiv g (counterexampleG r) ∧ bracketDepth (strictSupportTree g) ≤ 2)
      ≤ ((Finset.univ.filter fun ω : SampleSpace (paramT r) (counterexampleG r) => ¬ Eequiv ω).card : ℝ) /
          (Fintype.card (SampleSpace (paramT r) (counterexampleG r)) : ℝ) +
        ((Finset.univ.filter fun ω : SampleSpace (paramT r) (counterexampleG r) => B1_on ω).card : ℝ) /
          (Fintype.card (SampleSpace (paramT r) (counterexampleG r)) : ℝ) +
        ((Finset.univ.filter fun ω : SampleSpace (paramT r) (counterexampleG r) => B2_on ω).card : ℝ) /
          (Fintype.card (SampleSpace (paramT r) (counterexampleG r)) : ℝ) := hunion
    _ < ((2 : ℝ) ^ (2 ^ (r - 2) + 2))⁻¹ + ((2 : ℝ) ^ (2 ^ (r - 2) + 2))⁻¹ +
          ((2 : ℝ) ^ (2 ^ (r - 2) + 2))⁻¹ := add_lt_add (add_lt_add hE_lt hB1_lt) hB2_lt
    _ = (3 / 4 : ℝ) * ((2 : ℝ) ^ (2 ^ (r - 2)))⁻¹ := h34

/-- **Primary Concrete Counterexample (`k = 5, d = 2, r = 32`):**
`K_B = 2^32`, `K_m = 2^34 - 2`, `t = 2^39 = 2^5 * ⌈log₂(|G| + 2)⌉`, and
`Pr[g ≡ G ∧ depth_{⟦·⟧}(strict(S(g))) ≤ 2] < (3 / 4) * 2^(-2^30) < 2^(-2^(3 * 2 * 5))`. -/
theorem concrete_refutation_r32 :
    (counterexampleG 32).depth ≤ 2 ∧
    (counterexampleG 32).supp = Finset.univ ∧
    KB 32 = 2 ^ 32 ∧
    Km 32 = 2 ^ 34 - 2 ∧
    paramT 32 = 2 ^ 39 ∧
    paramT 32 = 2 ^ 5 * Nat.clog 2 ((counterexampleG 32).leafCount + 2) ∧
    probDt (paramT 32) (Nat.one_le_pow _ 2 (by omega)) (counterexampleG 32)
      (fun g => FuncEquiv g (counterexampleG 32) ∧ bracketDepth (strictSupportTree g) ≤ 2) <
      (3 / 4 : ℝ) * (2 : ℝ) ^ (-(2 ^ (3 * 2 * 5) : ℝ)) ∧
    probDt (paramT 32) (Nat.one_le_pow _ 2 (by omega)) (counterexampleG 32)
      (fun g => FuncEquiv g (counterexampleG 32) ∧ bracketDepth (strictSupportTree g) ≤ 2) <
      (2 : ℝ) ^ (-(2 ^ (3 * 2 * 5) : ℝ)) := by
  have ⟨hdep, hsupp, hteq, hprob⟩ := refutation_family (r := 32) (by omega)
  have hKm32 : Km 32 = 2 ^ 34 - 2 := by
    unfold Km
    rw [show (4 : ℕ) = 2 ^ 2 by norm_num, ← pow_add]
  have h32 : (3 * 2 * 5 : ℕ) = 32 - 2 := by norm_num
  have hprob' : probDt (paramT 32) (Nat.one_le_pow _ 2 (by omega)) (counterexampleG 32)
      (fun g => FuncEquiv g (counterexampleG 32) ∧ bracketDepth (strictSupportTree g) ≤ 2) <
      (3 / 4 : ℝ) * (2 : ℝ) ^ (-(2 ^ (3 * 2 * 5) : ℝ)) := by
    rwa [h32]
  have hlt1 : (3 / 4 : ℝ) * (2 : ℝ) ^ (-(2 ^ (3 * 2 * 5) : ℝ)) <
      (2 : ℝ) ^ (-(2 ^ (3 * 2 * 5) : ℝ)) := by
    have hpos : (0 : ℝ) < (2 : ℝ) ^ (-(2 ^ (3 * 2 * 5) : ℝ)) :=
      Real.rpow_pos_of_pos (by norm_num) _
    calc (3 / 4 : ℝ) * (2 : ℝ) ^ (-(2 ^ (3 * 2 * 5) : ℝ))
        < 1 * (2 : ℝ) ^ (-(2 ^ (3 * 2 * 5) : ℝ)) :=
          mul_lt_mul_of_pos_right (by norm_num) hpos
      _ = (2 : ℝ) ^ (-(2 ^ (3 * 2 * 5) : ℝ)) := one_mul _
  exact ⟨hdep, hsupp, rfl, hKm32, rfl, hteq, hprob', lt_trans hprob' hlt1⟩

/-- **Remark 4(1) (No Size-Independent Positive Lower Bound at `(k, d) = (5, 2)`):**
For every `ε > 0`, there exists a depth-`2`, `5`-variable monotone `AC⁰` formula `G` with
`Supp(G) = [5]` and minimal `t = 2^5 * ⌈log₂(|G| + 2)⌉` such that
`Pr[g ≡ G ∧ depth_{⟦·⟧}(strict(S(g))) ≤ 2] < ε`. -/
theorem remark4_arbitrary_small_prob {ε : ℝ} (hε : 0 < ε) :
    ∃ (G : AC0Formula 5) (t : ℕ) (ht : 1 ≤ t),
      G.depth ≤ 2 ∧
      G.supp = Finset.univ ∧
      t = 2 ^ 5 * Nat.clog 2 (G.leafCount + 2) ∧
      probDt t ht G (fun g => FuncEquiv g G ∧ bracketDepth (strictSupportTree g) ≤ 2) < ε := by
  obtain ⟨N, hN⟩ := exists_nat_gt (1 / ε)
  set r := max 8 (N + 2)
  have hr : 8 ≤ r := le_max_left 8 (N + 2)
  have ⟨hdep, hsupp, hteq, hprob⟩ := refutation_family hr
  rw [rpow_neg_two_pow_eq_inv] at hprob
  refine ⟨counterexampleG r, paramT r, Nat.one_le_pow _ 2 (by omega), hdep, hsupp, hteq, ?_⟩
  have hNle : N ≤ 2 ^ (2 ^ (r - 2)) := by
    have h1 : N ≤ r - 2 := by omega
    have h2 : r - 2 ≤ 2 ^ (r - 2) := (Nat.lt_pow_self (by omega : 1 < 2)).le
    have h3 : 2 ^ (r - 2) ≤ 2 ^ (2 ^ (r - 2)) := (Nat.lt_pow_self (by omega : 1 < 2)).le
    omega
  have hgt : 1 / ε < (2 : ℝ) ^ (2 ^ (r - 2)) := by
    have hleR : (N : ℝ) ≤ (2 : ℝ) ^ (2 ^ (r - 2)) := by exact_mod_cast hNle
    linarith
  have hinv_lt : ((2 : ℝ) ^ (2 ^ (r - 2)))⁻¹ < ε := by
    have hpos : (0 : ℝ) < (2 : ℝ) ^ (2 ^ (r - 2)) := by positivity
    rw [inv_lt_iff_one_lt_mul₀ hpos]
    have := (div_lt_iff₀ hε).mp hgt
    linarith
  have hpos : (0 : ℝ) < ((2 : ℝ) ^ (2 ^ (r - 2)))⁻¹ := by positivity
  linarith

/-- **Exact Negation of `ConjectureStatement` (`communication-krw-strict-support-tree-r1`):**
Disproves the conjecture verbatim at `(k, d) = (5, 2)` via `concrete_refutation_r32`. -/
theorem not_conjecture_communication_krw_strict_support_tree_r1 : ¬ ConjectureStatement := by
  intro hconj
  have ⟨hdep, hsupp, _, _, _, hteq, _, hprob⟩ := concrete_refutation_r32
  have ht : 1 ≤ paramT 32 := Nat.one_le_pow _ 2 (by omega)
  obtain ⟨Tstar, _, _, hTdep, hTprob⟩ :=
    hconj 5 2 (by omega) (by omega) (counterexampleG 32) hdep hsupp (paramT 32) ht hteq.ge
  have hle : probDt (paramT 32) ht (counterexampleG 32)
      (fun g => FuncEquiv g (counterexampleG 32) ∧ strictSupportTree g = Tstar) ≤
      probDt (paramT 32) ht (counterexampleG 32)
        (fun g => FuncEquiv g (counterexampleG 32) ∧ bracketDepth (strictSupportTree g) ≤ 2) := by
    apply probDt_mono
    rintro g ⟨heq, rfl⟩
    exact ⟨heq, hTdep⟩
  linarith

end CommunicationKrwStrictSupportTreeR1
