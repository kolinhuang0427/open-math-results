import Mathlib.Data.List.Nodup
import Mathlib.Tactic

/-!
# One Left-Linear Semi-Unification (`1LLSU`, `GHR95 B.3.2`) Is `P`-Hard via Logspace Reduction

Formalization of `targets/ghr95-b32-1llsu/PROOF.md`, resolving `GHR95 B.3.2` (Greenlaw–Hoover–
Ruzzo 1995, p. 227; Henglein 1991 conjecture) by proving a complete, strictly left-linear,
single-binary-symbol (`A = {f(2)}`, no constants, no unary symbols) linear-size many-one
reduction from topologically ordered `NAND-CVP` to `1LLSU`.

## Primary-Source Definitions & Main Theorems

1. **First-Order Terms over Single Binary Symbol `{f}` (`Term`, `Term.subst`, `Term.size`,
   `Term.vars`, `Term.IsLinear`):**
   - `size_subst_ge`: `t.size ≤ (t.subst σ).size` for every substitution `σ` and term `t`.
   - `IsSemiUnifiable M N`: `∃ σ ρ : V → Term V, (M.subst σ).subst ρ = N.subst σ`.
   - Relation `LeadsTo σ ρ s t`: `∃ k ≥ 1, (s.subst σ).substIter ρ k = t.subst σ`, satisfying
     Facts 1–4 (`leadsTo_step`, `leadsTo_trans`, `leadsTo_f_left`, `leadsTo_f_right`,
     `not_leadsTo_f_self` — the occurs-check impossibility of `f(z, w) ⇝ z`).
2. **Topologically Ordered `NAND-CVP` (`NandCircuit`, `NandCircuit.eval`, `NandCircuit.output`):**
   `m ≥ 1` Boolean inputs followed by `n - m` `NAND` gates (allowing self-fanin `j_g = k_g`).
3. **The Single-Pair Reduction (`reduceCircuit C : Term (Var m n) × Term (Var m n)`):**
   - **`reduceCircuit_leftLinear`:** `(reduceCircuit C).1.IsLinear` (every variable occurs at most
     once in `M`, proved via an exact register-ownership and disjointness invariant).
   - **`reduceCircuit_sound`:** If `IsSemiUnifiable (reduceCircuit C).1 (reduceCircuit C).2`,
     then `C.output = true`.
   - **`reduceCircuit_complete`:** If `C.output = true`, then there exist explicit finite
     substitutions `σ` (over `{f, z}` plus `w ↦ w`) and `ρ = {w ↦ z}` with
     `(M.subst σ).subst ρ = N.subst σ`.
   - **`theorem_1llsu_reduction_iff`:** Complete equivalence
     `IsSemiUnifiable (reduceCircuit C).1 (reduceCircuit C).2 ↔ C.output = true`,
     together with strict left-linearity of `M` and `O(n)` term size (`reduceCircuit_size_le`).
-/

namespace OpenMath.Ghr95B32OneLLSU

/-! ## Section 1: First-Order Terms over Single Binary Symbol `{f}` and Semi-Unification -/

/-- First-order terms over ranked alphabet `A = {f}` with `arity(f) = 2` (no constants, no unary
    symbols) and variable set `V`. -/
inductive Term (V : Type*) where
  | var : V → Term V
  | f : Term V → Term V → Term V
  deriving DecidableEq, Repr

namespace Term

/-- Homomorphic application of a substitution `σ : V → Term V`. -/
def subst {V : Type*} (σ : V → Term V) : Term V → Term V
  | var v => σ v
  | f s t => f (s.subst σ) (t.subst σ)

/-- Syntactic tree size (`≥ 1` for every term). -/
def size {V : Type*} : Term V → ℕ
  | var _ => 1
  | f s t => 1 + s.size + t.size

/-- List of variable occurrences (in left-to-right preorder). -/
def vars {V : Type*} : Term V → List V
  | var v => [v]
  | f s t => s.vars ++ t.vars

/-- Strict linearity: no variable appears more than once in `t`. -/
def IsLinear {V : Type*} (t : Term V) : Prop :=
  t.vars.Nodup

/-- Iterated application of substitution `ρ` (`k` times). -/
def substIter {V : Type*} (ρ : V → Term V) : ℕ → Term V → Term V
  | 0, t => t
  | k + 1, t => (substIter ρ k t).subst ρ

lemma size_pos {V : Type*} (t : Term V) : 1 ≤ t.size := by
  cases t <;> simp [size] <;> omega

/-- Fact 4 (helper): every substitution is non-decreasing on syntactic tree size. -/
lemma size_subst_ge {V : Type*} (σ : V → Term V) (t : Term V) :
    t.size ≤ (t.subst σ).size := by
  induction t with
  | var v => exact size_pos (σ v)
  | f s t ihs iht => simp only [size, subst]; omega

lemma size_substIter_ge {V : Type*} (ρ : V → Term V) (k : ℕ) (t : Term V) :
    t.size ≤ (t.substIter ρ k).size := by
  induction k with
  | zero => exact le_rfl
  | succ k ih => exact ih.trans (size_subst_ge ρ _)

lemma substIter_f {V : Type*} (ρ : V → Term V) (k : ℕ) (s t : Term V) :
    (Term.f s t).substIter ρ k = Term.f (s.substIter ρ k) (t.substIter ρ k) := by
  induction k with
  | zero => rfl
  | succ k ih => simp only [substIter, ih, subst]

lemma substIter_add {V : Type*} (ρ : V → Term V) (k₁ k₂ : ℕ) (t : Term V) :
    (t.substIter ρ k₁).substIter ρ k₂ = t.substIter ρ (k₁ + k₂) := by
  induction k₂ with
  | zero => rfl
  | succ k₂ ih =>
    rw [show k₁ + (k₂ + 1) = (k₁ + k₂) + 1 by omega]
    simp only [substIter, ih]

/-- If `ρ` fixes every variable occurring in `t`, then `t.subst ρ = t`. -/
lemma subst_eq_self_of_vars {V : Type*} {ρ : V → Term V} {t : Term V}
    (h : ∀ v ∈ t.vars, ρ v = Term.var v) : t.subst ρ = t := by
  induction t with
  | var v => exact h v (by simp [vars])
  | f s t ihs iht =>
    simp only [subst]
    rw [ihs (fun v hv => h v (by simp [vars, hv])), iht (fun v hv => h v (by simp [vars, hv]))]

end Term

/-- **One Semi-Unification (`1SU` / `1LLSU` when `M.IsLinear`):**
    `M` and `N` are semi-unifiable iff there exist substitutions `σ, ρ` with `ρ(σ(M)) = σ(N)`. -/
def IsSemiUnifiable {V : Type*} (M N : Term V) : Prop :=
  ∃ σ ρ : V → Term V, (M.subst σ).subst ρ = N.subst σ

/-- Reachability relation `s ⇝ t` of `PROOF.md` §1: `∃ k ≥ 1, ρ^k(σ(s)) = σ(t)`. -/
def LeadsTo {V : Type*} (σ ρ : V → Term V) (s t : Term V) : Prop :=
  ∃ k : ℕ, 1 ≤ k ∧ (s.subst σ).substIter ρ k = t.subst σ

/-- **Fact 1 (Constraint):** `ρ(σ(s)) = σ(t) → s ⇝ t`. -/
lemma leadsTo_of_eq {V : Type*} {σ ρ : V → Term V} {s t : Term V}
    (h : (s.subst σ).subst ρ = t.subst σ) : LeadsTo σ ρ s t :=
  ⟨1, le_rfl, h⟩

/-- **Fact 2 (Transitivity):** `s ⇝ m → m ⇝ t → s ⇝ t`. -/
lemma leadsTo_trans {V : Type*} {σ ρ : V → Term V} {s m t : Term V}
    (h₁ : LeadsTo σ ρ s m) (h₂ : LeadsTo σ ρ m t) : LeadsTo σ ρ s t := by
  rcases h₁ with ⟨k₁, hk₁, he₁⟩
  rcases h₂ with ⟨k₂, hk₂, he₂⟩
  refine ⟨k₁ + k₂, by omega, ?_⟩
  rw [← Term.substIter_add, he₁, he₂]

/-- **Fact 3a (Left congruence decomposition):** `f(a₁, a₂) ⇝ f(b₁, b₂) → a₁ ⇝ b₁`. -/
lemma leadsTo_f_left {V : Type*} {σ ρ : V → Term V} {a₁ a₂ b₁ b₂ : Term V}
    (h : LeadsTo σ ρ (Term.f a₁ a₂) (Term.f b₁ b₂)) : LeadsTo σ ρ a₁ b₁ := by
  rcases h with ⟨k, hk, he⟩
  simp only [Term.subst, Term.substIter_f, Term.f.injEq] at he
  exact ⟨k, hk, he.1⟩

/-- **Fact 3b (Right congruence decomposition):** `f(a₁, a₂) ⇝ f(b₁, b₂) → a₂ ⇝ b₂`. -/
lemma leadsTo_f_right {V : Type*} {σ ρ : V → Term V} {a₁ a₂ b₁ b₂ : Term V}
    (h : LeadsTo σ ρ (Term.f a₁ a₂) (Term.f b₁ b₂)) : LeadsTo σ ρ a₂ b₂ := by
  rcases h with ⟨k, hk, he⟩
  simp only [Term.subst, Term.substIter_f, Term.f.injEq] at he
  exact ⟨k, hk, he.2⟩

/-- **Fact 4 (No strict-subterm cycle / occurs check):** `f(z, w) ⇝ z` is impossible. -/
theorem not_leadsTo_f_self {V : Type*} (σ ρ : V → Term V) (z w : V) :
    ¬ LeadsTo σ ρ (Term.f (Term.var z) (Term.var w)) (Term.var z) := by
  rintro ⟨k, _, he⟩
  have hsz := congrArg Term.size he
  simp only [Term.subst, Term.substIter_f, Term.size] at hsz
  have h1 := Term.size_substIter_ge ρ k (σ z)
  have h2 := Term.size_pos ((σ w).substIter ρ k)
  omega

/-- Right-comb bundling of a nonempty list of term pairs `(M_ℓ, N_ℓ)` into a single pair `(M, N)`. -/
def rightComb {V : Type*} (fallback : Term V × Term V) : List (Term V × Term V) → Term V × Term V
  | [] => fallback
  | [p] => p
  | p :: rest =>
    let q := rightComb fallback rest
    (Term.f p.1 q.1, Term.f p.2 q.2)

lemma rightComb_subst_iff {V : Type*} (σ ρ : V → Term V) (fallback : Term V × Term V)
    (ps : List (Term V × Term V)) (hne : ps ≠ []) :
    ((rightComb fallback ps).1.subst σ).subst ρ = (rightComb fallback ps).2.subst σ ↔
    ∀ p ∈ ps, (p.1.subst σ).subst ρ = p.2.subst σ := by
  induction ps with
  | nil => exact absurd rfl hne
  | cons p rest ih =>
    cases rest with
    | nil =>
      simp [rightComb]
    | cons p₂ rest₂ =>
      simp only [rightComb, Term.subst, Term.f.injEq]
      rw [ih (List.cons_ne_nil p₂ rest₂)]
      constructor
      · rintro ⟨hp, hrest⟩ q hq
        rcases List.mem_cons.mp hq with rfl | hq'
        · exact hp
        · exact hrest q hq'
      · intro hall
        exact ⟨hall p List.mem_cons_self, fun q hq => hall q (List.mem_cons_of_mem p hq)⟩

lemma rightComb_vars {V : Type*} (fallback : Term V × Term V)
    (ps : List (Term V × Term V)) (hne : ps ≠ []) :
    (rightComb fallback ps).1.vars = ps.flatMap (fun p => p.1.vars) := by
  induction ps with
  | nil => exact absurd rfl hne
  | cons p rest ih =>
    cases rest with
    | nil => simp [rightComb]
    | cons p₂ rest₂ =>
      simp only [rightComb, Term.vars, List.flatMap_cons, ih (List.cons_ne_nil p₂ rest₂)]

lemma rightComb_size_le {V : Type*} (fallback : Term V × Term V)
    (ps : List (Term V × Term V)) (hne : ps ≠ []) :
    (rightComb fallback ps).1.size ≤ ps.length + (ps.map (fun p => p.1.size)).sum := by
  induction ps with
  | nil => exact absurd rfl hne
  | cons p rest ih =>
    cases rest with
    | nil => simp [rightComb]
    | cons p₂ rest₂ =>
      have hih := ih (List.cons_ne_nil p₂ rest₂)
      simp only [rightComb, Term.size, List.length_cons, List.map_cons, List.sum_cons] at hih ⊢
      omega

/-! ## Section 2: Topologically Ordered `NAND-CVP` and the Single-Pair Reduction -/

/-- A topologically ordered `NAND` circuit with `m ≥ 1` Boolean inputs and `n - m` `NAND` gates
    (allowing self-fanin `j_g = k_g`). -/
structure NandCircuit where
  m : ℕ
  n : ℕ
  hm : 1 ≤ m
  hmn : m ≤ n
  inVal : Fin m → Bool
  leftIn : (g : Fin (n - m)) → Fin (m + g.val)
  rightIn : (g : Fin (n - m)) → Fin (m + g.val)

namespace NandCircuit

/-- Boolean evaluation of gate `i : Fin n` by strong recursion on `i.val`. -/
def evalAt (C : NandCircuit) : (i : ℕ) → i < C.n → Bool
  | i, hi =>
    if h : i < C.m then C.inVal ⟨i, h⟩
    else
      let g : Fin (C.n - C.m) := ⟨i - C.m, by omega⟩
      let j := C.leftIn g
      let k := C.rightIn g
      !(C.evalAt j.val (by have := j.isLt; dsimp [g] at this; omega) &&
        C.evalAt k.val (by have := k.isLt; dsimp [g] at this; omega))
termination_by i => i
decreasing_by
  · have := j.isLt; dsimp [g] at this; omega
  · have := k.isLt; dsimp [g] at this; omega

/-- Circuit output value `g_{n - 1}`. -/
def output (C : NandCircuit) : Bool :=
  C.evalAt (C.n - 1) (by have := C.hm; have := C.hmn; omega)

lemma evalAt_input (C : NandCircuit) (i : Fin C.m) :
    C.evalAt i.val (lt_of_lt_of_le i.isLt C.hmn) = C.inVal i := by
  rw [evalAt]; simp only [i.isLt, ↓reduceDIte]

lemma evalAt_gate (C : NandCircuit) (g : Fin (C.n - C.m)) :
    C.evalAt (C.m + g.val) (by have := g.isLt; omega) =
      !(C.evalAt (C.leftIn g).val (by have := (C.leftIn g).isLt; have := g.isLt; omega) &&
        C.evalAt (C.rightIn g).val (by have := (C.rightIn g).isLt; have := g.isLt; omega)) := by
  rw [evalAt]; simp only [show ¬ (C.m + g.val < C.m) by omega, ↓reduceDIte]
  have hsub : (⟨C.m + g.val - C.m, by have := g.isLt; omega⟩ : Fin (C.n - C.m)) = g := by
    apply Fin.ext; dsimp; omega
  have h1 : (C.leftIn ⟨C.m + g.val - C.m, by have := g.isLt; omega⟩).val = (C.leftIn g).val := by
    rw [hsub]
  have h2 : (C.rightIn ⟨C.m + g.val - C.m, by have := g.isLt; omega⟩).val = (C.rightIn g).val := by
    rw [hsub]
  congr 1; congr 1
  · simp only [h1]
  · simp only [h2]

def finLeftIn (C : NandCircuit) (g : Fin (C.n - C.m)) : Fin C.n :=
  ⟨(C.leftIn g).val, by have := (C.leftIn g).isLt; have := g.isLt; omega⟩

def finRightIn (C : NandCircuit) (g : Fin (C.n - C.m)) : Fin C.n :=
  ⟨(C.rightIn g).val, by have := (C.rightIn g).isLt; have := g.isLt; omega⟩

end NandCircuit

/-- Wire identifiers allocated by the reduction (unique constructor per allocation site). -/
inductive Wire (m n : ℕ) where
  | inp : Fin m → Wire m n
  | fan1R : Fin (n - m) → Wire m n
  | fan1C : Fin (n - m) → Wire m n
  | fan2R : Fin (n - m) → Wire m n
  | fan2C : Fin (n - m) → Wire m n
  | gateOut : Fin (n - m) → Wire m n
  deriving DecidableEq

/-- Variables used in the `1LLSU` instance `(M, N)`. -/
inductive Var (m n : ℕ) where
  | z : Var m n
  | w : Var m n
  | pad : Fin (n - m) → Var m n
  | u : Wire m n → Var m n
  | t : Wire m n → Var m n
  | e : Wire m n → Var m n
  deriving DecidableEq

/-- Register state `reg C s : Fin C.n → Wire C.m C.n` after processing the first `s` gates
    (`0 ≤ s ≤ C.n - C.m`). -/
def regState (C : NandCircuit) : ℕ → Fin C.n → Wire C.m C.n
  | 0, i =>
    if h : i.val < C.m then Wire.inp ⟨i.val, h⟩
    else Wire.gateOut ⟨i.val - C.m, by have := i.isLt; omega⟩
  | s + 1, i =>
    if hs : s < C.n - C.m then
      let g : Fin (C.n - C.m) := ⟨s, hs⟩
      let jIdx : Fin C.n := ⟨(C.leftIn g).val, by have := (C.leftIn g).isLt; omega⟩
      let kIdx : Fin C.n := ⟨(C.rightIn g).val, by have := (C.rightIn g).isLt; omega⟩
      let outIdx : Fin C.n := ⟨C.m + s, by omega⟩
      if i = outIdx then Wire.gateOut g
      else if i = kIdx then Wire.fan2R g
      else if i = jIdx then Wire.fan1R g
      else regState C s i
    else regState C s i

/-- First `FANOUT` input wire `r₁(g)` consumed at Step 2a of gate `g`. -/
def gateR1 (C : NandCircuit) (g : Fin (C.n - C.m)) : Wire C.m C.n :=
  regState C g.val ⟨(C.leftIn g).val, by have := (C.leftIn g).isLt; have := g.isLt; omega⟩

/-- Second `FANOUT` input wire `r₂(g)` consumed at Step 2b of gate `g`
    (reading `fan1R g` directly when `leftIn g = rightIn g`). -/
def gateR2 (C : NandCircuit) (g : Fin (C.n - C.m)) : Wire C.m C.n :=
  if (C.rightIn g).val = (C.leftIn g).val then Wire.fan1R g
  else regState C g.val ⟨(C.rightIn g).val, by have := (C.rightIn g).isLt; have := g.isLt; omega⟩

/-- Boolean circuit value of every wire in `Wire C.m C.n`. -/
def wireVal (C : NandCircuit) : Wire C.m C.n → Bool
  | Wire.inp i => C.inVal i
  | Wire.fan1R g => C.evalAt (C.leftIn g).val (by have := (C.leftIn g).isLt; have := g.isLt; omega)
  | Wire.fan1C g => C.evalAt (C.leftIn g).val (by have := (C.leftIn g).isLt; have := g.isLt; omega)
  | Wire.fan2R g => C.evalAt (C.rightIn g).val (by have := (C.rightIn g).isLt; have := g.isLt; omega)
  | Wire.fan2C g => C.evalAt (C.rightIn g).val (by have := (C.rightIn g).isLt; have := g.isLt; omega)
  | Wire.gateOut g => C.evalAt (C.m + g.val) (by have := g.isLt; omega)

lemma wireVal_regState (C : NandCircuit) (s : ℕ) (hs : s ≤ C.n - C.m)
    (i : Fin C.n) (hi : i.val < C.m + s) :
    wireVal C (regState C s i) = C.evalAt i.val i.isLt := by
  induction s generalizing i with
  | zero =>
    have him : i.val < C.m := by omega
    simp only [regState, him, ↓reduceDIte, wireVal]
    exact (C.evalAt_input ⟨i.val, him⟩).symm
  | succ s ih =>
    have hs_lt : s < C.n - C.m := by omega
    let g : Fin (C.n - C.m) := ⟨s, hs_lt⟩
    let jIdx : Fin C.n := ⟨(C.leftIn g).val, by have := (C.leftIn g).isLt; omega⟩
    let kIdx : Fin C.n := ⟨(C.rightIn g).val, by have := (C.rightIn g).isLt; omega⟩
    let outIdx : Fin C.n := ⟨C.m + s, by omega⟩
    simp only [regState, hs_lt, ↓reduceDIte]
    by_cases h1 : i = outIdx
    · rw [if_pos h1, h1]; rfl
    · rw [if_neg h1]
      by_cases h2 : i = kIdx
      · rw [if_pos h2, h2]; rfl
      · rw [if_neg h2]
        by_cases h3 : i = jIdx
        · rw [if_pos h3, h3]; rfl
        · rw [if_neg h3]
          have hi_lt : i.val < C.m + s := by
            have hne : i.val ≠ C.m + s := fun h => h1 (Fin.ext h)
            omega
          exact ih (by omega) i hi_lt

lemma wireVal_gateR1 (C : NandCircuit) (g : Fin (C.n - C.m)) :
    wireVal C (gateR1 C g) = wireVal C (Wire.fan1R g) := by
  unfold gateR1
  rw [wireVal_regState C g.val (by omega) _ (by dsimp; exact (C.leftIn g).isLt)]
  rfl

lemma wireVal_gateR2 (C : NandCircuit) (g : Fin (C.n - C.m)) :
    wireVal C (gateR2 C g) = wireVal C (Wire.fan2R g) := by
  unfold gateR2
  by_cases hjk : (C.rightIn g).val = (C.leftIn g).val
  · simp only [hjk, ↓reduceIte, wireVal]
  · simp only [hjk, ↓reduceIte]
    rw [wireVal_regState C g.val (by omega) _ (by dsimp; exact (C.rightIn g).isLt)]
    rfl

/-- Pairs emitted for input `i : Fin C.m` (Step 1). -/
def inputPair (C : NandCircuit) (i : Fin C.m) : Term (Var C.m C.n) × Term (Var C.m C.n) :=
  let a := Wire.inp i
  (Term.var (Var.u a), Term.var (if C.inVal i then Var.t a else Var.e a))

/-- The 11 pairs emitted for gate `g : Fin (C.n - C.m)` (Steps 2a, 2b, 2c). -/
def gatePairs (C : NandCircuit) (g : Fin (C.n - C.m)) :
    List (Term (Var C.m C.n) × Term (Var C.m C.n)) :=
  let r1 := gateR1 C g
  let r2 := gateR2 C g
  let r1' := Wire.fan1R g
  let c1 := Wire.fan1C g
  let r2' := Wire.fan2R g
  let c2 := Wire.fan2C g
  let x := Wire.gateOut g
  let α : Term (Var C.m C.n) :=
    if g.val + 1 < C.n - C.m then Term.var (Var.u x)
    else Term.f (Term.var Var.z) (Term.var Var.w)
  [ -- Step 2a (`FANOUT r1 -> (r1', c1)`)
    (Term.f (Term.var (Var.u r1')) (Term.var (Var.u c1)), Term.var (Var.u r1)),
    (Term.var (Var.t r1), Term.f (Term.var (Var.t r1')) (Term.var (Var.t c1))),
    (Term.var (Var.e r1), Term.f (Term.var (Var.e r1')) (Term.var (Var.e c1))),
    -- Step 2b (`FANOUT r2 -> (r2', c2)`)
    (Term.f (Term.var (Var.u r2')) (Term.var (Var.u c2)), Term.var (Var.u r2)),
    (Term.var (Var.t r2), Term.f (Term.var (Var.t r2')) (Term.var (Var.t c2))),
    (Term.var (Var.e r2), Term.f (Term.var (Var.e r2')) (Term.var (Var.e c2))),
    -- Step 2c (`NAND (c1, c2) -> x`)
    (Term.f (Term.var (Var.pad g)) α, Term.var (Var.u c1)),
    (Term.var (Var.t c1), Term.f (Term.var Var.z) (Term.var (Var.u c2))),
    (Term.var (Var.e c1), Term.f (Term.var Var.z) (Term.var (Var.t x))),
    (Term.var (Var.t c2), Term.var (Var.e x)),
    (Term.var (Var.e c2), Term.var (Var.t x)) ]

/-- The 2 termination pairs emitted for final register `i : Fin C.n` (Step 3). -/
def termPairs (C : NandCircuit) (i : Fin C.n) :
    List (Term (Var C.m C.n) × Term (Var C.m C.n)) :=
  let r := regState C (C.n - C.m) i
  let fzz := Term.f (Term.var Var.z) (Term.var Var.z)
  if i.val + 1 < C.n then
    [(Term.var (Var.t r), fzz), (Term.var (Var.e r), fzz)]
  else
    [(Term.var (Var.t r), fzz), (Term.var (Var.e r), Term.var Var.z)]

/-- Full list of pairs `(M_ℓ, N_ℓ)` for `C.m < C.n`. -/
def allPairs (C : NandCircuit) : List (Term (Var C.m C.n) × Term (Var C.m C.n)) :=
  (List.finRange C.m).map (inputPair C) ++
  (List.finRange (C.n - C.m)).flatMap (gatePairs C) ++
  (List.finRange C.n).flatMap (termPairs C)

lemma allPairs_ne_nil (C : NandCircuit) : allPairs C ≠ [] := by
  intro h
  have hlen := congrArg List.length h
  have := C.hm
  simp [allPairs] at hlen
  omega

/-- **The Single-Pair Reduction `reduceCircuit C = (M, N)` (`PROOF.md` §2):**
    Handles both `n = m` (base case) and `n > m` (right-comb of `allPairs C`). -/
def reduceCircuit (C : NandCircuit) : Term (Var C.m C.n) × Term (Var C.m C.n) :=
  if C.m = C.n then
    if C.output then
      (Term.f (Term.var Var.z) (Term.var Var.w), Term.f (Term.var Var.z) (Term.var Var.z))
    else
      (Term.f (Term.var Var.z) (Term.var Var.w), Term.var Var.z)
  else
    rightComb (Term.var Var.z, Term.var Var.z) (allPairs C)

/-! ## Section 3: Exact Wire-Ownership & Strict Left-Linearity (`M.IsLinear`) -/

/-- Age / birth step of a wire (`0` for inputs, `g.val + 1` for wires created at gate `g`). -/
def wireBirth {m n : ℕ} : Wire m n → ℕ
  | Wire.inp _ => 0
  | Wire.fan1R g => g.val + 1
  | Wire.fan1C g => g.val + 1
  | Wire.fan2R g => g.val + 1
  | Wire.fan2C g => g.val + 1
  | Wire.gateOut g => g.val + 1

/-- Every active register `regState C s i` (`i < m + s`) has birth `≤ s`, is never `fan1C`/`fan2C`,
    and is distinct from every other active register `i' < m + s`. -/
lemma regState_props (C : NandCircuit) (s : ℕ) (hs : s ≤ C.n - C.m) :
    (∀ i : Fin C.n, i.val < C.m + s → wireBirth (regState C s i) ≤ s) ∧
    (∀ i : Fin C.n, i.val < C.m + s →
      (∀ g, regState C s i ≠ Wire.fan1C g) ∧ (∀ g, regState C s i ≠ Wire.fan2C g)) ∧
    (∀ i₁ i₂ : Fin C.n, i₁.val < C.m + s → i₂.val < C.m + s →
      regState C s i₁ = regState C s i₂ → i₁ = i₂) := by
  induction s with
  | zero =>
    refine ⟨?_, ?_, ?_⟩
    · intro i hi
      have him : i.val < C.m := by omega
      simp [regState, him, wireBirth]
    · intro i hi
      have him : i.val < C.m := by omega
      simp [regState, him]
    · intro i₁ i₂ h1 h2 hEq
      have h1' : i₁.val < C.m := by omega
      have h2' : i₂.val < C.m := by omega
      simp only [regState, h1', h2', ↓reduceDIte, Wire.inp.injEq, Fin.ext_iff] at hEq
      exact Fin.ext hEq
  | succ s ih =>
    rcases ih (by omega) with ⟨ihBirth, ihNoC, ihInj⟩
    have hs_lt : s < C.n - C.m := by omega
    let g : Fin (C.n - C.m) := ⟨s, hs_lt⟩
    let jIdx : Fin C.n := ⟨(C.leftIn g).val, by have := (C.leftIn g).isLt; omega⟩
    let kIdx : Fin C.n := ⟨(C.rightIn g).val, by have := (C.rightIn g).isLt; omega⟩
    let outIdx : Fin C.n := ⟨C.m + s, by omega⟩
    have hj_lt : jIdx.val < C.m + s := (C.leftIn g).isLt
    have hk_lt : kIdx.val < C.m + s := (C.rightIn g).isLt
    have hbirth_lt : ∀ i : Fin C.n, i.val < C.m + s → wireBirth (regState C s i) < s + 1 :=
      fun i hi => Nat.lt_succ_of_le (ihBirth i hi)
    refine ⟨?_, ?_, ?_⟩
    · intro i hi
      simp only [regState, hs_lt, ↓reduceDIte]
      split_ifs with h1 h2 h3
      · simp [wireBirth, g]
      · simp [wireBirth, g]
      · simp [wireBirth, g]
      · have hi' : i.val < C.m + s := by have : i.val ≠ C.m + s := fun h => h1 (Fin.ext h); omega
        exact Nat.le_succ_of_le (ihBirth i hi')
    · intro i hi
      simp only [regState, hs_lt, ↓reduceDIte]
      split_ifs with h1 h2 h3
      · exact ⟨(fun _ h => nomatch h), (fun _ h => nomatch h)⟩
      · exact ⟨(fun _ h => nomatch h), (fun _ h => nomatch h)⟩
      · exact ⟨(fun _ h => nomatch h), (fun _ h => nomatch h)⟩
      · have hi' : i.val < C.m + s := by have : i.val ≠ C.m + s := fun h => h1 (Fin.ext h); omega
        exact ihNoC i hi'
    · intro i₁ i₂ h1 h2 hEq
      simp only [regState, hs_lt, ↓reduceDIte] at hEq
      have hne_old : ∀ (a : Fin C.n), a.val < C.m + s →
          regState C s a ≠ Wire.gateOut g ∧ regState C s a ≠ Wire.fan2R g ∧
          regState C s a ≠ Wire.fan1R g := by
        intro a ha
        have hb := hbirth_lt a ha
        exact ⟨fun h => by rw [h] at hb; simp [wireBirth, g] at hb,
               fun h => by rw [h] at hb; simp [wireBirth, g] at hb,
               fun h => by rw [h] at hb; simp [wireBirth, g] at hb⟩
      by_cases c1 : i₁ = outIdx
      · rw [if_pos c1] at hEq
        by_cases d1 : i₂ = outIdx
        · exact c1.trans d1.symm
        · rw [if_neg d1] at hEq
          by_cases d2 : i₂ = kIdx
          · rw [if_pos d2] at hEq; exact nomatch hEq
          · rw [if_neg d2] at hEq
            by_cases d3 : i₂ = jIdx
            · rw [if_pos d3] at hEq; exact nomatch hEq
            · rw [if_neg d3] at hEq
              exact absurd hEq.symm (hne_old i₂ (by have : i₂.val ≠ C.m + s := fun h => d1 (Fin.ext h); omega)).1
      · rw [if_neg c1] at hEq
        by_cases c2 : i₁ = kIdx
        · rw [if_pos c2] at hEq
          by_cases d1 : i₂ = outIdx
          · rw [if_pos d1] at hEq; exact nomatch hEq
          · rw [if_neg d1] at hEq
            by_cases d2 : i₂ = kIdx
            · exact c2.trans d2.symm
            · rw [if_neg d2] at hEq
              by_cases d3 : i₂ = jIdx
              · rw [if_pos d3] at hEq; exact nomatch hEq
              · rw [if_neg d3] at hEq
                exact absurd hEq.symm (hne_old i₂ (by have : i₂.val ≠ C.m + s := fun h => d1 (Fin.ext h); omega)).2.1
        · rw [if_neg c2] at hEq
          by_cases c3 : i₁ = jIdx
          · rw [if_pos c3] at hEq
            by_cases d1 : i₂ = outIdx
            · rw [if_pos d1] at hEq; exact nomatch hEq
            · rw [if_neg d1] at hEq
              by_cases d2 : i₂ = kIdx
              · rw [if_pos d2] at hEq; exact nomatch hEq
              · rw [if_neg d2] at hEq
                by_cases d3 : i₂ = jIdx
                · exact c3.trans d3.symm
                · rw [if_neg d3] at hEq
                  exact absurd hEq.symm (hne_old i₂ (by have : i₂.val ≠ C.m + s := fun h => d1 (Fin.ext h); omega)).2.2
          · rw [if_neg c3] at hEq
            have hi1' : i₁.val < C.m + s := by have : i₁.val ≠ C.m + s := fun h => c1 (Fin.ext h); omega
            by_cases d1 : i₂ = outIdx
            · rw [if_pos d1] at hEq; exact absurd hEq (hne_old i₁ hi1').1
            · rw [if_neg d1] at hEq
              by_cases d2 : i₂ = kIdx
              · rw [if_pos d2] at hEq; exact absurd hEq (hne_old i₁ hi1').2.1
              · rw [if_neg d2] at hEq
                by_cases d3 : i₂ = jIdx
                · rw [if_pos d3] at hEq; exact absurd hEq (hne_old i₁ hi1').2.2
                · rw [if_neg d3] at hEq
                  exact ihInj i₁ i₂ hi1' (by have : i₂.val ≠ C.m + s := fun h => d1 (Fin.ext h); omega) hEq

/-- Key wire-consumption separation: once a wire `r` is overwritten at gate `g`, it NEVER appears
    in `regState C s i` for any `s > g.val` and any `i < C.m + s`! -/
lemma regState_ne_consumed (C : NandCircuit) (g : Fin (C.n - C.m)) (s : ℕ)
    (hgs : g.val < s) (hs : s ≤ C.n - C.m) (i : Fin C.n) (hi : i.val < C.m + s) :
    regState C s i ≠ gateR1 C g ∧ regState C s i ≠ gateR2 C g := by
  induction s generalizing i with
  | zero => omega
  | succ s ih =>
    have hs_lt : s < C.n - C.m := by omega
    let g' : Fin (C.n - C.m) := ⟨s, hs_lt⟩
    let jIdx : Fin C.n := ⟨(C.leftIn g').val, by have := (C.leftIn g').isLt; omega⟩
    let kIdx : Fin C.n := ⟨(C.rightIn g').val, by have := (C.rightIn g').isLt; omega⟩
    let outIdx : Fin C.n := ⟨C.m + s, by omega⟩
    have hr1_birth : wireBirth (gateR1 C g) ≤ g.val :=
      (regState_props C g.val (by omega)).1 (C.finLeftIn g) (C.leftIn g).isLt
    have hr2_birth : wireBirth (gateR2 C g) ≤ g.val + 1 := by
      unfold gateR2
      split_ifs
      · simp [wireBirth]
      · exact Nat.le_succ_of_le ((regState_props C g.val (by omega)).1 (C.finRightIn g) (C.rightIn g).isLt)
    by_cases hEq_s : s = g.val
    · have hg' : g' = g := Fin.ext hEq_s
      simp only [regState, hs_lt, ↓reduceDIte]
      have hInj := (regState_props C g.val (by omega)).2.2
      have hgateOut_ne : Wire.gateOut g' ≠ gateR1 C g ∧ Wire.gateOut g' ≠ gateR2 C g := by
        constructor
        · intro h; rw [← h] at hr1_birth; simp [wireBirth, g', hEq_s] at hr1_birth
        · intro h; unfold gateR2 at h
          by_cases hjk : (C.rightIn g).val = (C.leftIn g).val
          · rw [if_pos hjk] at h; exact nomatch h
          · rw [if_neg hjk] at h
            have hlt := (regState_props C g.val (by omega)).1 (C.finRightIn g) (C.rightIn g).isLt
            change wireBirth (regState C g.val ⟨(C.rightIn g).val, _⟩) ≤ g.val at hlt
            rw [← h] at hlt; simp [wireBirth, g', hEq_s] at hlt
      have hfan2_ne : Wire.fan2R g' ≠ gateR1 C g ∧ Wire.fan2R g' ≠ gateR2 C g := by
        constructor
        · intro h; rw [← h] at hr1_birth; simp [wireBirth, g', hEq_s] at hr1_birth
        · intro h; unfold gateR2 at h
          by_cases hjk : (C.rightIn g).val = (C.leftIn g).val
          · rw [if_pos hjk] at h; exact nomatch h
          · rw [if_neg hjk] at h
            have hlt := (regState_props C g.val (by omega)).1 (C.finRightIn g) (C.rightIn g).isLt
            change wireBirth (regState C g.val ⟨(C.rightIn g).val, _⟩) ≤ g.val at hlt
            rw [← h] at hlt; simp [wireBirth, g', hEq_s] at hlt
      split_ifs with c1 c2 c3
      · exact hgateOut_ne
      · exact hfan2_ne
      · constructor
        · intro h; rw [← h] at hr1_birth; simp [wireBirth, g', hEq_s] at hr1_birth
        · intro h; unfold gateR2 at h
          by_cases hjk : (C.rightIn g).val = (C.leftIn g).val
          · exact c2 (by rw [c3]; apply Fin.ext; change (C.leftIn g').val = (C.rightIn g').val; rw [hg', hjk])
          · rw [if_neg hjk] at h
            have hlt := (regState_props C g.val (by omega)).1 (C.finRightIn g) (C.rightIn g).isLt
            change wireBirth (regState C g.val ⟨(C.rightIn g).val, _⟩) ≤ g.val at hlt
            rw [← h] at hlt; simp [wireBirth, g', hEq_s] at hlt
      · have hi' : i.val < C.m + g.val := by
          have : i.val ≠ C.m + s := fun h => c1 (Fin.ext h); omega
        constructor
        · intro h
          have heq := hInj i (C.finLeftIn g) hi' (C.leftIn g).isLt (by simpa [hEq_s, gateR1, NandCircuit.finLeftIn] using h)
          exact c3 (by rw [heq]; apply Fin.ext; change (C.leftIn g).val = (C.leftIn g').val; rw [hg'])
        · intro h
          unfold gateR2 at h
          by_cases hjk : (C.rightIn g).val = (C.leftIn g).val
          · rw [if_pos hjk] at h
            have hb := (regState_props C g.val (by omega)).1 i hi'
            rw [hEq_s] at h; rw [h] at hb; simp [wireBirth] at hb
          · rw [if_neg hjk] at h
            have heq := hInj i (C.finRightIn g) hi' (C.rightIn g).isLt (by simpa [hEq_s, NandCircuit.finRightIn] using h)
            exact c2 (by rw [heq]; apply Fin.ext; change (C.rightIn g).val = (C.rightIn g').val; rw [hg'])
    · simp only [regState, hs_lt, ↓reduceDIte]
      split_ifs with c1 c2 c3
      · constructor
        · intro h; rw [← h] at hr1_birth; simp [wireBirth, g'] at hr1_birth; omega
        · intro h; rw [← h] at hr2_birth; simp [wireBirth, g'] at hr2_birth; omega
      · constructor
        · intro h; rw [← h] at hr1_birth; simp [wireBirth, g'] at hr1_birth; omega
        · intro h; rw [← h] at hr2_birth; simp [wireBirth, g'] at hr2_birth; omega
      · constructor
        · intro h; rw [← h] at hr1_birth; simp [wireBirth, g'] at hr1_birth; omega
        · intro h; rw [← h] at hr2_birth; simp [wireBirth, g'] at hr2_birth; omega
      · have hi' : i.val < C.m + s := by have : i.val ≠ C.m + s := fun h => c1 (Fin.ext h); omega
        exact ih (by omega) (by omega) i hi'

/-- Every consumer slot `(gateR1 g, gateR2 g, fan1C g, fan2C g, regState (n-m) i)` consumes a
    globally unique wire across the entire circuit! -/
lemma consumed_wires_nodup (C : NandCircuit) :
    ((List.finRange (C.n - C.m)).flatMap (fun g => [gateR1 C g, gateR2 C g, Wire.fan1C g, Wire.fan2C g]) ++
     (List.finRange C.n).map (fun i => regState C (C.n - C.m) i)).Nodup := by
  have hnoC : ∀ (g : Fin (C.n - C.m)) (g' : Fin (C.n - C.m)),
      gateR1 C g ≠ Wire.fan1C g' ∧ gateR1 C g ≠ Wire.fan2C g' ∧
      gateR2 C g ≠ Wire.fan1C g' ∧ gateR2 C g ≠ Wire.fan2C g' := by
    intro g g'
    have h1 := (regState_props C g.val (by omega)).2.1 (C.finLeftIn g) (C.leftIn g).isLt
    refine ⟨h1.1 g', h1.2 g', ?_, ?_⟩
    · unfold gateR2; split_ifs
      · exact fun h => nomatch h
      · exact ((regState_props C g.val (by omega)).2.1 (C.finRightIn g) (C.rightIn g).isLt).1 g'
    · unfold gateR2; split_ifs
      · exact fun h => nomatch h
      · exact ((regState_props C g.val (by omega)).2.1 (C.finRightIn g) (C.rightIn g).isLt).2 g'
  have hr1_ne_r2 : ∀ g : Fin (C.n - C.m), gateR1 C g ≠ gateR2 C g := by
    intro g
    unfold gateR2
    split_ifs with hjk
    · intro h
      have hb := (regState_props C g.val (by omega)).1 (C.finLeftIn g) (C.leftIn g).isLt
      change wireBirth (gateR1 C g) ≤ g.val at hb
      rw [h] at hb; simp [wireBirth] at hb
    · intro h
      have heq := (regState_props C g.val (by omega)).2.2 (C.finLeftIn g) (C.finRightIn g)
        (C.leftIn g).isLt (C.rightIn g).isLt h
      exact hjk (congrArg Fin.val heq).symm
  have hgate_disj : ∀ g₁ g₂ : Fin (C.n - C.m), g₁.val < g₂.val →
      ∀ x ∈ [gateR1 C g₁, gateR2 C g₁, Wire.fan1C g₁, Wire.fan2C g₁],
      ∀ y ∈ [gateR1 C g₂, gateR2 C g₂, Wire.fan1C g₂, Wire.fan2C g₂], x ≠ y := by
    intro g₁ g₂ hlt x hx y hy
    have hsep1 := regState_ne_consumed C g₁ g₂.val hlt (by omega) (C.finLeftIn g₂) (C.leftIn g₂).isLt
    have hsep2 : gateR2 C g₂ ≠ gateR1 C g₁ ∧ gateR2 C g₂ ≠ gateR2 C g₁ := by
      by_cases hjk2 : (C.rightIn g₂).val = (C.leftIn g₂).val
      · have hEq2 : gateR2 C g₂ = Wire.fan1R g₂ := by unfold gateR2; rw [if_pos hjk2]
        rw [hEq2]
        have hb1 := (regState_props C g₁.val (by omega)).1 (C.finLeftIn g₁) (C.leftIn g₁).isLt
        change wireBirth (gateR1 C g₁) ≤ g₁.val at hb1
        have hb2 : wireBirth (gateR2 C g₁) ≤ g₁.val + 1 := by
          unfold gateR2; split_ifs
          · simp [wireBirth]
          · exact Nat.le_succ_of_le ((regState_props C g₁.val (by omega)).1 (C.finRightIn g₁) (C.rightIn g₁).isLt)
        exact ⟨fun h => by rw [← h] at hb1; simp [wireBirth] at hb1; omega,
               fun h => by rw [← h] at hb2; simp [wireBirth] at hb2; omega⟩
      · have hEq2 : gateR2 C g₂ = regState C g₂.val (C.finRightIn g₂) := by
          unfold gateR2; rw [if_neg hjk2]; rfl
        rw [hEq2]
        exact regState_ne_consumed C g₁ g₂.val hlt (by omega) (C.finRightIn g₂) (C.rightIn g₂).isLt
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hx hy
    rcases hx with rfl | rfl | rfl | rfl <;> rcases hy with rfl | rfl | rfl | rfl
    · exact hsep1.1.symm
    · exact hsep2.1.symm
    · exact (hnoC g₁ g₂).1
    · exact (hnoC g₁ g₂).2.1
    · exact hsep1.2.symm
    · exact hsep2.2.symm
    · exact (hnoC g₁ g₂).2.2.1
    · exact (hnoC g₁ g₂).2.2.2
    · exact (hnoC g₂ g₁).1.symm
    · exact (hnoC g₂ g₁).2.2.1.symm
    · intro h; injection h with heq; exact absurd (congrArg Fin.val heq) (by omega)
    · exact fun h => nomatch h
    · exact (hnoC g₂ g₁).2.1.symm
    · exact (hnoC g₂ g₁).2.2.2.symm
    · exact fun h => nomatch h
    · intro h; injection h with heq; exact absurd (congrArg Fin.val heq) (by omega)
  rw [List.nodup_append]
  refine ⟨?_, ?_, ?_⟩
  · rw [List.nodup_flatMap]
    refine ⟨?_, ?_⟩
    · intro g _
      simp [hr1_ne_r2 g, (hnoC g g).1, (hnoC g g).2.1, (hnoC g g).2.2.1, (hnoC g g).2.2.2]
    · rw [List.pairwise_iff_getElem]
      intro i j hi hj hij x hx hy
      have hlt : (List.finRange (C.n - C.m))[i].val < (List.finRange (C.n - C.m))[j].val := by
        simp [hij]
      exact hgate_disj _ _ hlt x hx x hy rfl
  · rw [List.nodup_map_iff_inj_on (List.nodup_finRange C.n)]
    intro i₁ _ i₂ _ hEq
    exact (regState_props C (C.n - C.m) le_rfl).2.2 i₁ i₂
      (by have := i₁.isLt; have := C.hmn; omega) (by have := i₂.isLt; have := C.hmn; omega) hEq
  · intro x hx y hy
    rw [List.mem_flatMap] at hx
    rcases hx with ⟨g, _, hxg⟩
    rw [List.mem_map] at hy
    rcases hy with ⟨i, _, rfl⟩
    have hhi : i.val < C.m + (C.n - C.m) := by have := i.isLt; have := C.hmn; omega
    have hsep := regState_ne_consumed C g (C.n - C.m) g.isLt le_rfl i hhi
    have hnoCi := (regState_props C (C.n - C.m) le_rfl).2.1 i hhi
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hxg
    rcases hxg with rfl | rfl | rfl | rfl
    · exact hsep.1.symm
    · exact hsep.2.symm
    · exact (hnoCi.1 g).symm
    · exact (hnoCi.2 g).symm

/-- **Strict Left-Linearity (`PROOF.md` §2):** Every variable occurs at most once in `M`. -/
theorem reduceCircuit_leftLinear (C : NandCircuit) : (reduceCircuit C).1.IsLinear := by
  unfold reduceCircuit Term.IsLinear
  by_cases hmn : C.m = C.n
  · simp only [hmn, ↓reduceIte]
    split_ifs <;> simp [Term.vars]
  · simp only [hmn, ↓reduceIte]
    rw [rightComb_vars _ _ (allPairs_ne_nil C)]
    have hcount_flatMap : ∀ {α β : Type} [DecidableEq β] (l : List α) (f : α → List β) (x : β),
        (l.flatMap f).count x = (l.map (fun a => (f a).count x)).sum := by
      intro α β _ l f x
      induction l with
      | nil => simp
      | cons a rest ih => simp [List.count_append, ih]
    have hsum_le_one_of_unique : ∀ {α : Type} (l : List α) (f : α → ℕ),
        l.Nodup → (∀ a ∈ l, f a ≤ 1) → (∀ a ∈ l, ∀ b ∈ l, f a ≠ 0 → f b ≠ 0 → a = b) →
        (l.map f).sum ≤ 1 := by
      intro α l f hnd hle huniq
      induction l with
      | nil => simp
      | cons a rest ih =>
        rw [List.nodup_cons] at hnd
        simp only [List.map_cons, List.sum_cons]
        by_cases ha0 : f a = 0
        · rw [ha0, zero_add]
          exact ih hnd.2 (fun x hx => hle x (List.mem_cons_of_mem a hx))
            (fun x hx y hy => huniq x (List.mem_cons_of_mem a hx) y (List.mem_cons_of_mem a hy))
        · have hrest0 : ∀ x ∈ rest, f x = 0 := by
            intro x hx
            by_contra hne
            have := huniq a List.mem_cons_self x (List.mem_cons_of_mem a hx) ha0 hne
            exact hnd.1 (this ▸ hx)
          have hsum0 : (rest.map f).sum = 0 := by
            apply List.sum_eq_zero
            intro y hy; rcases List.mem_map.mp hy with ⟨x, hx, rfl⟩; exact hrest0 x hx
          rw [hsum0, add_zero]
          exact hle a List.mem_cons_self
    have hsum_eq_zero : ∀ {α : Type} (l : List α) (f : α → ℕ),
        (∀ a ∈ l, f a = 0) → (l.map f).sum = 0 := by
      intro α l f h0
      apply List.sum_eq_zero
      intro y hy; rcases List.mem_map.mp hy with ⟨a, ha, rfl⟩; exact h0 a ha
    have hcons_nd :
        ((List.finRange (C.n - C.m)).flatMap (fun g => [gateR1 C g, gateR2 C g, Wire.fan1C g, Wire.fan2C g]) ++
         (List.finRange C.n).map (fun i => regState C (C.n - C.m) i)).Nodup :=
      consumed_wires_nodup C
    have hcons_count : ∀ a : Wire C.m C.n,
        ((List.finRange (C.n - C.m)).flatMap (fun g => [gateR1 C g, gateR2 C g, Wire.fan1C g, Wire.fan2C g])).count a +
        ((List.finRange C.n).map (fun i => regState C (C.n - C.m) i)).count a ≤ 1 := by
      intro a
      rw [← List.count_append]
      exact List.nodup_iff_count_le_one.mp hcons_nd a
    have hgate_vars : ∀ g : Fin (C.n - C.m),
        (gatePairs C g).flatMap (fun p => p.1.vars) =
        [Var.u (Wire.fan1R g), Var.u (Wire.fan1C g), Var.t (gateR1 C g), Var.e (gateR1 C g),
         Var.u (Wire.fan2R g), Var.u (Wire.fan2C g), Var.t (gateR2 C g), Var.e (gateR2 C g),
         Var.pad g] ++
        (if g.val + 1 < C.n - C.m then [Var.u (Wire.gateOut g)] else [Var.z, Var.w]) ++
        [Var.t (Wire.fan1C g), Var.e (Wire.fan1C g), Var.t (Wire.fan2C g), Var.e (Wire.fan2C g)] := by
      intro g; unfold gatePairs; split_ifs <;> rfl
    have hterm_vars : ∀ i : Fin C.n,
        (termPairs C i).flatMap (fun p => p.1.vars) =
        [Var.t (regState C (C.n - C.m) i), Var.e (regState C (C.n - C.m) i)] := by
      intro i; unfold termPairs; split_ifs <;> rfl
    have hcount_gate_eq : ∀ (v : Var C.m C.n) (g : Fin (C.n - C.m)),
        ((gatePairs C g).flatMap (fun p => p.1.vars)).count v =
        (if Var.u (Wire.fan1R g) = v then 1 else 0) +
        (if Var.u (Wire.fan1C g) = v then 1 else 0) +
        (if Var.t (gateR1 C g) = v then 1 else 0) +
        (if Var.e (gateR1 C g) = v then 1 else 0) +
        (if Var.u (Wire.fan2R g) = v then 1 else 0) +
        (if Var.u (Wire.fan2C g) = v then 1 else 0) +
        (if Var.t (gateR2 C g) = v then 1 else 0) +
        (if Var.e (gateR2 C g) = v then 1 else 0) +
        (if Var.pad g = v then 1 else 0) +
        (if g.val + 1 < C.n - C.m then (if Var.u (Wire.gateOut g) = v then 1 else 0)
         else (if Var.z = v then 1 else 0) + (if Var.w = v then 1 else 0)) +
        (if Var.t (Wire.fan1C g) = v then 1 else 0) +
        (if Var.e (Wire.fan1C g) = v then 1 else 0) +
        (if Var.t (Wire.fan2C g) = v then 1 else 0) +
        (if Var.e (Wire.fan2C g) = v then 1 else 0) := by
      intro v g
      rw [hgate_vars g]
      by_cases hglt : g.val + 1 < C.n - C.m
      · rw [if_pos hglt, if_pos hglt]
        simp only [List.count_append, List.count_cons, List.count_nil, beq_iff_eq]
        omega
      · rw [if_neg hglt, if_neg hglt]
        simp only [List.count_append, List.count_cons, List.count_nil, beq_iff_eq]
        omega
    have hcount_term_eq : ∀ (v : Var C.m C.n) (i : Fin C.n),
        ((termPairs C i).flatMap (fun p => p.1.vars)).count v =
        (if Var.t (regState C (C.n - C.m) i) = v then 1 else 0) +
        (if Var.e (regState C (C.n - C.m) i) = v then 1 else 0) := by
      intro v i
      rw [hterm_vars i]
      simp only [List.count_cons, List.count_nil, beq_iff_eq, Nat.add_zero, Nat.zero_add]
      omega
    have hcount_inp_eq : ∀ (v : Var C.m C.n) (i : Fin C.m),
        ((inputPair C i).1.vars).count v = if Var.u (Wire.inp i) = v then 1 else 0 := by
      intro v i
      simp only [inputPair, Term.vars, List.count_cons, List.count_nil, beq_iff_eq, Nat.zero_add]
    rw [List.nodup_iff_count_le_one]
    intro v
    rw [allPairs, List.flatMap_append, List.flatMap_append, List.count_append, List.count_append,
        List.flatMap_map, List.flatMap_assoc, List.flatMap_assoc]
    have hc1 := hcount_flatMap (List.finRange C.m) (fun a => (inputPair C a).1.vars) v
    have hc2 := hcount_flatMap (List.finRange (C.n - C.m)) (fun x => (gatePairs C x).flatMap (fun p => p.1.vars)) v
    have hc3 := hcount_flatMap (List.finRange C.n) (fun x => (termPairs C x).flatMap (fun p => p.1.vars)) v
    change (List.flatMap (fun a => (inputPair C a).1.vars) (List.finRange C.m)).count v +
           (List.flatMap (fun x => (gatePairs C x).flatMap (fun p => p.1.vars)) (List.finRange (C.n - C.m))).count v +
           (List.flatMap (fun x => (termPairs C x).flatMap (fun p => p.1.vars)) (List.finRange C.n)).count v ≤ 1
    rw [hc1, hc2, hc3]
    simp only [hcount_inp_eq, hcount_gate_eq, hcount_term_eq]
    cases v with
    | z =>
      have h1 : ((List.finRange C.m).map (fun i => if Var.u (Wire.inp i) = (Var.z : Var C.m C.n) then 1 else 0)).sum = 0 :=
        hsum_eq_zero _ _ (fun i _ => by simp)
      have h3 : ((List.finRange C.n).map (fun i =>
          (if Var.t (regState C (C.n - C.m) i) = (Var.z : Var C.m C.n) then 1 else 0) +
          (if Var.e (regState C (C.n - C.m) i) = (Var.z : Var C.m C.n) then 1 else 0))).sum = 0 :=
        hsum_eq_zero _ _ (fun i _ => by simp)
      rw [h1, h3, zero_add, add_zero]
      apply hsum_le_one_of_unique _ _ (List.nodup_finRange _)
      · intro g _; simp only [reduceCtorEq, ↓reduceIte]; split_ifs <;> omega
      · intro g₁ _ g₂ _ h₁ h₂
        by_cases c1 : g₁.val + 1 < C.n - C.m
        · simp [c1] at h₁
        · by_cases c2 : g₂.val + 1 < C.n - C.m
          · simp [c2] at h₂
          · exact Fin.ext (by have := g₁.isLt; have := g₂.isLt; omega)
    | w =>
      have h1 : ((List.finRange C.m).map (fun i => if Var.u (Wire.inp i) = (Var.w : Var C.m C.n) then 1 else 0)).sum = 0 :=
        hsum_eq_zero _ _ (fun i _ => by simp)
      have h3 : ((List.finRange C.n).map (fun i =>
          (if Var.t (regState C (C.n - C.m) i) = (Var.w : Var C.m C.n) then 1 else 0) +
          (if Var.e (regState C (C.n - C.m) i) = (Var.w : Var C.m C.n) then 1 else 0))).sum = 0 :=
        hsum_eq_zero _ _ (fun i _ => by simp)
      rw [h1, h3, zero_add, add_zero]
      apply hsum_le_one_of_unique _ _ (List.nodup_finRange _)
      · intro g _; simp only [reduceCtorEq, ↓reduceIte]; split_ifs <;> omega
      · intro g₁ _ g₂ _ h₁ h₂
        by_cases c1 : g₁.val + 1 < C.n - C.m
        · simp [c1] at h₁
        · by_cases c2 : g₂.val + 1 < C.n - C.m
          · simp [c2] at h₂
          · exact Fin.ext (by have := g₁.isLt; have := g₂.isLt; omega)
    | pad g0 =>
      have h1 : ((List.finRange C.m).map (fun i => if Var.u (Wire.inp i) = Var.pad g0 then 1 else 0)).sum = 0 :=
        hsum_eq_zero _ _ (fun i _ => by simp)
      have h3 : ((List.finRange C.n).map (fun i =>
          (if Var.t (regState C (C.n - C.m) i) = Var.pad g0 then 1 else 0) +
          (if Var.e (regState C (C.n - C.m) i) = Var.pad g0 then 1 else 0))).sum = 0 :=
        hsum_eq_zero _ _ (fun i _ => by simp)
      rw [h1, h3, zero_add, add_zero]
      apply hsum_le_one_of_unique _ _ (List.nodup_finRange _)
      · intro g _; simp only [reduceCtorEq, ↓reduceIte, Var.pad.injEq]; split_ifs <;> omega
      · intro g₁ _ g₂ _ h₁ h₂
        have hg1 : g₁ = g0 := by by_contra hne; simp only [reduceCtorEq, ↓reduceIte, Var.pad.injEq, hne] at h₁; split_ifs at h₁ <;> omega
        have hg2 : g₂ = g0 := by by_contra hne; simp only [reduceCtorEq, ↓reduceIte, Var.pad.injEq, hne] at h₂; split_ifs at h₂ <;> omega
        exact hg1.trans hg2.symm
    | u a =>
      have h3 : ((List.finRange C.n).map (fun i =>
          (if Var.t (regState C (C.n - C.m) i) = Var.u a then 1 else 0) +
          (if Var.e (regState C (C.n - C.m) i) = Var.u a then 1 else 0))).sum = 0 :=
        hsum_eq_zero _ _ (fun i _ => by simp)
      rw [h3, add_zero]
      cases a with
      | inp i0 =>
        have h2 : ((List.finRange (C.n - C.m)).map (fun g =>
            (if Var.u (Wire.fan1R g) = Var.u (Wire.inp i0) then 1 else 0) +
            (if Var.u (Wire.fan1C g) = Var.u (Wire.inp i0) then 1 else 0) +
            (if Var.t (gateR1 C g) = Var.u (Wire.inp i0) then 1 else 0) +
            (if Var.e (gateR1 C g) = Var.u (Wire.inp i0) then 1 else 0) +
            (if Var.u (Wire.fan2R g) = Var.u (Wire.inp i0) then 1 else 0) +
            (if Var.u (Wire.fan2C g) = Var.u (Wire.inp i0) then 1 else 0) +
            (if Var.t (gateR2 C g) = Var.u (Wire.inp i0) then 1 else 0) +
            (if Var.e (gateR2 C g) = Var.u (Wire.inp i0) then 1 else 0) +
            (if Var.pad g = Var.u (Wire.inp i0) then 1 else 0) +
            (if g.val + 1 < C.n - C.m then (if Var.u (Wire.gateOut g) = (Var.u (Wire.inp i0) : Var C.m C.n) then 1 else 0)
             else (if (Var.z : Var C.m C.n) = Var.u (Wire.inp i0) then 1 else 0) +
                  (if (Var.w : Var C.m C.n) = Var.u (Wire.inp i0) then 1 else 0)) +
            (if Var.t (Wire.fan1C g) = Var.u (Wire.inp i0) then 1 else 0) +
            (if Var.e (Wire.fan1C g) = Var.u (Wire.inp i0) then 1 else 0) +
            (if Var.t (Wire.fan2C g) = Var.u (Wire.inp i0) then 1 else 0) +
            (if Var.e (Wire.fan2C g) = Var.u (Wire.inp i0) then 1 else 0))).sum = 0 :=
          hsum_eq_zero _ _ (fun g _ => by simp only [Var.u.injEq, reduceCtorEq, ↓reduceIte]; split_ifs <;> rfl)
        rw [h2, add_zero]
        apply hsum_le_one_of_unique _ _ (List.nodup_finRange _)
        · intro i _; split_ifs <;> omega
        · intro i₁ _ i₂ _ h₁ h₂
          have hi1 : i₁ = i0 := by by_contra hne; simp [hne] at h₁
          have hi2 : i₂ = i0 := by by_contra hne; simp [hne] at h₂
          exact hi1.trans hi2.symm
      | fan1R g0 =>
        have h1 : ((List.finRange C.m).map (fun i => if Var.u (Wire.inp i) = Var.u (Wire.fan1R g0) then 1 else 0)).sum = 0 :=
          hsum_eq_zero _ _ (fun i _ => by simp)
        rw [h1, zero_add]
        apply hsum_le_one_of_unique _ _ (List.nodup_finRange _)
        · intro g _; simp only [Var.u.injEq, Wire.fan1R.injEq, reduceCtorEq, ↓reduceIte]; split_ifs <;> omega
        · intro g₁ _ g₂ _ h₁ h₂
          have hg1 : g₁ = g0 := by by_contra hne; simp only [Var.u.injEq, Wire.fan1R.injEq, reduceCtorEq, ↓reduceIte, hne] at h₁; split_ifs at h₁ <;> omega
          have hg2 : g₂ = g0 := by by_contra hne; simp only [Var.u.injEq, Wire.fan1R.injEq, reduceCtorEq, ↓reduceIte, hne] at h₂; split_ifs at h₂ <;> omega
          exact hg1.trans hg2.symm
      | fan1C g0 =>
        have h1 : ((List.finRange C.m).map (fun i => if Var.u (Wire.inp i) = Var.u (Wire.fan1C g0) then 1 else 0)).sum = 0 :=
          hsum_eq_zero _ _ (fun i _ => by simp)
        rw [h1, zero_add]
        apply hsum_le_one_of_unique _ _ (List.nodup_finRange _)
        · intro g _; simp only [Var.u.injEq, Wire.fan1C.injEq, reduceCtorEq, ↓reduceIte]; split_ifs <;> omega
        · intro g₁ _ g₂ _ h₁ h₂
          have hg1 : g₁ = g0 := by by_contra hne; simp only [Var.u.injEq, Wire.fan1C.injEq, reduceCtorEq, ↓reduceIte, hne] at h₁; split_ifs at h₁ <;> omega
          have hg2 : g₂ = g0 := by by_contra hne; simp only [Var.u.injEq, Wire.fan1C.injEq, reduceCtorEq, ↓reduceIte, hne] at h₂; split_ifs at h₂ <;> omega
          exact hg1.trans hg2.symm
      | fan2R g0 =>
        have h1 : ((List.finRange C.m).map (fun i => if Var.u (Wire.inp i) = Var.u (Wire.fan2R g0) then 1 else 0)).sum = 0 :=
          hsum_eq_zero _ _ (fun i _ => by simp)
        rw [h1, zero_add]
        apply hsum_le_one_of_unique _ _ (List.nodup_finRange _)
        · intro g _; simp only [Var.u.injEq, Wire.fan2R.injEq, reduceCtorEq, ↓reduceIte]; split_ifs <;> omega
        · intro g₁ _ g₂ _ h₁ h₂
          have hg1 : g₁ = g0 := by by_contra hne; simp only [Var.u.injEq, Wire.fan2R.injEq, reduceCtorEq, ↓reduceIte, hne] at h₁; split_ifs at h₁ <;> omega
          have hg2 : g₂ = g0 := by by_contra hne; simp only [Var.u.injEq, Wire.fan2R.injEq, reduceCtorEq, ↓reduceIte, hne] at h₂; split_ifs at h₂ <;> omega
          exact hg1.trans hg2.symm
      | fan2C g0 =>
        have h1 : ((List.finRange C.m).map (fun i => if Var.u (Wire.inp i) = Var.u (Wire.fan2C g0) then 1 else 0)).sum = 0 :=
          hsum_eq_zero _ _ (fun i _ => by simp)
        rw [h1, zero_add]
        apply hsum_le_one_of_unique _ _ (List.nodup_finRange _)
        · intro g _; simp only [Var.u.injEq, Wire.fan2C.injEq, reduceCtorEq, ↓reduceIte]; split_ifs <;> omega
        · intro g₁ _ g₂ _ h₁ h₂
          have hg1 : g₁ = g0 := by by_contra hne; simp only [Var.u.injEq, Wire.fan2C.injEq, reduceCtorEq, ↓reduceIte, hne] at h₁; split_ifs at h₁ <;> omega
          have hg2 : g₂ = g0 := by by_contra hne; simp only [Var.u.injEq, Wire.fan2C.injEq, reduceCtorEq, ↓reduceIte, hne] at h₂; split_ifs at h₂ <;> omega
          exact hg1.trans hg2.symm
      | gateOut g0 =>
        have h1 : ((List.finRange C.m).map (fun i => if Var.u (Wire.inp i) = Var.u (Wire.gateOut g0) then 1 else 0)).sum = 0 :=
          hsum_eq_zero _ _ (fun i _ => by simp)
        rw [h1, zero_add]
        apply hsum_le_one_of_unique _ _ (List.nodup_finRange _)
        · intro g _; simp only [Var.u.injEq, Wire.gateOut.injEq, reduceCtorEq, ↓reduceIte]; split_ifs <;> omega
        · intro g₁ _ g₂ _ h₁ h₂
          have hg1 : g₁ = g0 := by by_contra hne; simp only [Var.u.injEq, Wire.gateOut.injEq, reduceCtorEq, ↓reduceIte, hne] at h₁; split_ifs at h₁ <;> omega
          have hg2 : g₂ = g0 := by by_contra hne; simp only [Var.u.injEq, Wire.gateOut.injEq, reduceCtorEq, ↓reduceIte, hne] at h₂; split_ifs at h₂ <;> omega
          exact hg1.trans hg2.symm
    | t a =>
      have h1 : ((List.finRange C.m).map (fun i => if Var.u (Wire.inp i) = Var.t a then 1 else 0)).sum = 0 :=
        hsum_eq_zero _ _ (fun i _ => by simp)
      have h2 : ((List.finRange (C.n - C.m)).map (fun g =>
          (if Var.u (Wire.fan1R g) = Var.t a then 1 else 0) +
          (if Var.u (Wire.fan1C g) = Var.t a then 1 else 0) +
          (if Var.t (gateR1 C g) = Var.t a then 1 else 0) +
          (if Var.e (gateR1 C g) = Var.t a then 1 else 0) +
          (if Var.u (Wire.fan2R g) = Var.t a then 1 else 0) +
          (if Var.u (Wire.fan2C g) = Var.t a then 1 else 0) +
          (if Var.t (gateR2 C g) = Var.t a then 1 else 0) +
          (if Var.e (gateR2 C g) = Var.t a then 1 else 0) +
          (if Var.pad g = Var.t a then 1 else 0) +
          (if g.val + 1 < C.n - C.m then (if Var.u (Wire.gateOut g) = Var.t a then 1 else 0)
           else (if Var.z = Var.t a then 1 else 0) + (if Var.w = Var.t a then 1 else 0)) +
          (if Var.t (Wire.fan1C g) = Var.t a then 1 else 0) +
          (if Var.e (Wire.fan1C g) = Var.t a then 1 else 0) +
          (if Var.t (Wire.fan2C g) = Var.t a then 1 else 0) +
          (if Var.e (Wire.fan2C g) = Var.t a then 1 else 0))).sum =
          ((List.finRange (C.n - C.m)).flatMap (fun g => [gateR1 C g, gateR2 C g, Wire.fan1C g, Wire.fan2C g])).count a := by
        rw [hcount_flatMap]
        congr 1; apply List.map_congr_left
        intro g _
        simp only [List.count_cons, List.count_nil, beq_iff_eq, Var.t.injEq, reduceCtorEq, ↓reduceIte]
        by_cases hglt : g.val + 1 < C.n - C.m
        · rw [if_pos hglt]; omega
        · rw [if_neg hglt]; omega
      have h3 : ((List.finRange C.n).map (fun i =>
          (if Var.t (regState C (C.n - C.m) i) = Var.t a then 1 else 0) +
          (if Var.e (regState C (C.n - C.m) i) = Var.t a then 1 else 0))).sum =
          ((List.finRange C.n).map (fun i => regState C (C.n - C.m) i)).count a := by
        have hcm : ∀ (l : List (Fin C.n)),
            (l.map (fun i => regState C (C.n - C.m) i)).count a =
            (l.map (fun i => if regState C (C.n - C.m) i = a then 1 else 0)).sum := by
          intro l; induction l with
          | nil => simp
          | cons x xs ih => simp [List.count_cons, ih]; split_ifs <;> omega
        rw [hcm]
        congr 1; apply List.map_congr_left
        intro i _; simp only [Var.t.injEq, reduceCtorEq, ↓reduceIte, Nat.add_zero]
      rw [h1, zero_add, h2, h3]
      exact hcons_count a
    | e a =>
      have h1 : ((List.finRange C.m).map (fun i => if Var.u (Wire.inp i) = Var.e a then 1 else 0)).sum = 0 :=
        hsum_eq_zero _ _ (fun i _ => by simp)
      have h2 : ((List.finRange (C.n - C.m)).map (fun g =>
          (if Var.u (Wire.fan1R g) = Var.e a then 1 else 0) +
          (if Var.u (Wire.fan1C g) = Var.e a then 1 else 0) +
          (if Var.t (gateR1 C g) = Var.e a then 1 else 0) +
          (if Var.e (gateR1 C g) = Var.e a then 1 else 0) +
          (if Var.u (Wire.fan2R g) = Var.e a then 1 else 0) +
          (if Var.u (Wire.fan2C g) = Var.e a then 1 else 0) +
          (if Var.t (gateR2 C g) = Var.e a then 1 else 0) +
          (if Var.e (gateR2 C g) = Var.e a then 1 else 0) +
          (if Var.pad g = Var.e a then 1 else 0) +
          (if g.val + 1 < C.n - C.m then (if Var.u (Wire.gateOut g) = Var.e a then 1 else 0)
           else (if Var.z = Var.e a then 1 else 0) + (if Var.w = Var.e a then 1 else 0)) +
          (if Var.t (Wire.fan1C g) = Var.e a then 1 else 0) +
          (if Var.e (Wire.fan1C g) = Var.e a then 1 else 0) +
          (if Var.t (Wire.fan2C g) = Var.e a then 1 else 0) +
          (if Var.e (Wire.fan2C g) = Var.e a then 1 else 0))).sum =
          ((List.finRange (C.n - C.m)).flatMap (fun g => [gateR1 C g, gateR2 C g, Wire.fan1C g, Wire.fan2C g])).count a := by
        rw [hcount_flatMap]
        congr 1; apply List.map_congr_left
        intro g _
        simp only [List.count_cons, List.count_nil, beq_iff_eq, Var.e.injEq, reduceCtorEq, ↓reduceIte]
        by_cases hglt : g.val + 1 < C.n - C.m
        · rw [if_pos hglt]; omega
        · rw [if_neg hglt]; omega
      have h3 : ((List.finRange C.n).map (fun i =>
          (if Var.t (regState C (C.n - C.m) i) = Var.e a then 1 else 0) +
          (if Var.e (regState C (C.n - C.m) i) = Var.e a then 1 else 0))).sum =
          ((List.finRange C.n).map (fun i => regState C (C.n - C.m) i)).count a := by
        have hcm : ∀ (l : List (Fin C.n)),
            (l.map (fun i => regState C (C.n - C.m) i)).count a =
            (l.map (fun i => if regState C (C.n - C.m) i = a then 1 else 0)).sum := by
          intro l; induction l with
          | nil => simp
          | cons x xs ih => simp [List.count_cons, ih]; split_ifs <;> omega
        rw [hcm]
        congr 1; apply List.map_congr_left
        intro i _; simp only [Var.e.injEq, reduceCtorEq, ↓reduceIte, Nat.zero_add]
      rw [h1, zero_add, h2, h3]
      exact hcons_count a

/-! ## Section 4: Soundness (`IsSemiUnifiable → output = true`) -/

/-- **Soundness (`PROOF.md` §3):**
    If `(reduceCircuit C).1` and `(reduceCircuit C).2` are semi-unifiable, then `C.output = true`. -/
theorem reduceCircuit_sound (C : NandCircuit)
    (hSU : IsSemiUnifiable (reduceCircuit C).1 (reduceCircuit C).2) : C.output = true := by
  by_contra hout
  have hout0 : C.output = false := by cases h : C.output <;> simp_all
  rcases hSU with ⟨σ, ρ, hEq⟩
  unfold reduceCircuit at hEq
  by_cases hmn : C.m = C.n
  · simp only [hmn, ↓reduceIte, hout0, Bool.false_eq_true, ↓reduceIte] at hEq
    exact not_leadsTo_f_self σ ρ Var.z Var.w (leadsTo_of_eq hEq)
  · simp only [hmn, ↓reduceIte] at hEq
    have hall : ∀ p ∈ allPairs C, (p.1.subst σ).subst ρ = p.2.subst σ :=
      (rightComb_subst_iff σ ρ _ (allPairs C) (allPairs_ne_nil C)).mp hEq
    have hlead : ∀ p ∈ allPairs C, LeadsTo σ ρ p.1 p.2 :=
      fun p hp => leadsTo_of_eq (hall p hp)
    have hgate_mem : ∀ (g : Fin (C.n - C.m)) p, p ∈ gatePairs C g → p ∈ allPairs C := by
      intro g p hp
      simp only [allPairs, List.mem_append, List.mem_flatMap, List.mem_finRange, true_and]
      exact Or.inl (Or.inr ⟨g, hp⟩)
    have hterm_mem : ∀ (i : Fin C.n) p, p ∈ termPairs C i → p ∈ allPairs C := by
      intro i p hp
      simp only [allPairs, List.mem_append, List.mem_flatMap, List.mem_finRange, true_and]
      exact Or.inr ⟨i, hp⟩
    have hinp_mem : ∀ (i : Fin C.m), inputPair C i ∈ allPairs C := by
      intro i
      simp only [allPairs, List.mem_append, List.mem_map, List.mem_finRange, true_and]
      exact Or.inl (Or.inl ⟨i, rfl⟩)
    let tgt (a : Wire C.m C.n) : Term (Var C.m C.n) :=
      Term.var (if wireVal C a then Var.t a else Var.e a)
    -- Induction on gate step `s ≤ C.n - C.m`: every active register `a = regState C s i` (`i < m + s`)
    -- satisfies `u_a ⇝ tgt a` (except at the final step `s = n - m`, `i = n - 1` where `f(z, w) ⇝ tgt x*`).
    have hInv : ∀ (s : ℕ) (hs : s ≤ C.n - C.m) (i : Fin C.n) (hi : i.val < C.m + s),
        (i.val + 1 < C.n → LeadsTo σ ρ (Term.var (Var.u (regState C s i))) (tgt (regState C s i))) ∧
        (i.val + 1 = C.n →
          LeadsTo σ ρ (Term.f (Term.var Var.z) (Term.var Var.w)) (tgt (regState C s i))) := by
      intro s
      induction s with
      | zero =>
        intro _ i hi
        have him : i.val < C.m := by omega
        have hi_lt_n : i.val + 1 < C.n := by have := C.hmn; omega
        refine ⟨fun _ => ?_, fun h => by omega⟩
        have hreg : regState C 0 i = Wire.inp ⟨i.val, him⟩ := by simp [regState, him]
        rw [hreg]
        exact hlead (inputPair C ⟨i.val, him⟩) (hinp_mem ⟨i.val, him⟩)
      | succ s ih =>
        intro hs1 i hi
        have hs_lt : s < C.n - C.m := by omega
        let g : Fin (C.n - C.m) := ⟨s, hs_lt⟩
        have hGP : ∀ p ∈ gatePairs C g, LeadsTo σ ρ p.1 p.2 :=
          fun p hp => hlead p (hgate_mem g p hp)
        -- Step 2a: `r1 := gateR1 C g` satisfies `u_{r1} ⇝ tgt r1`, yielding `u_{r1'} ⇝ tgt r1'` and `u_{c1} ⇝ tgt c1`
        have hr1_lead : LeadsTo σ ρ (Term.var (Var.u (gateR1 C g))) (tgt (gateR1 C g)) :=
          (ih (by omega) ⟨(C.leftIn g).val, by have := (C.leftIn g).isLt; omega⟩
            (by exact (C.leftIn g).isLt)).1 (by dsimp; have := (C.leftIn g).isLt; have := g.isLt; have := C.hmn; omega)
        have h2a_f : LeadsTo σ ρ (Term.f (Term.var (Var.u (Wire.fan1R g))) (Term.var (Var.u (Wire.fan1C g))))
            (Term.var (Var.u (gateR1 C g))) :=
          hGP (Term.f (Term.var (Var.u (Wire.fan1R g))) (Term.var (Var.u (Wire.fan1C g))),
               Term.var (Var.u (gateR1 C g))) (by unfold gatePairs; simp)
        have h2a_t : LeadsTo σ ρ (Term.var (Var.t (gateR1 C g)))
            (Term.f (Term.var (Var.t (Wire.fan1R g))) (Term.var (Var.t (Wire.fan1C g)))) :=
          hGP (Term.var (Var.t (gateR1 C g)),
               Term.f (Term.var (Var.t (Wire.fan1R g))) (Term.var (Var.t (Wire.fan1C g))))
              (by unfold gatePairs; simp)
        have h2a_e : LeadsTo σ ρ (Term.var (Var.e (gateR1 C g)))
            (Term.f (Term.var (Var.e (Wire.fan1R g))) (Term.var (Var.e (Wire.fan1C g)))) :=
          hGP (Term.var (Var.e (gateR1 C g)),
               Term.f (Term.var (Var.e (Wire.fan1R g))) (Term.var (Var.e (Wire.fan1C g))))
              (by unfold gatePairs; simp)
        have hfan1 : LeadsTo σ ρ (Term.var (Var.u (Wire.fan1R g))) (tgt (Wire.fan1R g)) ∧
            LeadsTo σ ρ (Term.var (Var.u (Wire.fan1C g))) (tgt (Wire.fan1C g)) := by
          have hv1 : wireVal C (gateR1 C g) = wireVal C (Wire.fan1R g) := wireVal_gateR1 C g
          have hv1c : wireVal C (Wire.fan1C g) = wireVal C (Wire.fan1R g) := rfl
          cases hv : wireVal C (Wire.fan1R g)
          · have hch := leadsTo_trans (leadsTo_trans h2a_f (by simpa [tgt, hv1, hv] using hr1_lead)) h2a_e
            exact ⟨by simpa [tgt, hv] using leadsTo_f_left hch,
                   by simpa [tgt, hv1c, hv] using leadsTo_f_right hch⟩
          · have hch := leadsTo_trans (leadsTo_trans h2a_f (by simpa [tgt, hv1, hv] using hr1_lead)) h2a_t
            exact ⟨by simpa [tgt, hv] using leadsTo_f_left hch,
                   by simpa [tgt, hv1c, hv] using leadsTo_f_right hch⟩
        -- Step 2b: `r2 := gateR2 C g` satisfies `u_{r2} ⇝ tgt r2`, yielding `u_{r2'} ⇝ tgt r2'` and `u_{c2} ⇝ tgt c2`
        have hr2_lead : LeadsTo σ ρ (Term.var (Var.u (gateR2 C g))) (tgt (gateR2 C g)) := by
          unfold gateR2
          split_ifs
          · exact hfan1.1
          · exact (ih (by omega) ⟨(C.rightIn g).val, by have := (C.rightIn g).isLt; omega⟩
              (by exact (C.rightIn g).isLt)).1 (by dsimp; have := (C.rightIn g).isLt; have := g.isLt; have := C.hmn; omega)
        have h2b_f : LeadsTo σ ρ (Term.f (Term.var (Var.u (Wire.fan2R g))) (Term.var (Var.u (Wire.fan2C g))))
            (Term.var (Var.u (gateR2 C g))) :=
          hGP (Term.f (Term.var (Var.u (Wire.fan2R g))) (Term.var (Var.u (Wire.fan2C g))),
               Term.var (Var.u (gateR2 C g))) (by unfold gatePairs; simp)
        have h2b_t : LeadsTo σ ρ (Term.var (Var.t (gateR2 C g)))
            (Term.f (Term.var (Var.t (Wire.fan2R g))) (Term.var (Var.t (Wire.fan2C g)))) :=
          hGP (Term.var (Var.t (gateR2 C g)),
               Term.f (Term.var (Var.t (Wire.fan2R g))) (Term.var (Var.t (Wire.fan2C g))))
              (by unfold gatePairs; simp)
        have h2b_e : LeadsTo σ ρ (Term.var (Var.e (gateR2 C g)))
            (Term.f (Term.var (Var.e (Wire.fan2R g))) (Term.var (Var.e (Wire.fan2C g)))) :=
          hGP (Term.var (Var.e (gateR2 C g)),
               Term.f (Term.var (Var.e (Wire.fan2R g))) (Term.var (Var.e (Wire.fan2C g))))
              (by unfold gatePairs; simp)
        have hfan2 : LeadsTo σ ρ (Term.var (Var.u (Wire.fan2R g))) (tgt (Wire.fan2R g)) ∧
            LeadsTo σ ρ (Term.var (Var.u (Wire.fan2C g))) (tgt (Wire.fan2C g)) := by
          have hv2 : wireVal C (gateR2 C g) = wireVal C (Wire.fan2R g) := wireVal_gateR2 C g
          have hv2c : wireVal C (Wire.fan2C g) = wireVal C (Wire.fan2R g) := rfl
          cases hv : wireVal C (Wire.fan2R g)
          · have hch := leadsTo_trans (leadsTo_trans h2b_f (by simpa [tgt, hv2, hv] using hr2_lead)) h2b_e
            exact ⟨by simpa [tgt, hv] using leadsTo_f_left hch,
                   by simpa [tgt, hv2c, hv] using leadsTo_f_right hch⟩
          · have hch := leadsTo_trans (leadsTo_trans h2b_f (by simpa [tgt, hv2, hv] using hr2_lead)) h2b_t
            exact ⟨by simpa [tgt, hv] using leadsTo_f_left hch,
                   by simpa [tgt, hv2c, hv] using leadsTo_f_right hch⟩
        -- Step 2c: `NAND(c1, c2) -> x`
        let α : Term (Var C.m C.n) :=
          if g.val + 1 < C.n - C.m then Term.var (Var.u (Wire.gateOut g))
          else Term.f (Term.var Var.z) (Term.var Var.w)
        have h2c_0 : LeadsTo σ ρ (Term.f (Term.var (Var.pad g)) α) (Term.var (Var.u (Wire.fan1C g))) :=
          hGP (Term.f (Term.var (Var.pad g)) α, Term.var (Var.u (Wire.fan1C g)))
              (by unfold gatePairs; simp [α])
        have h2c_1 : LeadsTo σ ρ (Term.var (Var.t (Wire.fan1C g)))
            (Term.f (Term.var Var.z) (Term.var (Var.u (Wire.fan2C g)))) :=
          hGP (Term.var (Var.t (Wire.fan1C g)),
               Term.f (Term.var Var.z) (Term.var (Var.u (Wire.fan2C g))))
              (by unfold gatePairs; simp)
        have h2c_2 : LeadsTo σ ρ (Term.var (Var.e (Wire.fan1C g)))
            (Term.f (Term.var Var.z) (Term.var (Var.t (Wire.gateOut g)))) :=
          hGP (Term.var (Var.e (Wire.fan1C g)),
               Term.f (Term.var Var.z) (Term.var (Var.t (Wire.gateOut g))))
              (by unfold gatePairs; simp)
        have h2c_3 : LeadsTo σ ρ (Term.var (Var.t (Wire.fan2C g))) (Term.var (Var.e (Wire.gateOut g))) :=
          hGP (Term.var (Var.t (Wire.fan2C g)), Term.var (Var.e (Wire.gateOut g)))
              (by unfold gatePairs; simp)
        have h2c_4 : LeadsTo σ ρ (Term.var (Var.e (Wire.fan2C g))) (Term.var (Var.t (Wire.gateOut g))) :=
          hGP (Term.var (Var.e (Wire.fan2C g)), Term.var (Var.t (Wire.gateOut g)))
              (by unfold gatePairs; simp)
        have hgateOut : LeadsTo σ ρ α (tgt (Wire.gateOut g)) := by
          have hvx : wireVal C (Wire.gateOut g) =
              !(wireVal C (Wire.fan1C g) && wireVal C (Wire.fan2C g)) := C.evalAt_gate g
          cases h1 : wireVal C (Wire.fan1C g)
          · have hch := leadsTo_trans (leadsTo_trans h2c_0 (by simpa [tgt, h1] using hfan1.2)) h2c_2
            simpa [tgt, hvx, h1] using leadsTo_f_right hch
          · have hch1 := leadsTo_trans (leadsTo_trans h2c_0 (by simpa [tgt, h1] using hfan1.2)) h2c_1
            have hα_c2 : LeadsTo σ ρ α (Term.var (Var.u (Wire.fan2C g))) := leadsTo_f_right hch1
            cases h2 : wireVal C (Wire.fan2C g)
            · have hch2 := leadsTo_trans (leadsTo_trans hα_c2 (by simpa [tgt, h2] using hfan2.2)) h2c_4
              simpa [tgt, hvx, h1, h2] using hch2
            · have hch2 := leadsTo_trans (leadsTo_trans hα_c2 (by simpa [tgt, h2] using hfan2.2)) h2c_3
              simpa [tgt, hvx, h1, h2] using hch2
        -- Now dispatch on `regState C (s + 1) i`
        let jIdx : Fin C.n := ⟨(C.leftIn g).val, by have := (C.leftIn g).isLt; omega⟩
        let kIdx : Fin C.n := ⟨(C.rightIn g).val, by have := (C.rightIn g).isLt; omega⟩
        let outIdx : Fin C.n := ⟨C.m + s, by omega⟩
        simp only [regState, hs_lt, ↓reduceDIte]
        split_ifs with c1 c2 c3
        · subst c1
          constructor
          · intro hlt
            have hlt' : g.val + 1 < C.n - C.m := by dsimp [g, outIdx] at hlt ⊢; omega
            simpa [α, hlt'] using hgateOut
          · intro heq
            have hnot : ¬ (g.val + 1 < C.n - C.m) := by dsimp [g, outIdx] at heq ⊢; omega
            simpa [α, hnot] using hgateOut
        · subst c2
          exact ⟨fun _ => hfan2.1, fun heq => by have := (C.rightIn g).isLt; dsimp [kIdx] at heq; omega⟩
        · subst c3
          exact ⟨fun _ => hfan1.1, fun heq => by have := (C.leftIn g).isLt; dsimp [jIdx] at heq; omega⟩
        · have hi' : i.val < C.m + s := by have : i.val ≠ C.m + s := fun h => c1 (Fin.ext h); omega
          exact ih (by omega) i hi'
    -- Apply invariant at the final register `i = ⟨n - 1, _⟩`:
    let lastI : Fin C.n := ⟨C.n - 1, by have := C.hm; have := C.hmn; omega⟩
    have hlast_lead := (hInv (C.n - C.m) le_rfl lastI (by have := C.hm; have := C.hmn; dsimp [lastI]; omega)).2
      (by have := C.hm; have := C.hmn; dsimp [lastI]; omega)
    have hlast_val : wireVal C (regState C (C.n - C.m) lastI) = false := by
      rw [wireVal_regState C (C.n - C.m) le_rfl lastI (by have := C.hm; have := C.hmn; dsimp [lastI]; omega)]
      exact hout0
    have hfz_e : LeadsTo σ ρ (Term.f (Term.var Var.z) (Term.var Var.w))
        (Term.var (Var.e (regState C (C.n - C.m) lastI))) := by
      simpa [tgt, hlast_val] using hlast_lead
    have he_z : LeadsTo σ ρ (Term.var (Var.e (regState C (C.n - C.m) lastI))) (Term.var Var.z) := by
      have hmem : (Term.var (Var.e (regState C (C.n - C.m) lastI)), Term.var Var.z) ∈ termPairs C lastI := by
        unfold termPairs
        rw [if_neg (by dsimp [lastI]; have := C.hm; have := C.hmn; omega)]
        simp
      exact hlead _ (hterm_mem lastI _ hmem)
    exact not_leadsTo_f_self σ ρ Var.z Var.w (leadsTo_trans hfz_e he_z)

/-! ## Section 5: Completeness (`output = true → Explicit Semi-Unifier (σ, ρ = {w ↦ z})`) -/

/-- Reverse-order environment assigning `(σ(u_a), σ(t_a), σ(e_a))` to every wire `a` as finite
    terms over `{f, z}` (containing NO occurrence of `w` or any `pad g`). -/
abbrev WireEnv (m n : ℕ) := Wire m n → Term (Var m n) × Term (Var m n) × Term (Var m n)

def setWire {m n : ℕ} (env : WireEnv m n) (a : Wire m n)
    (ut : Term (Var m n) × Term (Var m n) × Term (Var m n)) : WireEnv m n :=
  fun b => if b = a then ut else env b

/-- Reverse-order assignment fold: `buildEnv C r` processes gates from `C.n - C.m - 1` down to `r`. -/
def buildEnv (C : NandCircuit) : ℕ → WireEnv C.m C.n
  | s =>
    let fzz := Term.f (Term.var Var.z) (Term.var Var.z)
    if hs : s < C.n - C.m then
      let envNext := buildEnv C (s + 1)
      let g : Fin (C.n - C.m) := ⟨s, hs⟩
      let x := Wire.gateOut g
      let c1 := Wire.fan1C g
      let c2 := Wire.fan2C g
      let r1' := Wire.fan1R g
      let r2' := Wire.fan2R g
      let r1 := gateR1 C g
      let r2 := gateR2 C g
      let tx := (envNext x).2.1
      let ex := (envNext x).2.2
      let tc2 := ex
      let ec2 := tx
      let uc2 := if wireVal C c2 then tc2 else ec2
      let tc1 := Term.f (Term.var Var.z) uc2
      let ec1 := Term.f (Term.var Var.z) tx
      let uc1 := if wireVal C c1 then tc1 else ec1
      let env1 := setWire (setWire envNext c2 (uc2, tc2, ec2)) c1 (uc1, tc1, ec1)
      let tr2 := Term.f (env1 r2').2.1 tc2
      let er2 := Term.f (env1 r2').2.2 ec2
      let ur2 := if wireVal C r2 then tr2 else er2
      let env2 := setWire env1 r2 (ur2, tr2, er2)
      let tr1 := Term.f (env2 r1').2.1 tc1
      let er1 := Term.f (env2 r1').2.2 ec1
      let ur1 := if wireVal C r1 then tr1 else er1
      setWire env2 r1 (ur1, tr1, er1)
    else
      -- Base Step 3 (`s = C.n - C.m`)
      fun a =>
        if a = regState C (C.n - C.m) ⟨C.n - 1, by have := C.hm; have := C.hmn; omega⟩ then
          (fzz, fzz, Term.var Var.z)
        else
          (fzz, fzz, fzz)
termination_by s => C.n - C.m - s
decreasing_by omega

/-- Every term produced by `buildEnv` uses ONLY variable `Var.z` (never `Var.w`)! -/
lemma buildEnv_only_z (C : NandCircuit) (s : ℕ) (a : Wire C.m C.n) :
    (∀ v ∈ (buildEnv C s a).1.vars, v = Var.z) ∧
    (∀ v ∈ (buildEnv C s a).2.1.vars, v = Var.z) ∧
    (∀ v ∈ (buildEnv C s a).2.2.vars, v = Var.z) := by
  induction hn : C.n - C.m - s generalizing s a with
  | zero =>
    have hnot : ¬ (s < C.n - C.m) := by omega
    rw [buildEnv, dif_neg hnot]
    split_ifs <;> simp [Term.vars]
  | succ d ih =>
    have hs : s < C.n - C.m := by omega
    rw [buildEnv, dif_pos hs]
    have hnext := fun b => ih (s + 1) b (by omega)
    have hset : ∀ (env : WireEnv C.m C.n) (b : Wire C.m C.n) (val : Term (Var C.m C.n) × Term (Var C.m C.n) × Term (Var C.m C.n)),
        (∀ c, (∀ v ∈ (env c).1.vars, v = Var.z) ∧ (∀ v ∈ (env c).2.1.vars, v = Var.z) ∧ (∀ v ∈ (env c).2.2.vars, v = Var.z)) →
        ((∀ v ∈ val.1.vars, v = Var.z) ∧ (∀ v ∈ val.2.1.vars, v = Var.z) ∧ (∀ v ∈ val.2.2.vars, v = Var.z)) →
        ∀ c, (∀ v ∈ (setWire env b val c).1.vars, v = Var.z) ∧
             (∀ v ∈ (setWire env b val c).2.1.vars, v = Var.z) ∧
             (∀ v ∈ (setWire env b val c).2.2.vars, v = Var.z) := by
      intro env b val henv hval c
      unfold setWire; split_ifs; exact hval; exact henv c
    have hite : ∀ (cond : Bool) (t₁ t₂ : Term (Var C.m C.n)),
        (∀ v ∈ t₁.vars, v = Var.z) → (∀ v ∈ t₂.vars, v = Var.z) →
        ∀ v ∈ (if cond then t₁ else t₂).vars, v = Var.z := by
      intro cond t₁ t₂ h₁ h₂ v hv; split_ifs at hv; exact h₁ v hv; exact h₂ v hv
    have hf : ∀ (t₁ t₂ : Term (Var C.m C.n)),
        (∀ v ∈ t₁.vars, v = Var.z) → (∀ v ∈ t₂.vars, v = Var.z) →
        ∀ v ∈ (Term.f t₁ t₂).vars, v = Var.z := by
      intro t₁ t₂ h₁ h₂ v hv
      simp only [Term.vars, List.mem_append] at hv
      rcases hv with hv | hv; exact h₁ v hv; exact h₂ v hv
    have hz : ∀ v ∈ (Term.var (Var.z : Var C.m C.n)).vars, v = Var.z := by simp [Term.vars]
    let g : Fin (C.n - C.m) := ⟨s, hs⟩
    let envNext := buildEnv C (s + 1)
    let tx := (envNext (Wire.gateOut g)).2.1
    let ex := (envNext (Wire.gateOut g)).2.2
    have htx : ∀ v ∈ tx.vars, v = Var.z := (hnext (Wire.gateOut g)).2.1
    have hex : ∀ v ∈ ex.vars, v = Var.z := (hnext (Wire.gateOut g)).2.2
    let uc2 := if wireVal C (Wire.fan2C g) then ex else tx
    have huc2 : ∀ v ∈ uc2.vars, v = Var.z := hite _ _ _ hex htx
    let tc1 := Term.f (Term.var Var.z) uc2
    let ec1 := Term.f (Term.var Var.z) tx
    let uc1 := if wireVal C (Wire.fan1C g) then tc1 else ec1
    have htc1 : ∀ v ∈ tc1.vars, v = Var.z := hf _ _ hz huc2
    have hec1 : ∀ v ∈ ec1.vars, v = Var.z := hf _ _ hz htx
    have huc1 : ∀ v ∈ uc1.vars, v = Var.z := hite _ _ _ htc1 hec1
    let env0 := setWire envNext (Wire.fan2C g) (uc2, ex, tx)
    have h0 : ∀ c, _ := hset envNext (Wire.fan2C g) (uc2, ex, tx) hnext ⟨huc2, hex, htx⟩
    let env1 := setWire env0 (Wire.fan1C g) (uc1, tc1, ec1)
    have h1 : ∀ c, _ := hset env0 (Wire.fan1C g) (uc1, tc1, ec1) h0 ⟨huc1, htc1, hec1⟩
    let tr2 := Term.f (env1 (Wire.fan2R g)).2.1 ex
    let er2 := Term.f (env1 (Wire.fan2R g)).2.2 tx
    let ur2 := if wireVal C (gateR2 C g) then tr2 else er2
    have htr2 : ∀ v ∈ tr2.vars, v = Var.z := hf _ _ (h1 (Wire.fan2R g)).2.1 hex
    have her2 : ∀ v ∈ er2.vars, v = Var.z := hf _ _ (h1 (Wire.fan2R g)).2.2 htx
    have hur2 : ∀ v ∈ ur2.vars, v = Var.z := hite _ _ _ htr2 her2
    let env2 := setWire env1 (gateR2 C g) (ur2, tr2, er2)
    have h2 : ∀ c, _ := hset env1 (gateR2 C g) (ur2, tr2, er2) h1 ⟨hur2, htr2, her2⟩
    let tr1 := Term.f (env2 (Wire.fan1R g)).2.1 tc1
    let er1 := Term.f (env2 (Wire.fan1R g)).2.2 ec1
    let ur1 := if wireVal C (gateR1 C g) then tr1 else er1
    have htr1 : ∀ v ∈ tr1.vars, v = Var.z := hf _ _ (h2 (Wire.fan1R g)).2.1 htc1
    have her1 : ∀ v ∈ er1.vars, v = Var.z := hf _ _ (h2 (Wire.fan1R g)).2.2 hec1
    have hur1 : ∀ v ∈ ur1.vars, v = Var.z := hite _ _ _ htr1 her1
    exact hset env2 (gateR1 C g) (ur1, tr1, er1) h2 ⟨hur1, htr1, her1⟩ a

/-- Key stability lemma: `buildEnv C r` agrees with `buildEnv C s` (`r ≤ s`) on every wire `a`
    that is NOT consumed at any gate `g` with `r ≤ g.val < s`! -/
lemma buildEnv_eq_of_not_consumed (C : NandCircuit) (r s : ℕ) (hrs : r ≤ s) (hs : s ≤ C.n - C.m)
    (a : Wire C.m C.n)
    (hnot : ∀ g : Fin (C.n - C.m), r ≤ g.val → g.val < s →
      a ≠ gateR1 C g ∧ a ≠ gateR2 C g ∧ a ≠ Wire.fan1C g ∧ a ≠ Wire.fan2C g) :
    buildEnv C r a = buildEnv C s a := by
  induction hdiff : s - r generalizing r with
  | zero =>
    have : r = s := by omega
    subst this; rfl
  | succ d ih =>
    have hr_lt : r < C.n - C.m := by omega
    have h1 := hnot ⟨r, hr_lt⟩ le_rfl (by dsimp; omega)
    rw [buildEnv, dif_pos hr_lt]
    dsimp only [setWire]
    rw [if_neg h1.1, if_neg h1.2.1, if_neg h1.2.2.1, if_neg h1.2.2.2]
    exact ih (r + 1) (by omega) (fun g h1' h2' => hnot g (by omega) h2') (by omega)

/-- Every wire `a` (except `x*` when `m < n`) satisfies `u_a = if wireVal C a then t_a else e_a`
    under `buildEnv C 0`! -/
lemma buildEnv_u_invariant (C : NandCircuit) (s : ℕ) (hs : s ≤ C.n - C.m) (a : Wire C.m C.n)
    (hne_xstar : a ≠ regState C (C.n - C.m) ⟨C.n - 1, by have := C.hm; have := C.hmn; omega⟩) :
    (buildEnv C s a).1 = if wireVal C a then (buildEnv C s a).2.1 else (buildEnv C s a).2.2 := by
  induction hn : C.n - C.m - s generalizing s a with
  | zero =>
    have hnot : ¬ (s < C.n - C.m) := by omega
    rw [buildEnv, dif_neg hnot]
    simp [hne_xstar]
  | succ d ih =>
    have hlt : s < C.n - C.m := by omega
    rw [buildEnv, dif_pos hlt]
    dsimp only [setWire]
    by_cases c1 : a = gateR1 C ⟨s, hlt⟩
    · rw [if_pos c1, c1]
    · rw [if_neg c1]
      by_cases c2 : a = gateR2 C ⟨s, hlt⟩
      · rw [if_pos c2, c2]
      · rw [if_neg c2]
        by_cases c3 : a = Wire.fan1C ⟨s, hlt⟩
        · rw [if_pos c3, c3]
        · rw [if_neg c3]
          by_cases c4 : a = Wire.fan2C ⟨s, hlt⟩
          · rw [if_pos c4, c4]
          · rw [if_neg c4]
            exact ih (s + 1) (by omega) a hne_xstar (by omega)

/-- **Completeness (`PROOF.md` §3):**
    If `C.output = true`, then `(reduceCircuit C).1` and `(reduceCircuit C).2` are semi-unifiable
    (with single-binding `ρ = {w ↦ z}`). -/
theorem reduceCircuit_complete (C : NandCircuit) (hout : C.output = true) :
    IsSemiUnifiable (reduceCircuit C).1 (reduceCircuit C).2 := by
  let ρ : Var C.m C.n → Term (Var C.m C.n) := fun v =>
    if v = Var.w then Term.var Var.z else Term.var v
  unfold reduceCircuit
  by_cases hmn : C.m = C.n
  · simp only [hmn, ↓reduceIte, hout]
    exact ⟨Term.var, ρ, by simp [Term.subst, ρ]⟩
  · simp only [hmn, ↓reduceIte]
    have hmn_lt : C.m < C.n := by have := C.hmn; omega
    let env := buildEnv C 0
    let σ : Var C.m C.n → Term (Var C.m C.n) := fun
      | Var.z => Term.var Var.z
      | Var.w => Term.var Var.w
      | Var.pad _ => Term.var Var.z
      | Var.u a => (env a).1
      | Var.t a => (env a).2.1
      | Var.e a => (env a).2.2
    have hρ_fix_z : ∀ t : Term (Var C.m C.n), (∀ v ∈ t.vars, v = Var.z) → t.subst ρ = t := by
      intro t ht
      apply Term.subst_eq_self_of_vars
      intro v hv
      have := ht v hv; subst this; simp [ρ]
    have hρ_u : ∀ a, (env a).1.subst ρ = (env a).1 := fun a =>
      hρ_fix_z (env a).1 (buildEnv_only_z C 0 a).1
    have hρ_t : ∀ a, (env a).2.1.subst ρ = (env a).2.1 := fun a =>
      hρ_fix_z (env a).2.1 (buildEnv_only_z C 0 a).2.1
    have hρ_e : ∀ a, (env a).2.2.subst ρ = (env a).2.2 := fun a =>
      hρ_fix_z (env a).2.2 (buildEnv_only_z C 0 a).2.2
    have hρ_z : ρ Var.z = Term.var Var.z := by simp [ρ]
    have hρ_w : ρ Var.w = Term.var Var.z := by simp [ρ]
    refine ⟨σ, ρ, (rightComb_subst_iff σ ρ _ (allPairs C) (allPairs_ne_nil C)).mpr ?_⟩
    have hnodup := consumed_wires_nodup C
    let xStar := regState C (C.n - C.m) ⟨C.n - 1, by have := C.hm; omega⟩
    have hxStar_eq : xStar = Wire.gateOut ⟨C.n - C.m - 1, by omega⟩ := by
      have hsub : C.n - C.m = (C.n - C.m - 1) + 1 := by omega
      dsimp only [xStar]
      conv_lhs => rw [hsub]
      simp only [regState, show C.n - C.m - 1 < C.n - C.m by omega, ↓reduceDIte]
      have hidx : (⟨C.n - 1, by have := C.hm; omega⟩ : Fin C.n) =
          ⟨C.m + (C.n - C.m - 1), by omega⟩ := by apply Fin.ext; dsimp; omega
      simp [hidx]
    have henv_at_gate : ∀ (g : Fin (C.n - C.m)) (a : Wire C.m C.n),
        (a ∈ [gateR1 C g, gateR2 C g, Wire.fan1C g, Wire.fan2C g] ∨
         a = Wire.fan1R g ∨ a = Wire.fan2R g ∨ a = Wire.gateOut g) →
        env a = buildEnv C g.val a := by
      intro g a ha
      apply buildEnv_eq_of_not_consumed C 0 g.val (Nat.zero_le _) (by omega) a
      intro g' _ hlt
      have hbirth_g' : wireBirth (gateR1 C g') ≤ g'.val ∧ wireBirth (gateR2 C g') ≤ g'.val + 1 := by
        constructor
        · exact (regState_props C g'.val (by omega)).1 (C.finLeftIn g') (C.leftIn g').isLt
        · unfold gateR2; split_ifs
          · simp [wireBirth]
          · exact Nat.le_succ_of_le ((regState_props C g'.val (by omega)).1 (C.finRightIn g') (C.rightIn g').isLt)
      rcases ha with ha_mem | rfl | rfl | rfl
      · have hdisj : ∀ b ∈ [gateR1 C g', gateR2 C g', Wire.fan1C g', Wire.fan2C g'], a ≠ b := by
          intro b hb hEq
          subst hEq
          have hnodup_gates : ((List.finRange (C.n - C.m)).flatMap
              (fun g => [gateR1 C g, gateR2 C g, Wire.fan1C g, Wire.fan2C g])).Nodup :=
            (List.nodup_append.mp hnodup).1
          have hpw := (List.nodup_flatMap.mp hnodup_gates).2
          rw [List.pairwise_iff_getElem] at hpw
          have hcontra := hpw g'.val g.val (by simp) (by simp) hlt
          exact hcontra (by simpa using hb) (by simpa using ha_mem)
        exact ⟨hdisj _ (by simp), hdisj _ (by simp), hdisj _ (by simp), hdisj _ (by simp)⟩
      · refine ⟨fun h => by rw [← h] at hbirth_g'; simp [wireBirth] at hbirth_g'; omega,
                fun h => by rw [← h] at hbirth_g'; simp [wireBirth] at hbirth_g'; omega,
                (fun h => nomatch h), (fun h => nomatch h)⟩
      · refine ⟨fun h => by rw [← h] at hbirth_g'; simp [wireBirth] at hbirth_g'; omega,
                fun h => by rw [← h] at hbirth_g'; simp [wireBirth] at hbirth_g'; omega,
                (fun h => nomatch h), (fun h => nomatch h)⟩
      · refine ⟨fun h => by rw [← h] at hbirth_g'; simp [wireBirth] at hbirth_g'; omega,
                fun h => by rw [← h] at hbirth_g'; simp [wireBirth] at hbirth_g'; omega,
                (fun h => nomatch h), (fun h => nomatch h)⟩
    have henv_at_term : ∀ (i : Fin C.n),
        env (regState C (C.n - C.m) i) = buildEnv C (C.n - C.m) (regState C (C.n - C.m) i) := by
      intro i
      apply buildEnv_eq_of_not_consumed C 0 (C.n - C.m) (Nat.zero_le _) le_rfl
      intro g _ _
      have hhi : i.val < C.m + (C.n - C.m) := by have := i.isLt; omega
      have hsep := regState_ne_consumed C g (C.n - C.m) g.isLt le_rfl i hhi
      have hnoC := (regState_props C (C.n - C.m) le_rfl).2.1 i hhi
      exact ⟨hsep.1, hsep.2, hnoC.1 g, hnoC.2 g⟩

    intro p hp
    simp only [allPairs, List.mem_append, List.mem_map, List.mem_flatMap, List.mem_finRange,
               true_and] at hp
    rcases hp with (⟨i, rfl⟩ | ⟨g, hg⟩) | ⟨i, hi⟩
    · -- Step 1: Input pair `(u_{a_i}, t_{a_i}/e_{a_i})`
      unfold inputPair
      have hne_x : Wire.inp i ≠ xStar := by rw [hxStar_eq]; exact fun h => nomatch h
      have hu : (env (Wire.inp i)).1 =
          if wireVal C (Wire.inp i) then (env (Wire.inp i)).2.1 else (env (Wire.inp i)).2.2 :=
        buildEnv_u_invariant C 0 (Nat.zero_le _) (Wire.inp i) hne_x
      change ((env (Wire.inp i)).1).subst ρ = (Term.var (if C.inVal i then Var.t (Wire.inp i) else Var.e (Wire.inp i))).subst σ
      rw [hρ_u (Wire.inp i), hu]
      cases hv : C.inVal i <;> simp [Term.subst, σ, wireVal, hv]
    · -- Step 2: Gate `g` (all 11 pairs!)
      have hr1_ne_r2 : gateR1 C g ≠ gateR2 C g := by
        unfold gateR2; split_ifs with hjk
        · intro h
          have hb := (regState_props C g.val (by omega)).1 (C.finLeftIn g) (C.leftIn g).isLt
          change wireBirth (gateR1 C g) ≤ g.val at hb
          rw [h] at hb; simp [wireBirth] at hb
        · intro h
          have heq := (regState_props C g.val (by omega)).2.2 (C.finLeftIn g) (C.finRightIn g)
            (C.leftIn g).isLt (C.rightIn g).isLt h
          exact hjk (congrArg Fin.val heq).symm
      have hnoC_g : gateR1 C g ≠ Wire.fan1C g ∧ gateR1 C g ≠ Wire.fan2C g ∧
          gateR2 C g ≠ Wire.fan1C g ∧ gateR2 C g ≠ Wire.fan2C g := by
        have h1 := (regState_props C g.val (by omega)).2.1 (C.finLeftIn g) (C.leftIn g).isLt
        refine ⟨h1.1 g, h1.2 g, ?_, ?_⟩
        · unfold gateR2; split_ifs
          · exact fun h => nomatch h
          · exact ((regState_props C g.val (by omega)).2.1 (C.finRightIn g) (C.rightIn g).isLt).1 g
        · unfold gateR2; split_ifs
          · exact fun h => nomatch h
          · exact ((regState_props C g.val (by omega)).2.1 (C.finRightIn g) (C.rightIn g).isLt).2 g
      have hfresh_r1' : Wire.fan1R g ≠ gateR1 C g ∧ Wire.fan1R g ≠ Wire.fan1C g ∧
          Wire.fan1R g ≠ Wire.fan2C g := by
        refine ⟨?_, (fun h => nomatch h), (fun h => nomatch h)⟩
        intro h
        have hb := (regState_props C g.val (by omega)).1 (C.finLeftIn g) (C.leftIn g).isLt
        change wireBirth (gateR1 C g) ≤ g.val at hb
        rw [← h] at hb; simp [wireBirth] at hb
      have hfresh_r2' : Wire.fan2R g ≠ gateR1 C g ∧ Wire.fan2R g ≠ gateR2 C g ∧
          Wire.fan2R g ≠ Wire.fan1C g ∧ Wire.fan2R g ≠ Wire.fan2C g := by
        refine ⟨?_, ?_, (fun h => nomatch h), (fun h => nomatch h)⟩
        · intro h
          have hb := (regState_props C g.val (by omega)).1 (C.finLeftIn g) (C.leftIn g).isLt
          change wireBirth (gateR1 C g) ≤ g.val at hb
          rw [← h] at hb; simp [wireBirth] at hb
        · unfold gateR2; split_ifs
          · exact fun h => nomatch h
          · intro h
            have hb := (regState_props C g.val (by omega)).1 (C.finRightIn g) (C.rightIn g).isLt
            change wireBirth (regState C g.val ⟨(C.rightIn g).val, _⟩) ≤ g.val at hb
            rw [← h] at hb; simp [wireBirth] at hb
      have hfresh_x : Wire.gateOut g ≠ gateR1 C g ∧ Wire.gateOut g ≠ gateR2 C g ∧
          Wire.gateOut g ≠ Wire.fan1C g ∧ Wire.gateOut g ≠ Wire.fan2C g := by
        refine ⟨?_, ?_, (fun h => nomatch h), (fun h => nomatch h)⟩
        · intro h
          have hb := (regState_props C g.val (by omega)).1 (C.finLeftIn g) (C.leftIn g).isLt
          change wireBirth (gateR1 C g) ≤ g.val at hb
          rw [← h] at hb; simp [wireBirth] at hb
        · unfold gateR2; split_ifs
          · exact fun h => nomatch h
          · intro h
            have hb := (regState_props C g.val (by omega)).1 (C.finRightIn g) (C.rightIn g).isLt
            change wireBirth (regState C g.val ⟨(C.rightIn g).val, _⟩) ≤ g.val at hb
            rw [← h] at hb; simp [wireBirth] at hb
      have h_r1 : env (gateR1 C g) = buildEnv C g.val (gateR1 C g) := henv_at_gate g _ (Or.inl (by simp))
      have h_r2 : env (gateR2 C g) = buildEnv C g.val (gateR2 C g) := henv_at_gate g _ (Or.inl (by simp))
      have h_c1 : env (Wire.fan1C g) = buildEnv C g.val (Wire.fan1C g) := henv_at_gate g _ (Or.inl (by simp))
      have h_c2 : env (Wire.fan2C g) = buildEnv C g.val (Wire.fan2C g) := henv_at_gate g _ (Or.inl (by simp))
      have h_r1' : env (Wire.fan1R g) = buildEnv C g.val (Wire.fan1R g) := henv_at_gate g _ (Or.inr (Or.inl rfl))
      have h_r2' : env (Wire.fan2R g) = buildEnv C g.val (Wire.fan2R g) := henv_at_gate g _ (Or.inr (Or.inr (Or.inl rfl)))
      have h_x : env (Wire.gateOut g) = buildEnv C g.val (Wire.gateOut g) := henv_at_gate g _ (Or.inr (Or.inr (Or.inr rfl)))
      have h_x_next : env (Wire.gateOut g) = buildEnv C (g.val + 1) (Wire.gateOut g) := by
        rw [h_x, buildEnv, dif_pos g.isLt]
        dsimp only [setWire]
        rw [if_neg hfresh_x.1, if_neg hfresh_x.2.1, if_neg hfresh_x.2.2.1, if_neg hfresh_x.2.2.2]
      have h_r2'_next : env (Wire.fan2R g) = buildEnv C (g.val + 1) (Wire.fan2R g) := by
        rw [h_r2', buildEnv, dif_pos g.isLt]
        dsimp only [setWire]
        rw [if_neg hfresh_r2'.1, if_neg hfresh_r2'.2.1, if_neg hfresh_r2'.2.2.1, if_neg hfresh_r2'.2.2.2]
      have h_c2_eq : env (Wire.fan2C g) =
          (if wireVal C (Wire.fan2C g) then (env (Wire.gateOut g)).2.2 else (env (Wire.gateOut g)).2.1,
           (env (Wire.gateOut g)).2.2, (env (Wire.gateOut g)).2.1) := by
        rw [h_c2, buildEnv, dif_pos g.isLt]
        dsimp only [setWire]
        rw [if_neg hnoC_g.2.1.symm, if_neg hnoC_g.2.2.2.symm, if_neg (fun h => nomatch h),
            if_pos rfl, h_x_next]
      have h_c1_eq : env (Wire.fan1C g) =
          (if wireVal C (Wire.fan1C g) then Term.f (Term.var Var.z) (env (Wire.fan2C g)).1
           else Term.f (Term.var Var.z) (env (Wire.gateOut g)).2.1,
           Term.f (Term.var Var.z) (env (Wire.fan2C g)).1,
           Term.f (Term.var Var.z) (env (Wire.gateOut g)).2.1) := by
        rw [h_c1, buildEnv, dif_pos g.isLt]
        dsimp only [setWire]
        rw [if_neg hnoC_g.1.symm, if_neg hnoC_g.2.2.1.symm, if_pos rfl, h_c2_eq]
        simp only [← h_x_next]
      have h_r2_eq : env (gateR2 C g) =
          (if wireVal C (gateR2 C g) then Term.f (env (Wire.fan2R g)).2.1 (env (Wire.fan2C g)).2.1
           else Term.f (env (Wire.fan2R g)).2.2 (env (Wire.fan2C g)).2.2,
           Term.f (env (Wire.fan2R g)).2.1 (env (Wire.fan2C g)).2.1,
           Term.f (env (Wire.fan2R g)).2.2 (env (Wire.fan2C g)).2.2) := by
        rw [h_r2, buildEnv, dif_pos g.isLt]
        dsimp only [setWire]
        rw [if_neg hr1_ne_r2.symm, if_pos rfl, if_neg hfresh_r2'.2.2.1, if_neg hfresh_r2'.2.2.2,
            h_r2'_next, h_c2_eq, h_x_next]
      have h_r1_eq : env (gateR1 C g) =
          (if wireVal C (gateR1 C g) then Term.f (env (Wire.fan1R g)).2.1 (env (Wire.fan1C g)).2.1
           else Term.f (env (Wire.fan1R g)).2.2 (env (Wire.fan1C g)).2.2,
           Term.f (env (Wire.fan1R g)).2.1 (env (Wire.fan1C g)).2.1,
           Term.f (env (Wire.fan1R g)).2.2 (env (Wire.fan1C g)).2.2) := by
        have h1' := h_r1'
        rw [buildEnv, dif_pos g.isLt] at h1'
        dsimp only [setWire] at h1'
        rw [if_neg hfresh_r1'.1] at h1'
        rw [h_r1, buildEnv, dif_pos g.isLt]
        dsimp only [setWire]
        rw [if_pos rfl, ← h1', h_c1_eq, h_c2_eq]
        simp only [← h_x_next]
      have hne_r1'_x : Wire.fan1R g ≠ xStar := by rw [hxStar_eq]; exact fun h => nomatch h
      have hne_r2'_x : Wire.fan2R g ≠ xStar := by rw [hxStar_eq]; exact fun h => nomatch h
      have hne_c1_x : Wire.fan1C g ≠ xStar := by rw [hxStar_eq]; exact fun h => nomatch h
      have hne_c2_x : Wire.fan2C g ≠ xStar := by rw [hxStar_eq]; exact fun h => nomatch h
      have hu_r1' : (env (Wire.fan1R g)).1 =
          if wireVal C (Wire.fan1R g) then (env (Wire.fan1R g)).2.1 else (env (Wire.fan1R g)).2.2 :=
        buildEnv_u_invariant C 0 (Nat.zero_le _) (Wire.fan1R g) hne_r1'_x
      have hu_r2' : (env (Wire.fan2R g)).1 =
          if wireVal C (Wire.fan2R g) then (env (Wire.fan2R g)).2.1 else (env (Wire.fan2R g)).2.2 :=
        buildEnv_u_invariant C 0 (Nat.zero_le _) (Wire.fan2R g) hne_r2'_x
      have hu_c1 : (env (Wire.fan1C g)).1 =
          if wireVal C (Wire.fan1C g) then (env (Wire.fan1C g)).2.1 else (env (Wire.fan1C g)).2.2 :=
        buildEnv_u_invariant C 0 (Nat.zero_le _) (Wire.fan1C g) hne_c1_x
      have hu_c2 : (env (Wire.fan2C g)).1 =
          if wireVal C (Wire.fan2C g) then (env (Wire.fan2C g)).2.1 else (env (Wire.fan2C g)).2.2 :=
        buildEnv_u_invariant C 0 (Nat.zero_le _) (Wire.fan2C g) hne_c2_x
      simp only [gatePairs, List.mem_cons, List.not_mem_nil, or_false] at hg
      rcases hg with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
      · -- 2a(1): `f(u_{r1'}, u_{c1}) = u_{r1}`
        simp only [Term.subst, σ]
        rw [hρ_u, hρ_u, hu_r1', hu_c1, h_r1_eq, wireVal_gateR1 C g]
        change Term.f (if wireVal C (Wire.fan1R g) then (env (Wire.fan1R g)).2.1 else (env (Wire.fan1R g)).2.2)
          (if wireVal C (Wire.fan1R g) then (env (Wire.fan1C g)).2.1 else (env (Wire.fan1C g)).2.2) = _
        cases wireVal C (Wire.fan1R g) <;> rfl
      · -- 2a(2): `t_{r1} = f(t_{r1'}, t_{c1})`
        simp only [Term.subst, σ]; rw [hρ_t, h_r1_eq]
      · -- 2a(3): `e_{r1} = f(e_{r1'}, e_{c1})`
        simp only [Term.subst, σ]; rw [hρ_e, h_r1_eq]
      · -- 2b(1): `f(u_{r2'}, u_{c2}) = u_{r2}`
        simp only [Term.subst, σ]
        rw [hρ_u, hρ_u, hu_r2', hu_c2, h_r2_eq, wireVal_gateR2 C g]
        change Term.f (if wireVal C (Wire.fan2R g) then (env (Wire.fan2R g)).2.1 else (env (Wire.fan2R g)).2.2)
          (if wireVal C (Wire.fan2R g) then (env (Wire.fan2C g)).2.1 else (env (Wire.fan2C g)).2.2) = _
        cases wireVal C (Wire.fan2R g) <;> rfl
      · -- 2b(2): `t_{r2} = f(t_{r2'}, t_{c2})`
        simp only [Term.subst, σ]; rw [hρ_t, h_r2_eq]
      · -- 2b(3): `e_{r2} = f(e_{r2'}, e_{c2})`
        simp only [Term.subst, σ]; rw [hρ_e, h_r2_eq]
      · -- 2c(1): `f(pad g, α) = u_{c1}`
        have hvx : wireVal C (Wire.gateOut g) =
            !(wireVal C (Wire.fan1C g) && wireVal C (Wire.fan2C g)) := C.evalAt_gate g
        have huc1_eval : (env (Wire.fan1C g)).1 =
            Term.f (Term.var Var.z)
              (if wireVal C (Wire.gateOut g) then (env (Wire.gateOut g)).2.1 else (env (Wire.gateOut g)).2.2) := by
          rw [h_c1_eq, h_c2_eq, hvx]
          cases wireVal C (Wire.fan1C g) <;> cases wireVal C (Wire.fan2C g) <;> rfl
        by_cases hglt : g.val + 1 < C.n - C.m
        · simp only [hglt, ↓reduceIte, Term.subst, σ]
          rw [hρ_z, hρ_u, huc1_eval]
          have hne_x : Wire.gateOut g ≠ xStar := by
            rw [hxStar_eq]; intro h; injection h with heq; have := congrArg Fin.val heq; dsimp at this; omega
          have hux : (env (Wire.gateOut g)).1 =
              if wireVal C (Wire.gateOut g) then (env (Wire.gateOut g)).2.1 else (env (Wire.gateOut g)).2.2 :=
            buildEnv_u_invariant C 0 (Nat.zero_le _) (Wire.gateOut g) hne_x
          rw [hux]
        · simp only [hglt, ↓reduceIte, Term.subst, σ]
          rw [hρ_z, hρ_w, huc1_eval]
          have hg_last : g = ⟨C.n - C.m - 1, by omega⟩ := Fin.ext (by have := g.isLt; dsimp; omega)
          have hx_is_xStar : Wire.gateOut g = xStar := by rw [hxStar_eq, hg_last]
          have hvx_true : wireVal C (Wire.gateOut g) = true := by
            rw [hx_is_xStar]
            dsimp only [xStar]
            rw [wireVal_regState C (C.n - C.m) le_rfl _ (by have := C.hm; omega)]
            exact hout
          have htx_fzz : (env (Wire.gateOut g)).2.1 = Term.f (Term.var Var.z) (Term.var Var.z) := by
            rw [hx_is_xStar]
            have hterm := henv_at_term ⟨C.n - 1, by have := C.hm; omega⟩
            change env xStar = buildEnv C (C.n - C.m) xStar at hterm
            rw [hterm, buildEnv, dif_neg (lt_irrefl _)]
            simp [xStar]
          simp [hvx_true, htx_fzz]
      · -- 2c(2): `t_{c1} = f(z, u_{c2})`
        simp only [Term.subst, σ]; rw [hρ_t, h_c1_eq]
      · -- 2c(3): `e_{c1} = f(z, t_x)`
        simp only [Term.subst, σ]; rw [hρ_e, h_c1_eq]
      · -- 2c(4): `t_{c2} = e_x`
        simp only [Term.subst, σ]; rw [hρ_t, h_c2_eq]
      · -- 2c(5): `e_{c2} = t_x`
        simp only [Term.subst, σ]; rw [hρ_e, h_c2_eq]
    · -- Step 3: Termination pairs for final register `r = regState C (C.n - C.m) i`
      have hterm := henv_at_term i
      rw [buildEnv, dif_neg (lt_irrefl _)] at hterm
      unfold termPairs at hi
      by_cases hilt : i.val + 1 < C.n
      · simp only [hilt, ↓reduceIte, List.mem_cons, List.not_mem_nil, or_false] at hi
        have hne : regState C (C.n - C.m) i ≠ xStar := by
          intro h
          have heq := (regState_props C (C.n - C.m) le_rfl).2.2 i
            ⟨C.n - 1, by have := C.hm; omega⟩
            (by have := i.isLt; omega) (by have := C.hm; dsimp; omega) h
          have := congrArg Fin.val heq; dsimp at this; omega
        rw [if_neg hne] at hterm
        rcases hi with rfl | rfl
        · simp only [Term.subst, σ]; rw [hρ_t, hterm]
        · simp only [Term.subst, σ]; rw [hρ_e, hterm]
      · simp only [hilt, ↓reduceIte, List.mem_cons, List.not_mem_nil, or_false] at hi
        have heq_i : i = ⟨C.n - 1, by have := C.hm; omega⟩ :=
          Fin.ext (by have := i.isLt; dsimp; omega)
        have hEq_x : regState C (C.n - C.m) i = xStar := by rw [heq_i]
        rw [if_pos hEq_x] at hterm
        rcases hi with rfl | rfl
        · simp only [Term.subst, σ]; rw [hρ_t, hterm]
        · simp only [Term.subst, σ]; rw [hρ_e, hterm]

/-- **Linear Term Size Bound (`O(n)`):** `M` has syntactic size at most `78 * n + 3`. -/
theorem reduceCircuit_size_le (C : NandCircuit) :
    (reduceCircuit C).1.size ≤ 78 * C.n + 3 := by
  unfold reduceCircuit
  by_cases hmn : C.m = C.n
  · simp only [hmn, ↓reduceIte]
    split_ifs <;> simp [Term.size] <;> omega
  · simp only [hmn, ↓reduceIte]
    have h1 := rightComb_size_le (Term.var Var.z, Term.var Var.z) (allPairs C) (allPairs_ne_nil C)
    have hsum_const : ∀ {α : Type} (l : List α) (f : α → ℕ) (c : ℕ),
        (∀ a ∈ l, f a = c) → (l.map f).sum = c * l.length := by
      intro α l f c hc
      induction l with
      | nil => simp
      | cons a rest ih =>
        simp only [List.map_cons, List.sum_cons, List.length_cons,
                   hc a List.mem_cons_self, ih (fun x hx => hc x (List.mem_cons_of_mem a hx))]
        ring
    have hlen : (allPairs C).length = C.m + 11 * (C.n - C.m) + 2 * C.n := by
      unfold allPairs
      rw [List.length_append, List.length_append, List.length_map, List.length_flatMap,
          List.length_flatMap, List.length_finRange]
      have h2 : ((List.finRange C.n).map (fun i => (termPairs C i).length)).sum = 2 * C.n := by
        rw [hsum_const (List.finRange C.n) (fun i => (termPairs C i).length) 2
              (fun i _ => by unfold termPairs; split_ifs <;> rfl), List.length_finRange]
      have h11 : ((List.finRange (C.n - C.m)).map (fun g => (gatePairs C g).length)).sum =
          11 * (C.n - C.m) := by
        rw [hsum_const (List.finRange (C.n - C.m)) (fun g => (gatePairs C g).length) 11
              (fun g _ => rfl), List.length_finRange]
      rw [h2, h11]
    have hsum : ((allPairs C).map (fun p => p.1.size)).sum ≤ 5 * (allPairs C).length := by
      have h5 : ∀ p ∈ allPairs C, p.1.size ≤ 5 := by
        intro p hp
        simp only [allPairs, List.mem_append, List.mem_map, List.mem_flatMap, List.mem_finRange, true_and] at hp
        rcases hp with (⟨i, rfl⟩ | ⟨g, hg⟩) | ⟨i, hi⟩
        · simp [inputPair, Term.size]
        · simp only [gatePairs, List.mem_cons, List.not_mem_nil, or_false] at hg
          rcases hg with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
            try (split_ifs <;> simp [Term.size])
          all_goals simp [Term.size]
        · unfold termPairs at hi; split_ifs at hi <;>
          · simp only [List.mem_cons, List.not_mem_nil, or_false] at hi
            rcases hi with rfl | rfl <;> simp [Term.size]
      have hle : ∀ l : List (Term (Var C.m C.n) × Term (Var C.m C.n)),
          (∀ p ∈ l, p.1.size ≤ 5) → (l.map (fun p => p.1.size)).sum ≤ 5 * l.length := by
        intro l hl
        induction l with
        | nil => simp
        | cons x xs ih =>
          simp only [List.map_cons, List.sum_cons, List.length_cons]
          have h1 := hl x List.mem_cons_self
          have h2 := ih (fun p hp => hl p (List.mem_cons_of_mem x hp))
          omega
      exact hle (allPairs C) h5
    have := C.hmn
    omega

/-- **Main Theorem (`GHR95 B.3.2` / Henglein 1991 Conjecture):**
    For every topologically ordered `NAND` circuit `C`, `reduceCircuit C = (M, N)` is a
    strictly left-linear single-pair `1LLSU` instance over the single binary symbol `{f}` of
    linear size `O(n)` that is semi-unifiable iff `C.output = true`. -/
theorem theorem_1llsu_reduction_iff (C : NandCircuit) :
    (reduceCircuit C).1.IsLinear ∧
    (reduceCircuit C).1.size ≤ 78 * C.n + 3 ∧
    (IsSemiUnifiable (reduceCircuit C).1 (reduceCircuit C).2 ↔ C.output = true) :=
  ⟨reduceCircuit_leftLinear C, reduceCircuit_size_le C,
   ⟨reduceCircuit_sound C, reduceCircuit_complete C⟩⟩

end OpenMath.Ghr95B32OneLLSU
