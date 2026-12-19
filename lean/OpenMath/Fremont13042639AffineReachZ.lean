import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Nat.Log
import Mathlib.Tactic

/-!
# Stateless 1D Affine Reachability over `ℤ` and `ℕ` Is `PSPACE`-Complete (`fremont-1304.2639-affine-reach-z`)

Formalization of `targets/fremont-1304.2639-affine-reach-z/PROOF.md`, resolving the headline open
problem of Daniel Fremont (`arXiv:1304.2639v1`, Dec. 2012 / Apr. 2013) and Stefan Jaax & Stefan
Kiefer (`arXiv:1905.05114v3`, 2019/2020, Conclusions L10).

## Main Theorems Formalized

1. **`lemma1_cleanup_iff`:** Head-encoded clean-up normalization of any deterministic LBA `M` on
   input `w` (`L₀ ≥ 1`) to a head-encoded LBA `M₁ = normLBA M` on tape length `L = max L₀ 2 ≥ 2`
   with unique accepting configuration `(acc, 0, blank^L)`, `s_init ≠ acc`, and no transitions
   leaving `acc`.
2. **`lemma2_lba_to_csa_iff`:** Exact equivalence between reachability of `(acc, 0, blank^L)` in
   any head-encoded LBA `M₁` (`L ≥ 2`) and reachability of `((acc, 0); blank^L)` in the
   deterministic 1-way cyclic-shift automaton `csaOfLBA M₁` of tape length `L`.
3. **`lemma3_band_escape_iff`:** For **any** CSA `C` on `Fin m × (Fin L → Fin s)` (`m, s, L ≥ 2`,
   `s_init ≠ s_acc`), the uniform-slope (`a = 2^k ≥ 16`, `(s + 1)(m + 2) ≤ a < 2(s + 1)(m + 2)`)
   stateless affine instance `(x, y, F)` satisfies:
   - `CSAReach C (C.s_init, w) (C.s_acc, 0^L)`
   - `↔` `ReachNPos F x y` (nonempty composition in `F^+` staying in `ℕ`)
   - `↔` `ReachN F x y` (monoid `⟨F⟩` staying in `ℕ`)
   - `↔` `ReachZPos F x y` (nonempty composition in `F^+` over `ℤ`)
   - `↔` `ReachZ F x y` (monoid `⟨F⟩` over `ℤ`)
   - `↔` `UTMatReachPos F x y` (`2 × 2` upper-triangular integer matrix vector reachability in
     `UT[A_22 = 1]` with uniform determinant `a = 2^k ≥ 16`, Corollary 1).
4. **`theorem_fremont_end_to_end`:** Full composition of Lemmas 1–3 and Corollary 1 from any finite
   deterministic LBA `(M, w)` to `(k, x, y, Ffin)` with `Ffin : Finset AffineMap`, uniform slope
   `a = 2^k ≥ 16`, `x, y ∈ ℕ`, `x ≠ y`, and explicit polynomial cardinality and magnitude bounds
   (`2^k < 2(s + 1)(mBound + 2)`, `|Ffin| ≤ mBound^2 * s^2`, `x, y < mBound * (2^k)^L`,
   `|f.b| ≤ (mBound + 2) * (2^k)^(L + 1)` with `mBound = ((|Q0| + 2) L + 1) L`, `L = max L₀ 2`).
5. **`fremont_expanding_bound`:** Self-contained expanding-regime (`|a_i| ≥ 2`) preimage bound
   showing every trajectory reaching `y` stays strictly inside `[-R, R]` (`R = max (1 + B) |y|`).

*Scope note:* Logspace TM computability, `PSPACE`-completeness of `LBA-Acc`, and the general
`PSPACE` upper bound (Finkel–Göller–Haase 2013 / Savitch via `fremont_expanding_bound`) are
standard complexity-theoretic boundaries outside the Lean kernel.
-/

namespace OpenMath.Fremont13042639AffineReachZ

/-! ## Section 1: Affine Reachability (`ℤ`, `ℕ`, `2 × 2` Matrices) and Expanding Bound -/

/-- A 1D integer affine function `f(z) = a * z + b`. -/
structure AffineMap where
  a : ℤ
  b : ℤ
  deriving DecidableEq

/-- Evaluation `f(z) = a * z + b`. -/
def AffineMap.eval (f : AffineMap) (z : ℤ) : ℤ := f.a * z + f.b

/-- Apply a sequence of affine maps `[f₁, ..., fₜ]` left-to-right: `fₜ (⋯ (f₁ z) ⋯)`. -/
def evalSeq (fs : List AffineMap) (z : ℤ) : ℤ :=
  fs.foldl (fun acc f => f.eval acc) z

lemma evalSeq_nil (z : ℤ) : evalSeq [] z = z := rfl

lemma evalSeq_cons (f : AffineMap) (fs : List AffineMap) (z : ℤ) :
    evalSeq (f :: fs) z = evalSeq fs (f.eval z) := rfl

lemma evalSeq_append (fs gs : List AffineMap) (z : ℤ) :
    evalSeq (fs ++ gs) z = evalSeq gs (evalSeq fs z) :=
  List.foldl_append

/-- All intermediate iterates (including start and end) stay nonnegative (`∈ ℕ`). -/
def AllNonneg (fs : List AffineMap) (z : ℤ) : Prop :=
  match fs with
  | [] => 0 ≤ z
  | f :: rest => 0 ≤ z ∧ AllNonneg rest (f.eval z)

/-- Stateless affine reachability over `ℤ` (monoid `⟨F⟩`, `t ≥ 0`). -/
def ReachZ (F : Set AffineMap) (x y : ℤ) : Prop :=
  ∃ fs : List AffineMap, (∀ f ∈ fs, f ∈ F) ∧ evalSeq fs x = y

/-- Stateless affine reachability over `ℤ` (semigroup `F^+`, `t ≥ 1`). -/
def ReachZPos (F : Set AffineMap) (x y : ℤ) : Prop :=
  ∃ fs : List AffineMap, fs ≠ [] ∧ (∀ f ∈ fs, f ∈ F) ∧ evalSeq fs x = y

/-- Stateless affine reachability over `ℕ` (monoid `⟨F⟩`, all intermediates `≥ 0`). -/
def ReachN (F : Set AffineMap) (x y : ℤ) : Prop :=
  ∃ fs : List AffineMap, (∀ f ∈ fs, f ∈ F) ∧ AllNonneg fs x ∧ evalSeq fs x = y

/-- Stateless affine reachability over `ℕ` (semigroup `F^+`, all intermediates `≥ 0`). -/
def ReachNPos (F : Set AffineMap) (x y : ℤ) : Prop :=
  ∃ fs : List AffineMap, fs ≠ [] ∧ (∀ f ∈ fs, f ∈ F) ∧ AllNonneg fs x ∧ evalSeq fs x = y

/-- `2 × 2` upper-triangular integer matrix `[[a, b], [0, 1]]` (`UT[A_22 = 1]`). -/
structure UTMat where
  a : ℤ
  b : ℤ
  deriving DecidableEq

/-- Determinant of `[[a, b], [0, 1]]` is `a * 1 - b * 0 = a`. -/
def UTMat.det (M : UTMat) : ℤ := M.a * 1 - M.b * 0

/-- Matrix multiplication in `UT[A_22 = 1]`: `[[a₂,b₂],[0,1]] * [[a₁,b₁],[0,1]]`. -/
def UTMat.mul (M₂ M₁ : UTMat) : UTMat := ⟨M₂.a * M₁.a, M₂.a * M₁.b + M₂.b⟩

/-- Identity matrix `I₂` in `UT[A_22 = 1]`. -/
def UTMat.id : UTMat := ⟨1, 0⟩

/-- Action on column vector `(z, 1)^⊤`: `[[a, b], [0, 1]] * (z, 1)^⊤ = (a * z + b, 1)^⊤`. -/
def UTMat.act (M : UTMat) (v : ℤ × ℤ) : ℤ × ℤ := (M.a * v.1 + M.b * v.2, v.2)

lemma UTMat.act_mul (M₂ M₁ : UTMat) (v : ℤ × ℤ) :
    (M₂.mul M₁).act v = M₂.act (M₁.act v) := by
  simp only [UTMat.mul, UTMat.act]
  congr 1; ring

def affineToUTMat (f : AffineMap) : UTMat := ⟨f.a, f.b⟩

lemma affineToUTMat_det (f : AffineMap) : (affineToUTMat f).det = f.a := by
  simp [affineToUTMat, UTMat.det]

/-- Vector reachability `(x, 1)^⊤ ↦ (y, 1)^⊤` in the matrix semigroup generated by `affineToUTMat '' F`. -/
def UTMatReachPos (F : Set AffineMap) (x y : ℤ) : Prop :=
  ∃ fs : List AffineMap, fs ≠ [] ∧ (∀ f ∈ fs, f ∈ F) ∧
    (fs.foldl (fun acc f => (affineToUTMat f).mul acc) UTMat.id).act (x, 1) = (y, 1)

lemma utMat_foldl_act (fs : List AffineMap) (M : UTMat) (x : ℤ) :
    (fs.foldl (fun acc f => (affineToUTMat f).mul acc) M).act (x, 1) =
    (evalSeq fs (M.act (x, 1)).1, 1) := by
  induction fs generalizing M with
  | nil => simp [evalSeq, UTMat.act]
  | cons f rest ih =>
    simp only [List.foldl_cons, evalSeq_cons]
    rw [ih ((affineToUTMat f).mul M), UTMat.act_mul]
    simp [affineToUTMat, UTMat.act, AffineMap.eval]

/-- Corollary 1 equivalence: vector reachability in `UT[A_22 = 1]` matches `ReachZPos` verbatim. -/
theorem utMatReachPos_iff_reachZPos (F : Set AffineMap) (x y : ℤ) :
    UTMatReachPos F x y ↔ ReachZPos F x y := by
  constructor
  · rintro ⟨fs, hne, hmem, hact⟩
    rw [utMat_foldl_act] at hact
    simp only [UTMat.id, UTMat.act, one_mul, zero_mul, add_zero, Prod.mk.injEq, and_true] at hact
    exact ⟨fs, hne, hmem, hact⟩
  · rintro ⟨fs, hne, hmem, hev⟩
    refine ⟨fs, hne, hmem, ?_⟩
    rw [utMat_foldl_act]
    simp [UTMat.id, UTMat.act, hev]

/-- Self-contained expanding-regime preimage bound (Fremont Lemma 1):
    if every `f ∈ F` has `|f.a| ≥ 2` and `|f.b| ≤ B`, then with `R := max (1 + B) |y|`,
    any `z` outside `[-R, R]` can never reach `y` under `F^*`. -/
theorem fremont_expanding_bound {F : Set AffineMap} {B : ℤ} (hB : 0 ≤ B)
    (hexp : ∀ f ∈ F, 2 ≤ |f.a| ∧ |f.b| ≤ B) (y : ℤ) :
    let R := max (1 + B) |y|
    ∀ (fs : List AffineMap), (∀ f ∈ fs, f ∈ F) →
      ∀ z : ℤ, R < |z| → R < |evalSeq fs z| := by
  intro R fs hmem
  induction fs with
  | nil => intro z hz; exact hz
  | cons f rest ih =>
    intro z hz
    rw [evalSeq_cons]
    have ⟨ha, hb⟩ := hexp f (hmem f (List.mem_cons_self ..))
    have hstep : |z| < |f.eval z| := by
      unfold AffineMap.eval
      have htri : |f.a * z| - |f.b| ≤ |f.a * z + f.b| := by
        have := abs_add_le (f.a * z + f.b) (-f.b)
        simp only [add_neg_cancel_right, abs_neg] at this
        linarith
      have hmul : |f.a * z| = |f.a| * |z| := abs_mul f.a z
      have hR1 : 1 + B ≤ R := le_max_left _ _
      have hzpos : 0 < |z| := by linarith
      have h2z : 2 * |z| ≤ |f.a| * |z| := mul_le_mul_of_nonneg_right ha (le_of_lt hzpos)
      linarith
    exact ih (fun g hg => hmem g (List.mem_cons_of_mem f hg)) (f.eval z) (lt_trans hz hstep)

/-! ## Section 2: Deterministic LBA and Lemma 1 (Head-Encoded Clean-Up Normalization) -/

inductive Move where
  | left : Move
  | stay : Move
  | right : Move
  deriving DecidableEq

/-- Deterministic 1-tape Linear Bounded Automaton on tape cells `Fin L0`. -/
structure DetLBA (Q0 Alph : Type*) where
  L0 : ℕ
  hL0 : 1 ≤ L0
  blank : Alph
  q0 : Q0
  qacc : Q0
  δ : Q0 → Alph → Option (Q0 × Alph × Move)

/-- Head movement on `Fin L`, returning `none` if the move steps outside `[0, L)`. -/
def moveHead {L : ℕ} (h : Fin L) : Move → Option (Fin L)
  | Move.left => if hh : 0 < h.val then some ⟨h.val - 1, by have := h.isLt; omega⟩ else none
  | Move.stay => some h
  | Move.right => if hh : h.val + 1 < L then some ⟨h.val + 1, hh⟩ else none

/-- Configuration `(q, head, tape)` of an LBA on tape length `L`. -/
abbrev LBAConf (Q Alph : Type*) (L : ℕ) := Q × Fin L × (Fin L → Alph)

/-- Single deterministic step of `M` (stays inside `[0, L0)`). -/
def DetLBA.step {Q0 Alph : Type*} (M : DetLBA Q0 Alph) :
    LBAConf Q0 Alph M.L0 → Option (LBAConf Q0 Alph M.L0)
  | (q, h, t) =>
    match M.δ q (t h) with
    | none => none
    | some (q', σ', μ) =>
      match moveHead h μ with
      | none => none
      | some h' => some (q', h', Function.update t h σ')

/-- `n`-step execution of a deterministic step function. -/
def iterStep {α : Type*} (step : α → Option α) : ℕ → α → Option α
  | 0, c => some c
  | n + 1, c =>
    match step c with
    | none => none
    | some c' => iterStep step n c'

lemma iterStep_add {α : Type*} (step : α → Option α) (m n : ℕ) (c : α) :
    iterStep step (m + n) c = (iterStep step m c).bind (iterStep step n) := by
  induction m generalizing c with
  | zero => simp [iterStep]
  | succ m ih =>
    rw [Nat.succ_add]
    simp only [iterStep]
    cases h : step c with
    | none => rfl
    | some c' => exact ih c'

/-- `M` accepts input `w` iff it reaches `M.qacc` in some `n ≥ 0` valid in-bounds steps. -/
def DetLBA.Accepts {Q0 Alph : Type*} (M : DetLBA Q0 Alph) (w : Fin M.L0 → Alph) : Prop :=
  ∃ (n : ℕ) (h' : Fin M.L0) (t' : Fin M.L0 → Alph),
    iterStep M.step n (M.q0, ⟨0, by have := M.hL0; omega⟩, w) = some (M.qacc, h', t')

/-- Normalized state space `Q₁` of Lemma 1 (`L = max L₀ 2`). -/
inductive NormState (Q0 : Type*) (qacc : Q0) (L0 L : ℕ) where
  | sim (q : {q : Q0 // q ≠ qacc}) (h : Fin L0) : NormState Q0 qacc L0 L
  | sweepRight (h : Fin L) : NormState Q0 qacc L0 L
  | sweepWipe (h : Fin L) : NormState Q0 qacc L0 L
  | acc : NormState Q0 qacc L0 L
  deriving DecidableEq

/-- Explicit `Fintype` equivalence for `NormState` (giving `|Q₁| ≤ (|Q₀| + 2) * L + 1`). -/
def normStateEquiv (Q0 : Type*) (qacc : Q0) (L0 L : ℕ) :
    NormState Q0 qacc L0 L ≃ ({q : Q0 // q ≠ qacc} × Fin L0) ⊕ Fin L ⊕ Fin L ⊕ Unit where
  toFun
    | NormState.sim q h => Sum.inl (q, h)
    | NormState.sweepRight h => Sum.inr (Sum.inl h)
    | NormState.sweepWipe h => Sum.inr (Sum.inr (Sum.inl h))
    | NormState.acc => Sum.inr (Sum.inr (Sum.inr ()))
  invFun
    | Sum.inl (q, h) => NormState.sim q h
    | Sum.inr (Sum.inl h) => NormState.sweepRight h
    | Sum.inr (Sum.inr (Sum.inl h)) => NormState.sweepWipe h
    | Sum.inr (Sum.inr (Sum.inr ())) => NormState.acc
  left_inv := by rintro (⟨q, h⟩ | h | h | _) <;> rfl
  right_inv := by rintro (⟨q, h⟩ | h | h | ⟨⟩) <;> rfl

instance {Q0 : Type*} [Fintype Q0] [DecidableEq Q0] (qacc : Q0) (L0 L : ℕ) :
    Fintype (NormState Q0 qacc L0 L) :=
  Fintype.ofEquiv _ (normStateEquiv Q0 qacc L0 L).symm

/-- Encoded head position carried by each state of `NormState`. -/
def headOfNormState {Q0 : Type*} {qacc : Q0} {L0 : ℕ} :
    NormState Q0 qacc L0 (max L0 2) → Fin (max L0 2)
  | NormState.sim _ h => ⟨h.val, by have := h.isLt; omega⟩
  | NormState.sweepRight h => h
  | NormState.sweepWipe h => h
  | NormState.acc => ⟨0, by omega⟩

/-- Pad tape `w : Fin L0 → Alph` to `L = max L0 2` with `blank` at cell `1` when `L0 = 1`. -/
def padTape {Alph : Type*} {L0 : ℕ} (blank : Alph) (w : Fin L0 → Alph) : Fin (max L0 2) → Alph :=
  fun i => if hi : i.val < L0 then w ⟨i.val, hi⟩ else blank

/-- Normalized head-encoded LBA `M₁` of Lemma 1 on tape length `L = max M.L0 2`. -/
def normLBA {Q0 Alph : Type*} [DecidableEq Q0] (M : DetLBA Q0 Alph) :
    DetLBA (NormState Q0 M.qacc M.L0 (max M.L0 2)) Alph where
  L0 := max M.L0 2
  hL0 := by omega
  blank := M.blank
  q0 :=
    if hq : M.q0 = M.qacc then NormState.sweepRight ⟨0, by omega⟩
    else NormState.sim ⟨M.q0, hq⟩ ⟨0, by have := M.hL0; omega⟩
  qacc := NormState.acc
  δ
    | NormState.sim ⟨q, _⟩ h, σ =>
      match M.δ q σ with
      | none => none
      | some (q', σ', μ) =>
        match moveHead h μ with
        | none => none
        | some h' =>
          if hq' : q' = M.qacc then
            some (NormState.sweepRight ⟨h'.val, by have := h'.isLt; omega⟩, σ', μ)
          else
            some (NormState.sim ⟨q', hq'⟩ h', σ', μ)
    | NormState.sweepRight h, σ =>
      if hh : h.val + 1 < max M.L0 2 then
        some (NormState.sweepRight ⟨h.val + 1, hh⟩, σ, Move.right)
      else
        some (NormState.sweepWipe ⟨max M.L0 2 - 1, by omega⟩, σ, Move.stay)
    | NormState.sweepWipe h, _ =>
      if hh : 0 < h.val then
        some (NormState.sweepWipe ⟨h.val - 1, by have := h.isLt; omega⟩, M.blank, Move.left)
      else
        some (NormState.acc, M.blank, Move.stay)
    | NormState.acc, _ => none

lemma normLBA_q0_ne_qacc {Q0 Alph : Type*} [DecidableEq Q0] (M : DetLBA Q0 Alph) :
    (normLBA M).q0 ≠ (normLBA M).qacc := by
  dsimp [normLBA]; split_ifs <;> intro h <;> cases h

lemma normLBA_head_q0 {Q0 Alph : Type*} [DecidableEq Q0] (M : DetLBA Q0 Alph) :
    headOfNormState (normLBA M).q0 = ⟨0, by omega⟩ := by
  dsimp [normLBA]; split_ifs <;> rfl

lemma normLBA_head_qacc {Q0 Alph : Type*} [DecidableEq Q0] (M : DetLBA Q0 Alph) :
    headOfNormState (normLBA M).qacc = ⟨0, by omega⟩ := rfl

/-- Head-encoding property of `normLBA M`: every transition respects `headOfNormState` and keeps
    the head in-bounds automatically! -/
lemma normLBA_head_consistent {Q0 Alph : Type*} [DecidableEq Q0] (M : DetLBA Q0 Alph)
    (p p' : NormState Q0 M.qacc M.L0 (max M.L0 2)) (σ σ' : Alph) (μ : Move)
    (hδ : (normLBA M).δ p σ = some (p', σ', μ)) :
    moveHead (headOfNormState p) μ = some (headOfNormState p') := by
  cases p with
  | sim qh h =>
    rcases qh with ⟨q, hq⟩
    simp only [normLBA] at hδ
    cases hM : M.δ q σ with
    | none => simp [hM] at hδ
    | some res =>
      rcases res with ⟨q', σ'', μ'⟩
      simp only [hM] at hδ
      cases hmv : moveHead h μ' with
      | none => simp [hmv] at hδ
      | some h' =>
        simp only [hmv] at hδ
        have hmvL : moveHead (⟨h.val, by have := h.isLt; omega⟩ : Fin (max M.L0 2)) μ' =
            some ⟨h'.val, by have := h'.isLt; omega⟩ := by
          cases μ' <;> simp only [moveHead] at hmv ⊢
          · split_ifs at hmv with hh
            · cases hmv; simp [hh]
          · cases hmv; rfl
          · split_ifs at hmv with hh
            · cases hmv; simp [show h.val + 1 < max M.L0 2 by omega]
        split_ifs at hδ <;> (cases hδ; simpa [headOfNormState] using hmvL)
  | sweepRight h =>
    simp only [normLBA] at hδ
    split_ifs at hδ with hh
    · cases hδ; simp [headOfNormState, moveHead, hh]
    · cases hδ
      have hlt := h.isLt
      have heq : h = ⟨max M.L0 2 - 1, by omega⟩ := Fin.ext (by dsimp; omega)
      simp [headOfNormState, moveHead, heq]
  | sweepWipe h =>
    simp only [normLBA] at hδ
    split_ifs at hδ with hh
    · cases hδ; simp [headOfNormState, moveHead, hh]
    · cases hδ
      have heq : h = ⟨0, by omega⟩ := Fin.ext (by dsimp; omega)
      simp [headOfNormState, moveHead, heq]
  | acc => simp [normLBA] at hδ

/-- Clean-up Phase 2 (`sweepWipe`): reaches `(acc, 0, blank^L)` in `h + 1` steps. -/
lemma normLBA_wipe_reaches_acc {Q0 Alph : Type*} [DecidableEq Q0] (M : DetLBA Q0 Alph)
    (h : Fin (max M.L0 2)) (t : Fin (max M.L0 2) → Alph)
    (hblank : ∀ j : Fin (max M.L0 2), h.val < j.val → t j = M.blank) :
    iterStep (normLBA M).step (h.val + 1) (NormState.sweepWipe h, h, t) =
      some (NormState.acc, ⟨0, by dsimp [normLBA]; omega⟩, fun _ => M.blank) := by
  rcases h with ⟨hv, hlt⟩
  induction hv generalizing t with
  | zero =>
    simp only [iterStep, DetLBA.step, normLBA, Nat.not_lt_zero, ↓reduceDIte, moveHead]
    refine congrArg some (Prod.ext rfl (Prod.ext rfl ?_))
    funext j
    dsimp only
    by_cases hj : j = ⟨0, hlt⟩
    · subst hj; exact Function.update_self (⟨0, hlt⟩ : Fin (max M.L0 2)) M.blank t
    · exact (Function.update_of_ne hj M.blank t).trans
        (hblank j (by have : j.val ≠ 0 := fun h => hj (Fin.ext h); dsimp; omega))
  | succ k ih =>
    have hpos : 0 < k + 1 := Nat.succ_pos k
    simp only [iterStep, DetLBA.step, normLBA, hpos, ↓reduceDIte, moveHead, Nat.add_sub_cancel]
    apply ih (Function.update t ⟨k + 1, hlt⟩ M.blank) (by omega)
    intro j hj
    dsimp at hj
    by_cases hjk : j = ⟨k + 1, hlt⟩
    · subst hjk; simp
    · rw [Function.update_of_ne hjk]
      exact hblank j (by have : j.val ≠ k + 1 := fun h => hjk (Fin.ext h); dsimp; omega)

/-- Clean-up Phase 1 (`sweepRight`): reaches `(acc, 0, blank^L)`. -/
lemma normLBA_right_reaches_acc {Q0 Alph : Type*} [DecidableEq Q0] (M : DetLBA Q0 Alph)
    (h : Fin (max M.L0 2)) (t : Fin (max M.L0 2) → Alph) :
    ∃ n : ℕ, iterStep (normLBA M).step n (NormState.sweepRight h, h, t) =
      some (NormState.acc, ⟨0, by dsimp [normLBA]; omega⟩, fun _ => M.blank) := by
  suffices ∀ d : ℕ, ∀ (h : Fin (max M.L0 2)), h.val + d = max M.L0 2 - 1 →
      ∀ t : Fin (max M.L0 2) → Alph,
        ∃ n : ℕ, iterStep (normLBA M).step n (NormState.sweepRight h, h, t) =
          some (NormState.acc, ⟨0, by dsimp [normLBA]; omega⟩, fun _ => M.blank) by
    exact this (max M.L0 2 - 1 - h.val) h (by have := h.isLt; omega) t
  intro d
  induction d with
  | zero =>
    intro h hh t
    have hnot : ¬ h.val + 1 < max M.L0 2 := by omega
    refine ⟨1 + (max M.L0 2 - 1 + 1), ?_⟩
    rw [iterStep_add]
    have h1 : iterStep (normLBA M).step 1 (NormState.sweepRight h, h, t) =
        some (NormState.sweepWipe ⟨max M.L0 2 - 1, by omega⟩, h, t) := by
      simp only [iterStep, DetLBA.step, normLBA, hnot, ↓reduceDIte, moveHead]
      refine congrArg some (Prod.ext rfl (Prod.ext rfl ?_))
      exact Function.update_eq_self h t
    rw [h1]
    have heq : h = ⟨max M.L0 2 - 1, by omega⟩ := Fin.ext (by dsimp; omega)
    have hfin : ∀ h' : Fin (max M.L0 2), h' = ⟨max M.L0 2 - 1, by omega⟩ →
        iterStep (normLBA M).step (max M.L0 2 - 1 + 1)
          (NormState.sweepWipe ⟨max M.L0 2 - 1, by omega⟩, h', t) =
          some (NormState.acc, ⟨0, by dsimp [normLBA]; omega⟩, fun _ => M.blank) := by
      rintro _ rfl
      exact normLBA_wipe_reaches_acc M ⟨max M.L0 2 - 1, by omega⟩ t (fun j hj => by have := j.isLt; dsimp at hj; omega)
    exact hfin h heq
  | succ d ih =>
    intro h hh t
    have hlt : h.val + 1 < max M.L0 2 := by omega
    rcases ih ⟨h.val + 1, hlt⟩ (by dsimp; omega) t with ⟨n, hn⟩
    refine ⟨n + 1, ?_⟩
    rw [show n + 1 = 1 + n by omega, iterStep_add]
    have h1 : iterStep (normLBA M).step 1 (NormState.sweepRight h, h, t) =
        some (NormState.sweepRight ⟨h.val + 1, hlt⟩, ⟨h.val + 1, hlt⟩, t) := by
      simp only [iterStep, DetLBA.step, normLBA, hlt, ↓reduceDIte, moveHead]
      refine congrArg some (Prod.ext rfl (Prod.ext rfl ?_))
      exact Function.update_eq_self h t
    rw [h1]; exact hn

/-- **Lemma 1 (`PROOF.md` §2):** `M` accepts `w` iff `normLBA M` reaches `(acc, 0, blank^L)`. -/
theorem lemma1_cleanup_iff {Q0 Alph : Type*} [DecidableEq Q0] (M : DetLBA Q0 Alph) (w : Fin M.L0 → Alph) :
    M.Accepts w ↔
      ∃ n : ℕ, iterStep (normLBA M).step n
        ((normLBA M).q0, ⟨0, by dsimp [normLBA]; omega⟩, padTape M.blank w) =
        some (NormState.acc, ⟨0, by dsimp [normLBA]; omega⟩, fun _ => M.blank) := by
  have hpad_upd : ∀ (t : Fin M.L0 → Alph) (h : Fin M.L0) (σ : Alph),
      Function.update (padTape M.blank t) ⟨h.val, by have := h.isLt; omega⟩ σ =
      padTape M.blank (Function.update t h σ) := by
    intro t h σ
    funext i
    by_cases hi : i.val < M.L0
    · by_cases heq : i.val = h.val
      · have hi1 : i = ⟨h.val, by have := h.isLt; omega⟩ := Fin.ext heq
        simp [hi1, padTape, h.isLt]
      · have hi1 : i ≠ ⟨h.val, by have := h.isLt; omega⟩ := fun H => heq (congrArg Fin.val H)
        have hi2 : (⟨i.val, hi⟩ : Fin M.L0) ≠ h := fun H => heq (congrArg Fin.val H)
        simp [hi1, hi2, padTape, hi]
    · have hi1 : i ≠ ⟨h.val, by have := h.isLt; omega⟩ := by
        intro H; have hv : i.val = h.val := by simpa using congrArg Fin.val H
        have := h.isLt; omega
      simp [hi1, padTape, hi]
  have hmv_lift : ∀ (h h' : Fin M.L0) (μ : Move), moveHead h μ = some h' →
      moveHead (⟨h.val, by have := h.isLt; omega⟩ : Fin (max M.L0 2)) μ =
        some ⟨h'.val, by have := h'.isLt; omega⟩ := by
    intro h h' μ hmv
    cases μ <;> simp only [moveHead] at hmv ⊢
    · split_ifs at hmv with hh
      · cases hmv; simp [hh]
    · cases hmv; rfl
    · split_ifs at hmv with hh
      · cases hmv; simp [show h.val + 1 < max M.L0 2 by omega]
  constructor
  · rintro ⟨k, hf, tf, hrun⟩
    suffices ∀ k (q : Q0) (h : Fin M.L0) (t : Fin M.L0 → Alph),
        (∃ hf tf, iterStep M.step k (q, h, t) = some (M.qacc, hf, tf)) →
        ∃ n : ℕ, iterStep (normLBA M).step n
          ((if hq : q = M.qacc then NormState.sweepRight ⟨h.val, by have := h.isLt; omega⟩
            else NormState.sim ⟨q, hq⟩ h),
           ⟨h.val, by dsimp [normLBA]; have := h.isLt; omega⟩, padTape M.blank t) =
          some (NormState.acc, ⟨0, by dsimp [normLBA]; omega⟩, fun _ => M.blank) by
      simpa [normLBA] using this k M.q0 ⟨0, by have := M.hL0; omega⟩ w ⟨hf, tf, hrun⟩
    intro k
    induction k with
    | zero =>
      rintro q h t ⟨hf, tf, h0⟩
      simp only [iterStep, Option.some.injEq, Prod.mk.injEq] at h0
      rcases h0 with ⟨rfl, _, _⟩
      simp only [↓reduceDIte]
      exact normLBA_right_reaches_acc M ⟨h.val, by have := h.isLt; omega⟩ (padTape M.blank t)
    | succ k ih =>
      rintro q h t ⟨hf, tf, hk⟩
      by_cases hq : q = M.qacc
      · subst hq
        simp only [↓reduceDIte]
        exact normLBA_right_reaches_acc M ⟨h.val, by have := h.isLt; omega⟩ (padTape M.blank t)
      · simp only [hq, ↓reduceDIte]
        simp only [iterStep, DetLBA.step] at hk
        cases hδ : M.δ q (t h) with
        | none => simp [hδ] at hk
        | some res =>
          rcases res with ⟨q', σ', μ⟩
          simp only [hδ] at hk
          cases hmv : moveHead h μ with
          | none => simp [hmv] at hk
          | some h' =>
            simp only [hmv] at hk
            have hmvL := hmv_lift h h' μ hmv
            have hstep1 : (normLBA M).step (NormState.sim ⟨q, hq⟩ h, ⟨h.val, by dsimp [normLBA]; have := h.isLt; omega⟩,
                padTape M.blank t) =
                some (if hq' : q' = M.qacc then NormState.sweepRight ⟨h'.val, by have := h'.isLt; omega⟩
                      else NormState.sim ⟨q', hq'⟩ h',
                      ⟨h'.val, by dsimp [normLBA]; have := h'.isLt; omega⟩,
                      padTape M.blank (Function.update t h σ')) := by
              have hread : padTape M.blank t ⟨h.val, by have := h.isLt; omega⟩ = t h := by
                simp [padTape, h.isLt]
              simp only [DetLBA.step, normLBA, hread, hδ, hmv]
              split_ifs <;> (simp only [hmvL, Option.some.injEq, Prod.mk.injEq, true_and]; exact hpad_upd t h σ')
            rcases ih q' h' (Function.update t h σ') ⟨hf, tf, hk⟩ with ⟨n, hn⟩
            refine ⟨n + 1, ?_⟩
            rw [show n + 1 = 1 + n by omega, iterStep_add]
            simp only [iterStep, hstep1]
            exact hn
  · rintro ⟨n, hn⟩
    by_cases hq0 : M.q0 = M.qacc
    · exact ⟨0, ⟨0, by have := M.hL0; omega⟩, w, by simp [iterStep, hq0]⟩
    · suffices ∀ n (q : Q0) (hq : q ≠ M.qacc) (h : Fin M.L0) (t : Fin M.L0 → Alph),
          (∃ hf tf, iterStep (normLBA M).step n
            (NormState.sim ⟨q, hq⟩ h, ⟨h.val, by dsimp [normLBA]; have := h.isLt; omega⟩, padTape M.blank t) =
            some (NormState.acc, hf, tf)) →
          ∃ k hf tf, iterStep M.step k (q, h, t) = some (M.qacc, hf, tf) by
        simp only [normLBA, hq0, ↓reduceDIte] at hn
        exact this n M.q0 hq0 ⟨0, by have := M.hL0; omega⟩ w ⟨_, _, hn⟩
      intro n
      induction n with
      | zero =>
        rintro q hq h t ⟨hf, tf, h0⟩
        simp [iterStep] at h0
      | succ n ih =>
        rintro q hq h t ⟨hf, tf, hrun⟩
        have hread : padTape M.blank t ⟨h.val, by have := h.isLt; omega⟩ = t h := by
          simp [padTape, h.isLt]
        cases hδ : M.δ q (t h) with
        | none =>
          have hst : (normLBA M).step (NormState.sim ⟨q, hq⟩ h,
              ⟨h.val, by dsimp [normLBA]; have := h.isLt; omega⟩, padTape M.blank t) = none := by
            simp [DetLBA.step, normLBA, hread, hδ]
          rw [iterStep, hst] at hrun; cases hrun
        | some res =>
          rcases res with ⟨q', σ', μ⟩
          cases hmv : moveHead h μ with
          | none =>
            have hst : (normLBA M).step (NormState.sim ⟨q, hq⟩ h,
                ⟨h.val, by dsimp [normLBA]; have := h.isLt; omega⟩, padTape M.blank t) = none := by
              simp [DetLBA.step, normLBA, hread, hδ, hmv]
            rw [iterStep, hst] at hrun; cases hrun
          | some h' =>
            have hmvL := hmv_lift h h' μ hmv
            by_cases hq' : q' = M.qacc
            · subst hq'
              exact ⟨1, h', Function.update t h σ', by simp [iterStep, DetLBA.step, hδ, hmv]⟩
            · have hst : (normLBA M).step (NormState.sim ⟨q, hq⟩ h,
                  ⟨h.val, by dsimp [normLBA]; have := h.isLt; omega⟩, padTape M.blank t) =
                  some (NormState.sim ⟨q', hq'⟩ h',
                    ⟨h'.val, by dsimp [normLBA]; have := h'.isLt; omega⟩,
                    padTape M.blank (Function.update t h σ')) := by
                simp only [DetLBA.step, normLBA, hread, hδ, hmv, hq', ↓reduceDIte]
                simp only [hmvL, Option.some.injEq, Prod.mk.injEq, true_and]
                exact hpad_upd t h σ'
              rw [iterStep, hst] at hrun
              dsimp at hrun
              rcases ih q' hq' h' (Function.update t h σ') ⟨hf, tf, hrun⟩ with ⟨k, hfin, tfin, hk⟩
              exact ⟨k + 1, hfin, tfin, by simp [iterStep, DetLBA.step, hδ, hmv, hk]⟩

/-! ## Section 3: 1-Way Cyclic-Shift Automaton (CSA) and Lemma 2 (Head-Encoded LBA → CSA) -/

/-- A 1-way cyclic-shift automaton (CSA) on tape length `L ≥ 2`.
    Edges `e = (q, σ, q', σ')` act on `(q; d_{L-1}, ..., d_0)` when `d_{L-1} = σ` by
    producing `(q'; d_{L-2}, ..., d_0, σ')`. -/
structure CSA (Q Alph : Type*) (L : ℕ) where
  hL : 2 ≤ L
  s_init : Q
  s_acc : Q
  edges : Set (Q × Alph × Q × Alph)

/-- Left-rotated tape after writing `σ'` at the bottom (index `0`). -/
def csaRotTape {Alph : Type*} {L : ℕ} (d : Fin L → Alph) (σ' : Alph) : Fin L → Alph :=
  fun j => if hj : j.val = 0 then σ' else d ⟨j.val - 1, by have := j.isLt; omega⟩

/-- One step of a CSA along edge `e = (q, σ, q', σ')`. -/
def csaStepEdge {Q Alph : Type*} {L : ℕ} (hL : 2 ≤ L)
    (e : Q × Alph × Q × Alph) (γ₁ γ₂ : Q × (Fin L → Alph)) : Prop :=
  γ₁.1 = e.1 ∧ γ₁.2 ⟨L - 1, by omega⟩ = e.2.1 ∧
  γ₂ = (e.2.2.1, csaRotTape γ₁.2 e.2.2.2)

/-- Multi-step reachability in a CSA (`n` steps). -/
inductive CSAReachN {Q Alph : Type*} {L : ℕ} (C : CSA Q Alph L) :
    ℕ → (Q × (Fin L → Alph)) → (Q × (Fin L → Alph)) → Prop
  | refl (γ) : CSAReachN C 0 γ γ
  | step {n γ₁ γ₂ γ₃ e} : e ∈ C.edges → csaStepEdge C.hL e γ₁ γ₂ →
      CSAReachN C n γ₂ γ₃ → CSAReachN C (n + 1) γ₁ γ₃

def CSAReach {Q Alph : Type*} {L : ℕ} (C : CSA Q Alph L) (γ₁ γ₂ : Q × (Fin L → Alph)) : Prop :=
  ∃ n, CSAReachN C n γ₁ γ₂

lemma csaReachN_trans {Q Alph : Type*} {L : ℕ} {C : CSA Q Alph L} {m n : ℕ} {γ₁ γ₂ γ₃}
    (h1 : CSAReachN C m γ₁ γ₂) (h2 : CSAReachN C n γ₂ γ₃) :
    CSAReachN C (m + n) γ₁ γ₃ := by
  induction h1 with
  | refl => simpa using h2
  | step he hstep _ ih =>
    rw [Nat.succ_add]
    exact CSAReachN.step he hstep (ih h2)

/-- Cyclic buffer `buf(h, t)`: top index `L - 1` holds `t h`, index `L - 1 - k` holds
    `t ((h + k) % L)`. -/
def cyclicBuf {Alph : Type*} {L : ℕ} (hL : 2 ≤ L) (h : Fin L) (t : Fin L → Alph) : Fin L → Alph :=
  fun j => t ⟨(h.val + (L - 1 - j.val)) % L, Nat.mod_lt _ (by omega)⟩

lemma cyclicBuf_top {Alph : Type*} {L : ℕ} (hL : 2 ≤ L) (h : Fin L) (t : Fin L → Alph) :
    cyclicBuf hL h t ⟨L - 1, by omega⟩ = t h := by
  simp only [cyclicBuf, Nat.sub_self, add_zero, Nat.mod_eq_of_lt h.isLt]

lemma cyclicBuf_eq_const_iff {Alph : Type*} {L : ℕ} (hL : 2 ≤ L) (h : Fin L) (t : Fin L → Alph) (c : Alph) :
    cyclicBuf hL h t = (fun _ => c) → t = fun _ => c := by
  intro heq
  funext i
  let d := (i.val + L - h.val) % L
  have hdlt : d < L := Nat.mod_lt _ (by omega)
  let j : Fin L := ⟨L - 1 - d, by omega⟩
  have hval := congrFun heq j
  simp only [cyclicBuf] at hval
  have hidx : (⟨(h.val + (L - 1 - j.val)) % L, Nat.mod_lt _ (by omega)⟩ : Fin L) = i := by
    apply Fin.ext; dsimp [j, d]
    rw [show L - 1 - (L - 1 - (i.val + L - h.val) % L) = (i.val + L - h.val) % L by omega]
    rw [Nat.add_mod_mod, show h.val + (i.val + L - h.val) = i.val + L by have := h.isLt; omega]
    rw [Nat.add_mod_right, Nat.mod_eq_of_lt i.isLt]
  rw [hidx] at hval
  exact hval

lemma csaRotTape_cyclicBuf {Alph : Type*} {L : ℕ} (hL : 2 ≤ L) (h : Fin L) (t : Fin L → Alph) (σ' : Alph) :
    csaRotTape (cyclicBuf hL h t) σ' =
      cyclicBuf hL ⟨(h.val + 1) % L, Nat.mod_lt _ (by omega)⟩ (Function.update t h σ') := by
  funext j
  simp only [csaRotTape, cyclicBuf]
  by_cases hj : j.val = 0
  · simp only [hj, ↓reduceDIte, Nat.sub_zero]
    have hidx : (⟨((h.val + 1) % L + (L - 1)) % L, Nat.mod_lt _ (by omega)⟩ : Fin L) = h := by
      apply Fin.ext; dsimp
      rw [Nat.mod_add_mod, show h.val + 1 + (L - 1) = h.val + L by omega,
          Nat.add_mod_right, Nat.mod_eq_of_lt h.isLt]
    rw [hidx, Function.update_self]
  · simp only [hj, ↓reduceDIte]
    have hidx_eq : ((h.val + 1) % L + (L - 1 - j.val)) % L =
        (h.val + (L - 1 - (j.val - 1))) % L := by
      rw [Nat.mod_add_mod]; congr 1; have := j.isLt; omega
    have hne : (⟨((h.val + 1) % L + (L - 1 - j.val)) % L, Nat.mod_lt _ (by omega)⟩ : Fin L) ≠ h := by
      intro heq
      have hval : ((h.val + 1) % L + (L - 1 - j.val)) % L = h.val := by simpa using congrArg Fin.val heq
      rw [hidx_eq] at hval
      have h1 : L - 1 - (j.val - 1) < L := by have := j.isLt; omega
      have h2 : 0 < L - 1 - (j.val - 1) := by have := j.isLt; omega
      by_cases hsum : h.val + (L - 1 - (j.val - 1)) < L
      · rw [Nat.mod_eq_of_lt hsum] at hval; omega
      · rw [Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt (by have := h.isLt; omega)] at hval
        omega
    rw [Function.update_of_ne hne]
    congr 1; exact Fin.ext hidx_eq.symm

/-- CSA construction of Lemma 2 from a head-encoded LBA `M₁` (`L ≥ 2`). -/
def csaOfLBA {Q1 Alph : Type*} (M1 : DetLBA Q1 Alph) (hL : 2 ≤ M1.L0) :
    CSA (Q1 × Fin M1.L0) Alph M1.L0 where
  hL := hL
  s_init := (M1.q0, ⟨0, by omega⟩)
  s_acc := (M1.qacc, ⟨0, by omega⟩)
  edges := { e |
    (∃ (p p' : Q1) (σ σ' : Alph) (μ : Move),
      M1.δ p σ = some (p', σ', μ) ∧
      e = ((p, ⟨0, by omega⟩), σ,
           (p', match μ with
                | Move.right => ⟨0, by omega⟩
                | Move.stay => ⟨M1.L0 - 1, by omega⟩
                | Move.left => ⟨M1.L0 - 2, by omega⟩),
           σ')) ∨
    (∃ (p : Q1) (r : Fin M1.L0) (_ : 0 < r.val) (τ : Alph),
      e = ((p, r), τ, (p, ⟨r.val - 1, by have := r.isLt; omega⟩), τ)) }

lemma csaOfLBA_rot_forward {Q1 Alph : Type*} (M1 : DetLBA Q1 Alph) (hL : 2 ≤ M1.L0)
    (p : Q1) (r : Fin M1.L0) (h : Fin M1.L0) (t : Fin M1.L0 → Alph) :
    CSAReachN (csaOfLBA M1 hL) r.val
      ((p, r), cyclicBuf hL h t)
      ((p, ⟨0, by omega⟩), cyclicBuf hL ⟨(h.val + r.val) % M1.L0, Nat.mod_lt _ (by omega)⟩ t) := by
  rcases r with ⟨rv, hrlt⟩
  induction rv generalizing h with
  | zero =>
    have hh : (⟨(h.val + 0) % M1.L0, Nat.mod_lt _ (by omega)⟩ : Fin M1.L0) = h :=
      Fin.ext (by simp [Nat.mod_eq_of_lt h.isLt])
    rw [hh]; exact CSAReachN.refl _
  | succ k ih =>
    let τ := t h
    have he : ((p, (⟨k + 1, hrlt⟩ : Fin M1.L0)), τ, (p, (⟨k, by omega⟩ : Fin M1.L0)), τ) ∈
        (csaOfLBA M1 hL).edges :=
      Or.inr ⟨p, ⟨k + 1, hrlt⟩, Nat.succ_pos k, τ, rfl⟩
    have hstep : csaStepEdge hL
        ((p, (⟨k + 1, hrlt⟩ : Fin M1.L0)), τ, (p, (⟨k, by omega⟩ : Fin M1.L0)), τ)
        ((p, (⟨k + 1, hrlt⟩ : Fin M1.L0)), cyclicBuf hL h t)
        ((p, (⟨k, by omega⟩ : Fin M1.L0)),
          cyclicBuf hL ⟨(h.val + 1) % M1.L0, Nat.mod_lt _ (by omega)⟩ t) := by
      refine ⟨rfl, cyclicBuf_top hL h t, ?_⟩
      congr 1; rw [csaRotTape_cyclicBuf, Function.update_eq_self]
    have hrest := ih ⟨(h.val + 1) % M1.L0, Nat.mod_lt _ (by omega)⟩ (by omega)
    have hfin : (⟨((h.val + 1) % M1.L0 + k) % M1.L0, Nat.mod_lt _ (by omega)⟩ : Fin M1.L0) =
        ⟨(h.val + (k + 1)) % M1.L0, Nat.mod_lt _ (by omega)⟩ := by
      apply Fin.ext; dsimp; rw [Nat.mod_add_mod]; congr 1; omega
    rw [hfin] at hrest
    exact CSAReachN.step he hstep hrest

lemma csaOfLBA_rot_backward {Q1 Alph : Type*} (M1 : DetLBA Q1 Alph) (hL : 2 ≤ M1.L0)
    (p : Q1) (r : Fin M1.L0) (h : Fin M1.L0) (t : Fin M1.L0 → Alph)
    (n : ℕ) (γf : (Q1 × Fin M1.L0) × (Fin M1.L0 → Alph)) (hγf : γf.1.2 = ⟨0, by omega⟩)
    (hreach : CSAReachN (csaOfLBA M1 hL) n ((p, r), cyclicBuf hL h t) γf) :
    r.val ≤ n ∧
    CSAReachN (csaOfLBA M1 hL) (n - r.val)
      ((p, ⟨0, by omega⟩), cyclicBuf hL ⟨(h.val + r.val) % M1.L0, Nat.mod_lt _ (by omega)⟩ t) γf := by
  rcases r with ⟨rv, hrlt⟩
  induction rv generalizing h n with
  | zero =>
    have hh : (⟨(h.val + 0) % M1.L0, Nat.mod_lt _ (by omega)⟩ : Fin M1.L0) = h :=
      Fin.ext (by simp [Nat.mod_eq_of_lt h.isLt])
    rw [hh]; exact ⟨Nat.zero_le _, by simpa using hreach⟩
  | succ k ih =>
    cases hreach with
    | refl => exfalso; have := congrArg Fin.val hγf; dsimp at this; omega
    | step he hstep hrest =>
      rename_i m γ₂ e
      rcases hstep with ⟨hq1, htop, rfl⟩
      rcases he with ⟨p0, p', σ, σ', μ, _, rfl⟩ | ⟨p0, r0, hr0, τ, rfl⟩
      · exfalso; have := congrArg (fun x => x.2.val) hq1; dsimp at this; omega
      · have hp0 : p0 = p := (congrArg Prod.fst hq1).symm
        have hr0eq : r0 = ⟨k + 1, hrlt⟩ := (congrArg Prod.snd hq1).symm
        subst hp0; subst hr0eq
        dsimp at htop hrest
        have hτ : τ = t h := by rw [← htop, cyclicBuf_top]
        subst hτ
        have hrot : csaRotTape (cyclicBuf hL h t) (t h) =
            cyclicBuf hL ⟨(h.val + 1) % M1.L0, Nat.mod_lt _ (by omega)⟩ t := by
          rw [csaRotTape_cyclicBuf, Function.update_eq_self]
        rw [hrot] at hrest
        rcases ih ⟨(h.val + 1) % M1.L0, Nat.mod_lt _ (by omega)⟩ m (by omega) hrest with
          ⟨hle, htail⟩
        have hfin : (⟨((h.val + 1) % M1.L0 + k) % M1.L0, Nat.mod_lt _ (by omega)⟩ : Fin M1.L0) =
            ⟨(h.val + (k + 1)) % M1.L0, Nat.mod_lt _ (by omega)⟩ := by
          apply Fin.ext; dsimp; rw [Nat.mod_add_mod]; congr 1; omega
        rw [hfin] at htail
        refine ⟨by dsimp at hle ⊢; omega, ?_⟩
        have hsub : m + 1 - (k + 1) = m - k := by omega
        rw [hsub]; exact htail

/-- **Lemma 2 (`PROOF.md` §2):** For any head-encoded LBA `M₁` on tape length `L ≥ 2`
    (with head projection `headOf`), `M₁` reaches `(M₁.qacc, 0, blank^L)` from `(M₁.q0, 0, w)`
    iff `csaOfLBA M₁` reaches `((M₁.qacc, 0), blank^L)` from `((M₁.q0, 0), cyclicBuf 0 w)`. -/
theorem lemma2_lba_to_csa_iff {Q1 Alph : Type*} (M1 : DetLBA Q1 Alph) (hL : 2 ≤ M1.L0)
    (headOf : Q1 → Fin M1.L0)
    (hq0_head : headOf M1.q0 = ⟨0, by omega⟩)
    (hqacc_head : headOf M1.qacc = ⟨0, by omega⟩)
    (hhead_cons : ∀ p p' σ σ' μ, M1.δ p σ = some (p', σ', μ) →
      moveHead (headOf p) μ = some (headOf p'))
    (w : Fin M1.L0 → Alph) :
    (∃ n : ℕ, iterStep M1.step n (M1.q0, ⟨0, by omega⟩, w) =
      some (M1.qacc, ⟨0, by omega⟩, fun _ => M1.blank)) ↔
    CSAReach (csaOfLBA M1 hL)
      ((M1.q0, ⟨0, by omega⟩), cyclicBuf hL ⟨0, by omega⟩ w)
      ((M1.qacc, ⟨0, by omega⟩), fun _ => M1.blank) := by
  have hmod_move : ∀ (h h' : Fin M1.L0) (μ : Move), moveHead h μ = some h' →
      (⟨((h.val + 1) % M1.L0 + (match μ with
          | Move.right => 0
          | Move.stay => M1.L0 - 1
          | Move.left => M1.L0 - 2)) % M1.L0, Nat.mod_lt _ (by omega)⟩ : Fin M1.L0) = h' := by
    intro h h' μ hmv
    apply Fin.ext; dsimp; rw [Nat.mod_add_mod]
    cases μ <;> simp only [moveHead] at hmv
    · split_ifs at hmv with hh
      · cases hmv; dsimp
        rw [show h.val + 1 + (M1.L0 - 2) = h.val - 1 + M1.L0 by omega,
            Nat.add_mod_right, Nat.mod_eq_of_lt (by have := h.isLt; omega)]
    · cases hmv; dsimp
      rw [show h.val + 1 + (M1.L0 - 1) = h.val + M1.L0 by omega,
          Nat.add_mod_right, Nat.mod_eq_of_lt h.isLt]
    · split_ifs at hmv with hh
      · cases hmv; dsimp; exact Nat.mod_eq_of_lt hh
  constructor
  · rintro ⟨n, hn⟩
    suffices ∀ k (q : Q1) (h : Fin M1.L0) (t : Fin M1.L0 → Alph),
        iterStep M1.step k (q, h, t) = some (M1.qacc, ⟨0, by omega⟩, fun _ => M1.blank) →
        CSAReach (csaOfLBA M1 hL) ((q, ⟨0, by omega⟩), cyclicBuf hL h t)
          ((M1.qacc, ⟨0, by omega⟩), fun _ => M1.blank) by
      exact this n M1.q0 ⟨0, by omega⟩ w hn
    intro k
    induction k with
    | zero =>
      intro q h t h0
      simp only [iterStep, Option.some.injEq, Prod.mk.injEq] at h0
      rcases h0 with ⟨rfl, rfl, rfl⟩
      exact ⟨0, CSAReachN.refl _⟩
    | succ k ih =>
      intro q h t hk
      simp only [iterStep, DetLBA.step] at hk
      cases hδ : M1.δ q (t h) with
      | none => simp [hδ] at hk
      | some res =>
        rcases res with ⟨p', σ', μ⟩
        simp only [hδ] at hk
        cases hmv : moveHead h μ with
        | none => simp [hmv] at hk
        | some h' =>
          simp only [hmv] at hk
          rcases ih p' h' (Function.update t h σ') hk with ⟨m, hm⟩
          let r : Fin M1.L0 := match μ with
            | Move.right => ⟨0, by omega⟩
            | Move.stay => ⟨M1.L0 - 1, by omega⟩
            | Move.left => ⟨M1.L0 - 2, by omega⟩
          have he : ((q, ⟨0, by omega⟩), t h, (p', r), σ') ∈ (csaOfLBA M1 hL).edges :=
            Or.inl ⟨q, p', t h, σ', μ, hδ, by cases μ <;> rfl⟩
          have hstep : csaStepEdge hL ((q, ⟨0, by omega⟩), t h, (p', r), σ')
              ((q, ⟨0, by omega⟩), cyclicBuf hL h t)
              ((p', r), cyclicBuf hL ⟨(h.val + 1) % M1.L0, Nat.mod_lt _ (by omega)⟩
                (Function.update t h σ')) := by
            refine ⟨rfl, cyclicBuf_top hL h t, ?_⟩
            exact Prod.ext rfl (csaRotTape_cyclicBuf hL h t σ').symm
          have hrot := csaOfLBA_rot_forward M1 hL p' r
            ⟨(h.val + 1) % M1.L0, Nat.mod_lt _ (by omega)⟩ (Function.update t h σ')
          have hfin : (⟨((h.val + 1) % M1.L0 + r.val) % M1.L0, Nat.mod_lt _ (by omega)⟩ : Fin M1.L0) = h' := by
            cases μ <;> exact hmod_move h h' _ hmv
          rw [hfin] at hrot
          exact ⟨r.val + m + 1, CSAReachN.step he hstep (csaReachN_trans hrot hm)⟩
  · rintro ⟨N, hN⟩
    suffices ∀ N (q : Q1) (t : Fin M1.L0 → Alph) (γf : (Q1 × Fin M1.L0) × (Fin M1.L0 → Alph)),
        γf = ((M1.qacc, ⟨0, by omega⟩), fun _ => M1.blank) →
        CSAReachN (csaOfLBA M1 hL) N ((q, ⟨0, by omega⟩), cyclicBuf hL (headOf q) t) γf →
        ∃ k : ℕ, iterStep M1.step k (q, headOf q, t) =
          some (M1.qacc, ⟨0, by omega⟩, fun _ => M1.blank) by
      have hN' : CSAReachN (csaOfLBA M1 hL) N
          ((M1.q0, ⟨0, by omega⟩), cyclicBuf hL (headOf M1.q0) w)
          ((M1.qacc, ⟨0, by omega⟩), fun _ => M1.blank) := by
        rw [hq0_head]; exact hN
      have hres := this N M1.q0 w _ rfl hN'
      rwa [hq0_head] at hres
    intro N
    induction N using Nat.strong_induction_on with
    | ind N ih =>
      intro q t γf hγf hcsa
      cases hcsa with
      | refl =>
        have hqeq : q = M1.qacc := congrArg (fun x => x.1.1) hγf
        have htbuf : cyclicBuf hL (headOf q) t = fun _ => M1.blank := congrArg Prod.snd hγf
        subst hqeq
        have ht : t = fun _ => M1.blank := cyclicBuf_eq_const_iff hL (headOf M1.qacc) t M1.blank htbuf
        exact ⟨0, by rw [hqacc_head, ht]; rfl⟩
      | step he hstep hrest =>
        rename_i m γ₂ e
        subst hγf
        rcases hstep with ⟨hq1, htop, rfl⟩
        rcases he with ⟨p0, p', σ, σ', μ, hδ, rfl⟩ | ⟨p0, r0, hr0, τ, rfl⟩
        · have hp0 : p0 = q := (congrArg Prod.fst hq1).symm
          subst hp0
          dsimp at htop hrest
          have hσ : σ = t (headOf p0) := by rw [← htop, cyclicBuf_top]
          subst hσ
          have hmv : moveHead (headOf p0) μ = some (headOf p') := hhead_cons p0 p' (t (headOf p0)) σ' μ hδ
          let r : Fin M1.L0 := match μ with
            | Move.right => ⟨0, by omega⟩
            | Move.stay => ⟨M1.L0 - 1, by omega⟩
            | Move.left => ⟨M1.L0 - 2, by omega⟩
          rw [csaRotTape_cyclicBuf] at hrest
          have hrest' : CSAReachN (csaOfLBA M1 hL) m
              ((p', r), cyclicBuf hL ⟨((headOf p0).val + 1) % M1.L0, Nat.mod_lt _ (by omega)⟩
                (Function.update t (headOf p0) σ'))
              ((M1.qacc, ⟨0, by omega⟩), fun _ => M1.blank) := by
            cases μ <;> exact hrest
          rcases csaOfLBA_rot_backward M1 hL p' r
              ⟨((headOf p0).val + 1) % M1.L0, Nat.mod_lt _ (by omega)⟩
              (Function.update t (headOf p0) σ') m
              ((M1.qacc, ⟨0, by omega⟩), fun _ => M1.blank) rfl hrest' with ⟨hrle, htail⟩
          have hfin : (⟨(((headOf p0).val + 1) % M1.L0 + r.val) % M1.L0, Nat.mod_lt _ (by omega)⟩ : Fin M1.L0) =
              headOf p' := by
            cases μ <;> exact hmod_move (headOf p0) (headOf p') _ hmv
          rw [hfin] at htail
          rcases ih (m - r.val) (by omega) p' (Function.update t (headOf p0) σ') _ rfl htail with ⟨k, hk⟩
          exact ⟨k + 1, by simp [iterStep, DetLBA.step, hδ, hmv, hk]⟩
        · exfalso
          have := congrArg (fun x => x.2.val) hq1; dsimp at this; omega

/-! ## Section 4: Uniform-Slope Band-Escape Encoding (Lemma 3) -/

/-- Spacing constant `D = m + 2`. -/
def spacingD (m : ℕ) : ℕ := m + 2

/-- Power-of-two exponent `k = ⌈log₂((s + 1)(m + 2))⌉`. -/
def slopeExp (m s : ℕ) : ℕ := Nat.clog 2 ((s + 1) * spacingD m)

/-- Uniform positive power-of-two slope `a = 2^k`. -/
def slopeA (m s : ℕ) : ℕ := 2 ^ slopeExp m s

/-- Block modulus `W = a^L = 2^(k * L)`. -/
def weightW (m s L : ℕ) : ℕ := (slopeA m s) ^ L

/-- Spaced base-`a` digit `c(σ) = D * σ`. -/
def digitC (m : ℕ) {s : ℕ} (σ : Fin s) : ℕ := spacingD m * σ.val

lemma slopeA_bounds {m s : ℕ} (hm : 2 ≤ m) (hs : 2 ≤ s) :
    4 ≤ slopeExp m s ∧
    (s + 1) * spacingD m ≤ slopeA m s ∧
    slopeA m s < 2 * ((s + 1) * spacingD m) ∧
    16 ≤ slopeA m s := by
  have h12 : 12 ≤ (s + 1) * spacingD m := by unfold spacingD; nlinarith
  have hle : (s + 1) * spacingD m ≤ slopeA m s :=
    Nat.le_pow_clog (by omega : 1 < 2) ((s + 1) * spacingD m)
  have hk4 : 4 ≤ slopeExp m s := by
    by_contra hlt
    push Not at hlt
    have hpow : slopeA m s ≤ 8 := by
      unfold slopeA
      interval_cases slopeExp m s <;> norm_num
    omega
  have ha16 : 16 ≤ slopeA m s := by
    calc 16 = 2 ^ 4 := by norm_num
      _ ≤ 2 ^ slopeExp m s := Nat.pow_le_pow_right (by omega) hk4
  have hlt2 : slopeA m s < 2 * ((s + 1) * spacingD m) := by
    have hkpos : 1 ≤ slopeExp m s := by omega
    have hpred_lt : 2 ^ (slopeExp m s - 1) < (s + 1) * spacingD m := by
      by_contra hge
      push Not at hge
      have hclog : slopeExp m s ≤ slopeExp m s - 1 :=
        (Nat.clog_le_iff_le_pow (by omega : 1 < 2)).mpr hge
      omega
    have h2 : slopeA m s = 2 * 2 ^ (slopeExp m s - 1) := by
      unfold slopeA
      conv_lhs => rw [show slopeExp m s = (slopeExp m s - 1) + 1 by omega]
      rw [Nat.pow_succ]; ring
    omega
  exact ⟨hk4, hle, hlt2, ha16⟩

/-- Base-`a` integer value of a tape `d : Fin L → Fin s`. -/
def tapeVal (m s L : ℕ) (d : Fin L → Fin s) : ℕ :=
  ∑ j : Fin L, digitC m (d j) * (slopeA m s) ^ j.val

/-- Low `(L - 1)` digits `r_low = ∑_{j=0}^{L-2} c(d_j) a^j`. -/
def tapeLowVal (m s L : ℕ) (d : Fin L → Fin s) : ℕ :=
  ∑ j : Fin (L - 1), digitC m (d ⟨j.val, by have := j.isLt; omega⟩) * (slopeA m s) ^ j.val

/-- Configuration encoding `enc(q; d) = q * W + tapeVal d ∈ ℤ`. -/
def encConf (m s L : ℕ) (γ : Fin m × (Fin L → Fin s)) : ℤ :=
  (γ.1.val : ℤ) * (weightW m s L : ℤ) + (tapeVal m s L γ.2 : ℤ)

/-- Affine map `f_e(z) = a * z + b_e` for CSA edge `e = (q, σ, q', σ')`. -/
def affineOfEdge (m s L : ℕ) (e : Fin m × Fin s × Fin m × Fin s) : AffineMap where
  a := (slopeA m s : ℤ)
  b := -(((e.1.val : ℤ) * (slopeA m s : ℤ) + (digitC m e.2.1 : ℤ) - (e.2.2.1.val : ℤ)) *
        (weightW m s L : ℤ)) + (digitC m e.2.2.2 : ℤ)

/-- General base-`a` upper bound `∑_{i < n} f i * a^i < a^n` when `∀ i, f i < a`. -/
lemma base_sum_lt_pow : ∀ (n : ℕ) (f : Fin n → ℕ) (a : ℕ), 1 ≤ a →
    (∀ i, f i < a) → ∑ i : Fin n, f i * a ^ i.val < a ^ n := by
  intro n
  induction n with
  | zero => intro f a _ _; simp
  | succ n ih =>
    intro f a ha hf
    rw [Fin.sum_univ_castSucc]
    have hlt := ih (fun i => f i.castSucc) a ha (fun i => hf i.castSucc)
    have hlast : f (Fin.last n) + 1 ≤ a := hf (Fin.last n)
    calc (∑ x : Fin n, f x.castSucc * a ^ x.val) + f (Fin.last n) * a ^ n
        < a ^ n + f (Fin.last n) * a ^ n := Nat.add_lt_add_right hlt _
      _ = (f (Fin.last n) + 1) * a ^ n := by ring
      _ ≤ a * a ^ n := Nat.mul_le_mul_right _ hlast
      _ = a ^ (n + 1) := by rw [Nat.pow_succ]; ring

/-- General base-`a` uniqueness: equal sums with digits `< a` imply equal digit functions. -/
lemma base_sum_inj : ∀ (n : ℕ) (f g : Fin n → ℕ) (a : ℕ), 1 ≤ a →
    (∀ i, f i < a) → (∀ i, g i < a) →
    (∑ i : Fin n, f i * a ^ i.val) = (∑ i : Fin n, g i * a ^ i.val) → f = g := by
  intro n
  induction n with
  | zero => intro f g _ _ _ _ _; funext i; exact Fin.elim0 i
  | succ n ih =>
    intro f g a ha hf hg hsum
    rw [Fin.sum_univ_castSucc, Fin.sum_univ_castSucc] at hsum
    simp only [Fin.val_castSucc, Fin.val_last] at hsum
    have hflt := base_sum_lt_pow n (fun i => f i.castSucc) a ha (fun i => hf i.castSucc)
    have hglt := base_sum_lt_pow n (fun i => g i.castSucc) a ha (fun i => hg i.castSucc)
    have hlast : f (Fin.last n) = g (Fin.last n) := by
      by_contra hne
      rcases lt_or_gt_of_ne hne with hlt | hgt
      · have h1 : f (Fin.last n) + 1 ≤ g (Fin.last n) := hlt
        have : (∑ x : Fin n, f x.castSucc * a ^ x.val) + f (Fin.last n) * a ^ n <
            g (Fin.last n) * a ^ n := by
          calc _ < a ^ n + f (Fin.last n) * a ^ n := Nat.add_lt_add_right hflt _
            _ = (f (Fin.last n) + 1) * a ^ n := by ring
            _ ≤ g (Fin.last n) * a ^ n := Nat.mul_le_mul_right _ h1
        omega
      · have h1 : g (Fin.last n) + 1 ≤ f (Fin.last n) := hgt
        have : (∑ x : Fin n, g x.castSucc * a ^ x.val) + g (Fin.last n) * a ^ n <
            f (Fin.last n) * a ^ n := by
          calc _ < a ^ n + g (Fin.last n) * a ^ n := Nat.add_lt_add_right hglt _
            _ = (g (Fin.last n) + 1) * a ^ n := by ring
            _ ≤ f (Fin.last n) * a ^ n := Nat.mul_le_mul_right _ h1
        omega
    have hprev_sum : (∑ x : Fin n, f x.castSucc * a ^ x.val) =
        (∑ x : Fin n, g x.castSucc * a ^ x.val) := by
      rw [hlast] at hsum; omega
    have hprev := ih (fun i => f i.castSucc) (fun i => g i.castSucc) a ha
      (fun i => hf i.castSucc) (fun i => hg i.castSucc) hprev_sum
    funext i
    refine Fin.lastCases hlast (fun j => congrFun hprev j) i

lemma digitC_lt_slopeA {m s : ℕ} (hm : 2 ≤ m) (hs : 2 ≤ s) (σ : Fin s) :
    digitC m σ < slopeA m s := by
  have ⟨_, hle, _, _⟩ := slopeA_bounds hm hs
  unfold digitC
  unfold spacingD at hle ⊢
  have := σ.isLt
  nlinarith

lemma tapeVal_lt_weightW {m s L : ℕ} (hm : 2 ≤ m) (hs : 2 ≤ s) (d : Fin L → Fin s) :
    tapeVal m s L d < weightW m s L := by
  have ⟨_, _, _, ha16⟩ := slopeA_bounds hm hs
  exact base_sum_lt_pow L (fun j => digitC m (d j)) (slopeA m s) (by omega)
    (fun j => digitC_lt_slopeA hm hs (d j))

lemma encConf_injective {m s L : ℕ} (hm : 2 ≤ m) (hs : 2 ≤ s) :
    Function.Injective (encConf m s L) := by
  rintro ⟨q₁, d₁⟩ ⟨q₂, d₂⟩ hEq
  have h1 := tapeVal_lt_weightW hm hs d₁
  have h2 := tapeVal_lt_weightW hm hs d₂
  unfold encConf at hEq
  dsimp at hEq
  have hq : q₁.val = q₂.val := by
    by_contra hne
    rcases lt_or_gt_of_ne hne with hlt | hgt
    · have : (q₁.val + 1) * weightW m s L ≤ q₂.val * weightW m s L :=
        Nat.mul_le_mul_right _ hlt
      zify at this h1 h2; nlinarith
    · have : (q₂.val + 1) * weightW m s L ≤ q₁.val * weightW m s L :=
        Nat.mul_le_mul_right _ hgt
      zify at this h1 h2; nlinarith
  have htape : tapeVal m s L d₁ = tapeVal m s L d₂ := by
    rw [hq] at hEq; omega
  have ⟨_, _, _, ha16⟩ := slopeA_bounds hm hs
  have hdigits : (fun j => digitC m (d₁ j)) = (fun j => digitC m (d₂ j)) :=
    base_sum_inj L _ _ (slopeA m s) (by omega)
      (fun j => digitC_lt_slopeA hm hs (d₁ j))
      (fun j => digitC_lt_slopeA hm hs (d₂ j)) htape
  have hd : d₁ = d₂ := by
    funext j
    have hj := congrFun hdigits j
    unfold digitC spacingD at hj
    exact Fin.ext (by nlinarith)
  exact Prod.ext (Fin.ext hq) hd

lemma encConf_bounds {m s L : ℕ} (hm : 2 ≤ m) (hs : 2 ≤ s) (γ : Fin m × (Fin L → Fin s)) :
    0 ≤ encConf m s L γ ∧ encConf m s L γ < (m : ℤ) * (weightW m s L : ℤ) := by
  have htv := tapeVal_lt_weightW hm hs γ.2
  have hq : γ.1.val + 1 ≤ m := γ.1.isLt
  unfold encConf
  constructor
  · positivity
  · have hmul : ((γ.1.val + 1 : ℕ) : ℤ) * (weightW m s L : ℤ) ≤ (m : ℤ) * (weightW m s L : ℤ) := by
      exact mul_le_mul_of_nonneg_right (by exact_mod_cast hq) (by positivity)
    push_cast at hmul
    have htvz : (tapeVal m s L γ.2 : ℤ) < (weightW m s L : ℤ) := by exact_mod_cast htv
    linarith

/-- Splitting `tapeVal` at top index `L - 1`. -/
lemma tapeVal_split_top {m s L : ℕ} (hL : 2 ≤ L) (d : Fin L → Fin s) :
    tapeVal m s L d = digitC m (d ⟨L - 1, by omega⟩) * (slopeA m s) ^ (L - 1) +
      tapeLowVal m s L d := by
  unfold tapeVal tapeLowVal
  let e : Fin ((L - 1) + 1) ≃ Fin L := finCongr (by omega)
  rw [← Equiv.sum_comp e, Fin.sum_univ_castSucc, add_comm]
  refine congrArg₂ (· + ·) ?_ ?_
  · have hlast : e (Fin.last (L - 1)) = ⟨L - 1, by omega⟩ := Fin.ext (by simp [e])
    rw [hlast]
  · refine Finset.sum_congr rfl fun j _ => ?_
    have hj : e j.castSucc = ⟨j.val, by have := j.isLt; omega⟩ := Fin.ext (by simp [e])
    rw [hj]

/-- Exact shift identity for `tapeVal (csaRotTape d σ')`. -/
lemma tapeVal_csaRotTape {m s L : ℕ} (hL : 2 ≤ L) (d : Fin L → Fin s) (σ' : Fin s) :
    tapeVal m s L (csaRotTape d σ') = slopeA m s * tapeLowVal m s L d + digitC m σ' := by
  unfold tapeVal tapeLowVal
  let e : Fin ((L - 1) + 1) ≃ Fin L := finCongr (by omega)
  rw [← Equiv.sum_comp e, Fin.sum_univ_succ, add_comm]
  refine congrArg₂ (· + ·) ?_ ?_
  · rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun j _ => ?_
    have hne : (e j.succ).val ≠ 0 := by simp [e]
    have hval : (e j.succ).val = j.val + 1 := by simp [e]
    have hrot : csaRotTape d σ' (e j.succ) = d ⟨j.val, by have := j.isLt; omega⟩ := by
      simp only [csaRotTape, hne, ↓reduceDIte]
      exact congrArg d (Fin.ext (by dsimp; omega))
    rw [hrot, hval, pow_succ]
    ring
  · have h0 : (e 0).val = 0 := by simp [e]
    simp [csaRotTape, h0]

/-- Key algebraic identity `(★)` of `PROOF.md` Step 2. -/
lemma affineOfEdge_eval_encConf {m s L : ℕ} (hL : 2 ≤ L)
    (q'' : Fin m) (d : Fin L → Fin s) (e : Fin m × Fin s × Fin m × Fin s) :
    (affineOfEdge m s L e).eval (encConf m s L (q'', d)) =
      ((slopeA m s : ℤ) * ((q''.val : ℤ) - (e.1.val : ℤ)) +
        ((digitC m (d ⟨L - 1, by omega⟩) : ℤ) - (digitC m e.2.1 : ℤ)) +
        (e.2.2.1.val : ℤ)) * (weightW m s L : ℤ) +
      (tapeVal m s L (csaRotTape d e.2.2.2) : ℤ) := by
  unfold AffineMap.eval affineOfEdge encConf
  rw [tapeVal_split_top hL d, tapeVal_csaRotTape hL d e.2.2.2]
  have hW : (slopeA m s : ℤ) * ((slopeA m s : ℤ) ^ (L - 1)) = (weightW m s L : ℤ) := by
    unfold weightW
    push_cast
    rw [← pow_succ']
    congr 1; omega
  push_cast
  linear_combination (digitC m (d ⟨L - 1, by omega⟩) : ℤ) * hW

/-- Step 2: on a matching edge `(q, σ, q', σ')`, `f_e(enc γ) = enc γ'`. -/
lemma affineOfEdge_match {m s L : ℕ} (hL : 2 ≤ L)
    {e : Fin m × Fin s × Fin m × Fin s} {γ₁ γ₂ : Fin m × (Fin L → Fin s)}
    (hstep : csaStepEdge hL e γ₁ γ₂) :
    (affineOfEdge m s L e).eval (encConf m s L γ₁) = encConf m s L γ₂ := by
  rcases γ₁ with ⟨q'', d⟩
  rcases hstep with ⟨hq, hσ, rfl⟩
  dsimp at hq hσ
  rw [affineOfEdge_eval_encConf hL q'' d e, hq, hσ]
  unfold encConf; ring

/-- Trap predicate `z ∈ T_- ∪ T_+` where `T_- = (-∞, -W]` and `T_+ = [(m + 1) * W, +∞)`. -/
def InTrap (m s L : ℕ) (z : ℤ) : Prop :=
  z ≤ -(weightW m s L : ℤ) ∨ ((m : ℤ) + 1) * (weightW m s L : ℤ) ≤ z

/-- Step 3: `T_- ∪ T_+` is disjoint from valid encodings `V ⊆ [0, m W - 1]`. -/
lemma not_inTrap_encConf {m s L : ℕ} (hm : 2 ≤ m) (hs : 2 ≤ s) (γ : Fin m × (Fin L → Fin s)) :
    ¬ InTrap m s L (encConf m s L γ) := by
  have ⟨h0, hlt⟩ := encConf_bounds hm hs γ
  have ⟨_, _, _, ha16⟩ := slopeA_bounds hm hs
  have hWpos : (0 : ℤ) < (weightW m s L : ℤ) := by
    unfold weightW; positivity
  rintro (hneg | hpos) <;> linarith

/-- Step 3: every `f_e` maps `T_-` into `T_-` and `T_+` into `T_+`. -/
lemma inTrap_step {m s L : ℕ} (hm : 2 ≤ m) (hs : 2 ≤ s) (hL : 2 ≤ L)
    (e : Fin m × Fin s × Fin m × Fin s) {z : ℤ} (htrap : InTrap m s L z) :
    InTrap m s L ((affineOfEdge m s L e).eval z) := by
  have ⟨_, ha_lo, _, ha16⟩ := slopeA_bounds hm hs
  have hWpos : (0 : ℤ) < (weightW m s L : ℤ) := by unfold weightW; positivity
  have ha_lt_W : (slopeA m s : ℤ) < (weightW m s L : ℤ) := by
    unfold weightW
    have h1 : slopeA m s < (slopeA m s) ^ 2 := by nlinarith
    have h2 : (slopeA m s) ^ 2 ≤ (slopeA m s) ^ L := Nat.pow_le_pow_right (by omega) hL
    exact_mod_cast lt_of_lt_of_le h1 h2
  have hc'_lt : (digitC m e.2.2.2 : ℤ) < (slopeA m s : ℤ) :=
    by exact_mod_cast digitC_lt_slopeA hm hs e.2.2.2
  have hc_le : (digitC m e.2.1 : ℤ) ≤ ((s : ℤ) - 1) * ((m : ℤ) + 2) := by
    unfold digitC spacingD
    have : e.2.1.val + 1 ≤ s := e.2.1.isLt
    zify at this ⊢; nlinarith
  have hq'_le : (e.2.2.1.val : ℤ) ≤ (m : ℤ) - 1 := by
    have : e.2.2.1.val + 1 ≤ m := e.2.2.1.isLt; omega
  have hq_le : (e.1.val : ℤ) ≤ (m : ℤ) - 1 := by
    have : e.1.val + 1 ≤ m := e.1.isLt; omega
  have ha_ge_z : ((s : ℤ) + 1) * ((m : ℤ) + 2) ≤ (slopeA m s : ℤ) := by
    unfold spacingD at ha_lo; exact_mod_cast ha_lo
  unfold AffineMap.eval affineOfEdge
  rcases htrap with hneg | hpos
  · left
    have hb_lt : -(((e.1.val : ℤ) * (slopeA m s : ℤ) + (digitC m e.2.1 : ℤ) - (e.2.2.1.val : ℤ)) *
        (weightW m s L : ℤ)) + (digitC m e.2.2.2 : ℤ) < (m : ℤ) * (weightW m s L : ℤ) := by
      have h1 : 0 ≤ ((e.1.val : ℤ) * (slopeA m s : ℤ) + (digitC m e.2.1 : ℤ)) * (weightW m s L : ℤ) := by
        positivity
      have h2 : (e.2.2.1.val : ℤ) * (weightW m s L : ℤ) ≤ ((m : ℤ) - 1) * (weightW m s L : ℤ) :=
        mul_le_mul_of_nonneg_right hq'_le (le_of_lt hWpos)
      linarith
    have haz : (slopeA m s : ℤ) * z ≤ -(slopeA m s : ℤ) * (weightW m s L : ℤ) := by
      nlinarith
    have hm_a : (m : ℤ) + 1 ≤ (slopeA m s : ℤ) := by nlinarith
    nlinarith
  · right
    have hb_ge : -((((m : ℤ) - 1) * (slopeA m s : ℤ) + ((s : ℤ) - 1) * ((m : ℤ) + 2)) *
        (weightW m s L : ℤ)) ≤
        -(((e.1.val : ℤ) * (slopeA m s : ℤ) + (digitC m e.2.1 : ℤ) - (e.2.2.1.val : ℤ)) *
          (weightW m s L : ℤ)) + (digitC m e.2.2.2 : ℤ) := by
      have h1 : (e.1.val : ℤ) * (slopeA m s : ℤ) ≤ ((m : ℤ) - 1) * (slopeA m s : ℤ) :=
        mul_le_mul_of_nonneg_right hq_le (by positivity)
      have h2 : 0 ≤ (e.2.2.1.val : ℤ) * (weightW m s L : ℤ) := by positivity
      have h3 : 0 ≤ (digitC m e.2.2.2 : ℤ) := by positivity
      nlinarith
    have haz : ((m : ℤ) + 1) * (slopeA m s : ℤ) * (weightW m s L : ℤ) ≤
        (slopeA m s : ℤ) * z := by
      have := mul_le_mul_of_nonneg_left hpos (by positivity : (0 : ℤ) ≤ (slopeA m s : ℤ))
      linarith
    have hcoeff : (m : ℤ) + 1 ≤ 2 * (slopeA m s : ℤ) - ((s : ℤ) - 1) * ((m : ℤ) + 2) := by
      nlinarith
    nlinarith

lemma inTrap_evalSeq {m s L : ℕ} (hm : 2 ≤ m) (hs : 2 ≤ s) (hL : 2 ≤ L)
    (C : CSA (Fin m) (Fin s) L) (fs : List AffineMap)
    (hmem : ∀ f ∈ fs, f ∈ affineOfEdge m s L '' C.edges)
    {z : ℤ} (htrap : InTrap m s L z) :
    InTrap m s L (evalSeq fs z) := by
  induction fs generalizing z with
  | nil => exact htrap
  | cons f rest ih =>
    rw [evalSeq_cons]
    rcases hmem f (List.mem_cons_self ..) with ⟨e, _, rfl⟩
    exact ih (fun g hg => hmem g (List.mem_cons_of_mem _ hg)) (inTrap_step hm hs hL e htrap)

/-- Step 4: any mismatched edge `(q'', σ'') ≠ (q, σ)` immediately escapes into `T_- ∪ T_+`. -/
lemma affineOfEdge_mismatch_trap {m s L : ℕ} (hm : 2 ≤ m) (hs : 2 ≤ s) (hL : 2 ≤ L)
    (q'' : Fin m) (d : Fin L → Fin s) (e : Fin m × Fin s × Fin m × Fin s)
    (hmis : q'' ≠ e.1 ∨ d ⟨L - 1, by omega⟩ ≠ e.2.1) :
    InTrap m s L ((affineOfEdge m s L e).eval (encConf m s L (q'', d))) := by
  rw [affineOfEdge_eval_encConf hL q'' d e]
  set R : ℤ := (tapeVal m s L (csaRotTape d e.2.2.2) : ℤ)
  set M : ℤ := (slopeA m s : ℤ) * ((q''.val : ℤ) - (e.1.val : ℤ)) +
      ((digitC m (d ⟨L - 1, by omega⟩) : ℤ) - (digitC m e.2.1 : ℤ)) + (e.2.2.1.val : ℤ)
  have hR0 : 0 ≤ R := by positivity
  have hRW : R < (weightW m s L : ℤ) := by
    change (tapeVal m s L (csaRotTape d e.2.2.2) : ℤ) < (weightW m s L : ℤ)
    exact_mod_cast tapeVal_lt_weightW hm hs (csaRotTape d e.2.2.2)
  have ⟨_, ha_lo, _, ha16⟩ := slopeA_bounds hm hs
  have hWpos : (0 : ℤ) < (weightW m s L : ℤ) := by unfold weightW; positivity
  have ha_ge : ((s : ℤ) + 1) * ((m : ℤ) + 2) ≤ (slopeA m s : ℤ) := by
    unfold spacingD at ha_lo; exact_mod_cast ha_lo
  have hq'_le : (e.2.2.1.val : ℤ) ≤ (m : ℤ) - 1 := by
    have : e.2.2.1.val + 1 ≤ m := e.2.2.1.isLt; omega
  have hq'_ge : 0 ≤ (e.2.2.1.val : ℤ) := by positivity
  have hcd_le : (digitC m (d ⟨L - 1, by omega⟩) : ℤ) ≤ ((s : ℤ) - 1) * ((m : ℤ) + 2) := by
    unfold digitC spacingD
    have : (d ⟨L - 1, by omega⟩).val + 1 ≤ s := (d ⟨L - 1, by omega⟩).isLt
    zify at this ⊢; nlinarith
  have hce_le : (digitC m e.2.1 : ℤ) ≤ ((s : ℤ) - 1) * ((m : ℤ) + 2) := by
    unfold digitC spacingD
    have : e.2.1.val + 1 ≤ s := e.2.1.isLt
    zify at this ⊢; nlinarith
  have hcd_ge : 0 ≤ (digitC m (d ⟨L - 1, by omega⟩) : ℤ) := by positivity
  have hce_ge : 0 ≤ (digitC m e.2.1 : ℤ) := by positivity
  by_cases hqeq : q'' = e.1
  · have hσne : d ⟨L - 1, by omega⟩ ≠ e.2.1 := hmis.resolve_left (not_not.mpr hqeq)
    rcases lt_or_gt_of_ne (fun h => hσne (Fin.ext h)) with hlt | hgt
    · left
      have hdiff : (digitC m (d ⟨L - 1, by omega⟩) : ℤ) - (digitC m e.2.1 : ℤ) ≤ -((m : ℤ) + 2) := by
        unfold digitC spacingD
        have hltz : ((d ⟨L - 1, by omega⟩).val : ℤ) + 1 ≤ (e.2.1.val : ℤ) := by exact_mod_cast hlt
        push_cast; nlinarith
      have hM : M ≤ -2 := by dsimp [M]; rw [hqeq]; linarith
      nlinarith
    · right
      have hdiff : ((m : ℤ) + 2) ≤ (digitC m (d ⟨L - 1, by omega⟩) : ℤ) - (digitC m e.2.1 : ℤ) := by
        unfold digitC spacingD
        have hgtz : (e.2.1.val : ℤ) + 1 ≤ ((d ⟨L - 1, by omega⟩).val : ℤ) := by exact_mod_cast hgt
        push_cast; nlinarith
      have hM : (m : ℤ) + 1 ≤ M := by dsimp [M]; rw [hqeq]; linarith
      nlinarith
  · rcases lt_or_gt_of_ne (fun h => hqeq (Fin.ext h)) with hlt | hgt
    · left
      have hqdiff : (q''.val : ℤ) - (e.1.val : ℤ) ≤ -1 := by omega
      have hM : M ≤ -2 := by dsimp [M]; nlinarith
      nlinarith
    · right
      have hqdiff : 1 ≤ (q''.val : ℤ) - (e.1.val : ℤ) := by omega
      have hM : (m : ℤ) + 1 ≤ M := by dsimp [M]; nlinarith
      nlinarith

/-- **Lemma 3 (`PROOF.md` §3) + Corollary 1:**
    For any CSA `C` on `Fin m × (Fin L → Fin s)` (`m, s, L ≥ 2`, `C.s_init ≠ C.s_acc`),
    the uniform-slope (`a = 2^k ≥ 16`) stateless affine instance `(x, y, F)` satisfies
    exact equivalence across CSA reachability, `ReachNPos`, `ReachN`, `ReachZPos`, `ReachZ`,
    and `2 × 2` upper-triangular matrix vector reachability `UTMatReachPos`! -/
theorem lemma3_band_escape_iff {m s L : ℕ} (hm : 2 ≤ m) (hs : 2 ≤ s)
    (C : CSA (Fin m) (Fin s) L) (hinit_ne : C.s_init ≠ C.s_acc)
    (w : Fin L → Fin s) :
    let F : Set AffineMap := affineOfEdge m s L '' C.edges
    let x : ℤ := encConf m s L (C.s_init, w)
    let y : ℤ := encConf m s L (C.s_acc, fun _ => ⟨0, by omega⟩)
    (0 ≤ x ∧ 0 ≤ y ∧ x ≠ y) ∧
    (∀ f ∈ F, f.a = (slopeA m s : ℤ) ∧ 16 ≤ f.a ∧ (affineToUTMat f).det = (slopeA m s : ℤ)) ∧
    (CSAReach C (C.s_init, w) (C.s_acc, fun _ => ⟨0, by omega⟩) ↔ ReachNPos F x y) ∧
    (ReachNPos F x y ↔ ReachN F x y) ∧
    (ReachN F x y ↔ ReachZPos F x y) ∧
    (ReachZPos F x y ↔ ReachZ F x y) ∧
    (ReachZ F x y ↔ UTMatReachPos F x y) := by
  intro F x y
  have hL := C.hL
  have hx0 : 0 ≤ x := (encConf_bounds hm hs (C.s_init, w)).1
  have hy0 : 0 ≤ y := (encConf_bounds hm hs (C.s_acc, fun _ => ⟨0, by omega⟩)).1
  have hxy : x ≠ y := fun h => hinit_ne (congrArg Prod.fst (encConf_injective hm hs h))
  have ⟨_, _, _, ha16⟩ := slopeA_bounds hm hs
  have hslopes : ∀ f ∈ F, f.a = (slopeA m s : ℤ) ∧ 16 ≤ f.a ∧
      (affineToUTMat f).det = (slopeA m s : ℤ) := by
    rintro f ⟨e, _, rfl⟩
    exact ⟨rfl, by dsimp [affineOfEdge]; exact_mod_cast ha16, affineToUTMat_det _⟩
  have h12 : CSAReach C (C.s_init, w) (C.s_acc, fun _ => ⟨0, by omega⟩) → ReachNPos F x y := by
    rintro ⟨n, hn⟩
    have haux : ∀ (n : ℕ) (γ₁ γ₂ : Fin m × (Fin L → Fin s)),
        CSAReachN C n γ₁ γ₂ →
        ∃ fs : List AffineMap, fs.length = n ∧ (∀ f ∈ fs, f ∈ F) ∧
          AllNonneg fs (encConf m s L γ₁) ∧ evalSeq fs (encConf m s L γ₁) = encConf m s L γ₂ := by
      intro n γ₁ γ₂ hrun
      induction hrun with
      | refl γ =>
        exact ⟨[], rfl, (fun _ h => by cases h), (encConf_bounds hm hs γ).1, rfl⟩
      | @step k γa γb γc e he hstep _ ih =>
        rcases ih with ⟨fs, hlen, hmem, hnn, hev⟩
        refine ⟨affineOfEdge m s L e :: fs, by simp [hlen], ?_, ?_, ?_⟩
        · intro f hf
          rcases List.mem_cons.mp hf with rfl | hrest
          · exact ⟨e, he, rfl⟩
          · exact hmem f hrest
        · refine ⟨(encConf_bounds hm hs γa).1, ?_⟩
          rw [affineOfEdge_match hL hstep]; exact hnn
        · rw [evalSeq_cons, affineOfEdge_match hL hstep]; exact hev
    rcases haux n _ _ hn with ⟨fs, _, hmem, hnn, hev⟩
    have hne : fs ≠ [] := by
      intro hnil; subst hnil; exact hxy hev
    exact ⟨fs, hne, hmem, hnn, hev⟩
  have h23 : ReachNPos F x y → ReachN F x y := fun ⟨fs, _, hmem, hnn, hev⟩ => ⟨fs, hmem, hnn, hev⟩
  have h34 : ReachN F x y → ReachZPos F x y := fun ⟨fs, hmem, _, hev⟩ =>
    ⟨fs, fun hnil => hxy (by subst hnil; exact hev), hmem, hev⟩
  have h45 : ReachZPos F x y → ReachZ F x y := fun ⟨fs, _, hmem, hev⟩ => ⟨fs, hmem, hev⟩
  have h51 : ReachZ F x y → CSAReach C (C.s_init, w) (C.s_acc, fun _ => ⟨0, by omega⟩) := by
    rintro ⟨fs, hmem, hev⟩
    have haux : ∀ (fs : List AffineMap) (γ : Fin m × (Fin L → Fin s)),
        (∀ f ∈ fs, f ∈ F) →
        evalSeq fs (encConf m s L γ) = y →
        CSAReach C γ (C.s_acc, fun _ => ⟨0, by omega⟩) := by
      intro fs
      induction fs with
      | nil =>
        intro γ _ hev0
        have hEq := encConf_injective hm hs hev0
        rw [hEq]; exact ⟨0, CSAReachN.refl _⟩
      | cons f rest ih =>
        intro γ hmf hevc
        rw [evalSeq_cons] at hevc
        rcases hmf f (List.mem_cons_self ..) with ⟨e, he, rfl⟩
        rcases γ with ⟨q'', d⟩
        by_cases hmatch : q'' = e.1 ∧ d ⟨L - 1, by omega⟩ = e.2.1
        · have hstep : csaStepEdge hL e (q'', d) (e.2.2.1, csaRotTape d e.2.2.2) :=
            ⟨hmatch.1, hmatch.2, rfl⟩
          rw [affineOfEdge_match hL hstep] at hevc
          rcases ih (e.2.2.1, csaRotTape d e.2.2.2)
              (fun g hg => hmf g (List.mem_cons_of_mem _ hg)) hevc with ⟨k, hk⟩
          exact ⟨k + 1, CSAReachN.step he hstep hk⟩
        · exfalso
          have hmis : q'' ≠ e.1 ∨ d ⟨L - 1, by omega⟩ ≠ e.2.1 := by
            by_cases h1 : q'' = e.1
            · exact Or.inr fun h2 => hmatch ⟨h1, h2⟩
            · exact Or.inl h1
          have htrap1 := affineOfEdge_mismatch_trap hm hs hL q'' d e hmis
          have htrap_end := inTrap_evalSeq hm hs hL C rest
            (fun g hg => hmf g (List.mem_cons_of_mem _ hg)) htrap1
          rw [hevc] at htrap_end
          exact not_inTrap_encConf hm hs (C.s_acc, fun _ => ⟨0, by omega⟩) htrap_end
    exact haux fs (C.s_init, w) hmem hev
  have h54 : ReachZ F x y → ReachZPos F x y := fun ⟨fs, hmem, hev⟩ =>
    ⟨fs, fun hnil => hxy (by subst hnil; exact hev), hmem, hev⟩
  exact ⟨⟨hx0, hy0, hxy⟩, hslopes,
    ⟨h12, fun h => h51 (h45 (h34 (h23 h)))⟩,
    ⟨h23, fun h => h12 (h51 (h45 (h34 h)))⟩,
    ⟨h34, fun h => h23 (h12 (h51 (h45 h)))⟩,
    ⟨h45, h54⟩,
    ⟨fun h => (utMatReachPos_iff_reachZPos F x y).mpr (h54 h),
     fun h => h45 ((utMatReachPos_iff_reachZPos F x y).mp h)⟩⟩

/-! ## Section 5: End-to-End Composition (Theorem 1 + Corollary 1) -/

/-- Standalone bound on `|(affineOfEdge m s L e).b|` (keeps `theorem_fremont_end_to_end` fast). -/
lemma affineOfEdge_b_abs_le {m s L : ℕ} (hm : 2 ≤ m) (hs : 2 ≤ s)
    (e : Fin m × Fin s × Fin m × Fin s) :
    |(affineOfEdge m s L e).b| ≤ ((m + 2 : ℕ) : ℤ) * (2 ^ slopeExp m s : ℤ) ^ (L + 1) := by
  have ⟨_, hle, _, ha16⟩ := slopeA_bounds hm hs
  dsimp [affineOfEdge]
  have hq1 : (e.1.val : ℤ) ≤ m - 1 := by have := e.1.isLt; omega
  have hq2 : (e.2.2.1.val : ℤ) ≤ m - 1 := by have := e.2.2.1.isLt; omega
  have hc1 : (digitC m e.2.1 : ℤ) < (slopeA m s : ℤ) := by exact_mod_cast digitC_lt_slopeA hm hs e.2.1
  have hc2 : (digitC m e.2.2.2 : ℤ) < (slopeA m s : ℤ) := by exact_mod_cast digitC_lt_slopeA hm hs e.2.2.2
  have hWz : (1 : ℤ) ≤ (weightW m s L : ℤ) := by exact_mod_cast Nat.one_le_pow L (slopeA m s) (by omega)
  have ha_z : (16 : ℤ) ≤ (slopeA m s : ℤ) := by exact_mod_cast ha16
  have hm_z : (m : ℤ) < (slopeA m s : ℤ) := by
    unfold spacingD at hle; exact_mod_cast (by nlinarith : m < slopeA m s)
  have hcoeff_lo : -((m : ℤ) * (slopeA m s : ℤ)) ≤
      (e.1.val : ℤ) * (slopeA m s : ℤ) + (digitC m e.2.1 : ℤ) - (e.2.2.1.val : ℤ) := by nlinarith
  have hcoeff_hi : (e.1.val : ℤ) * (slopeA m s : ℤ) + (digitC m e.2.1 : ℤ) - (e.2.2.1.val : ℤ) ≤
      ((m : ℤ) + 1) * (slopeA m s : ℤ) := by nlinarith
  have hmul_lo := mul_le_mul_of_nonneg_right hcoeff_lo (by linarith : 0 ≤ (weightW m s L : ℤ))
  have hmul_hi := mul_le_mul_of_nonneg_right hcoeff_hi (by linarith : 0 ≤ (weightW m s L : ℤ))
  have hc2_le : (digitC m e.2.2.2 : ℤ) ≤ (slopeA m s : ℤ) * (weightW m s L : ℤ) := by nlinarith
  have hpow_eq : (2 ^ slopeExp m s : ℤ) ^ (L + 1) = (slopeA m s : ℤ) * (weightW m s L : ℤ) := by
    rw [pow_succ']; simp [slopeA, weightW]
  rw [hpow_eq, abs_le]
  constructor <;> linarith

/-- **Main Theorem (`targets/fremont-1304.2639-affine-reach-z`, Theorem 1 + Corollary 1):**
    For **every** finite deterministic LBA `M = (Q0, Alph, L0, blank, q0, qacc, δ)` (`[Fintype Q0]`,
    `[DecidableEq Q0]`, `2 ≤ |Alph|`) and every input tape `w : Fin M.L0 → Alph`, there exist an explicit
    uniform power-of-two slope `a = 2^k ≥ 16`, nonnegative integers `x ≠ y`, and a finite set of
    affine maps `F` (all with slope `a` and matrix determinant `a`) such that:
    `M.Accepts w ↔ ReachNPos F x y ↔ ReachN F x y ↔ ReachZPos F x y ↔ ReachZ F x y ↔ UTMatReachPos F x y`. -/
theorem theorem_fremont_end_to_end {Q0 Alph : Type*} [Fintype Q0] [DecidableEq Q0]
    [Fintype Alph] [DecidableEq Alph] (hAlph : 2 ≤ Fintype.card Alph)
    (M : DetLBA Q0 Alph) (w : Fin M.L0 → Alph) :
    ∃ (k : ℕ) (x y : ℤ) (Ffin : Finset AffineMap),
      let F : Set AffineMap := (Ffin : Set AffineMap)
      let L := max M.L0 2
      let mBound := ((Fintype.card Q0 + 2) * L + 1) * L
      4 ≤ k ∧
      2 ^ k < 2 * (Fintype.card Alph + 1) * (mBound + 2) ∧
      Ffin.card ≤ mBound * Fintype.card Alph * mBound * Fintype.card Alph ∧
      0 ≤ x ∧ x < (mBound : ℤ) * (2 ^ k : ℤ) ^ L ∧
      0 ≤ y ∧ y < (mBound : ℤ) * (2 ^ k : ℤ) ^ L ∧
      x ≠ y ∧
      (∀ f ∈ F, f.a = (2 ^ k : ℤ) ∧ (affineToUTMat f).det = (2 ^ k : ℤ) ∧
        |f.b| ≤ ((mBound + 2 : ℕ) : ℤ) * (2 ^ k : ℤ) ^ (L + 1)) ∧
      (M.Accepts w ↔ ReachNPos F x y) ∧
      (M.Accepts w ↔ ReachN F x y) ∧
      (M.Accepts w ↔ ReachZPos F x y) ∧
      (M.Accepts w ↔ ReachZ F x y) ∧
      (M.Accepts w ↔ UTMatReachPos F x y) := by
  classical
  let M1 := normLBA M
  have hL : 2 ≤ M1.L0 := le_max_right _ _
  let C0 := csaOfLBA M1 hL
  let Q1 := NormState Q0 M.qacc M.L0 (max M.L0 2)
  let eQ : Q1 × Fin M1.L0 ≃ Fin (Fintype.card (Q1 × Fin M1.L0)) := Fintype.equivFin _
  let s := Fintype.card Alph
  let eAlph0 : Alph ≃ Fin s := Fintype.equivFin Alph
  let eAlph : Alph ≃ Fin s := eAlph0.trans (Equiv.swap (eAlph0 M.blank) ⟨0, by omega⟩)
  have hblank0 : eAlph M.blank = ⟨0, by omega⟩ := by
    simp [eAlph]
  let m := Fintype.card (Q1 × Fin M1.L0)
  have hm : 2 ≤ m := by
    have hne : C0.s_init ≠ C0.s_acc := fun h => normLBA_q0_ne_qacc M (congrArg Prod.fst h)
    have hcard : 2 ≤ Fintype.card (Q1 × Fin M1.L0) :=
      Fintype.one_lt_card_iff.mpr ⟨C0.s_init, C0.s_acc, hne⟩
    exact hcard
  have hQ1_le : Fintype.card Q1 ≤ (Fintype.card Q0 + 2) * max M.L0 2 + 1 := by
    have heq := Fintype.card_congr (normStateEquiv Q0 M.qacc M.L0 (max M.L0 2))
    simp only [Fintype.card_sum, Fintype.card_prod, Fintype.card_fin, Fintype.card_unit] at heq
    have hsub : Fintype.card {q : Q0 // q ≠ M.qacc} ≤ Fintype.card Q0 := Fintype.card_subtype_le _
    have hL0_le : M.L0 ≤ max M.L0 2 := le_max_left _ _
    have hmul : Fintype.card {q : Q0 // q ≠ M.qacc} * M.L0 ≤ Fintype.card Q0 * max M.L0 2 :=
      Nat.mul_le_mul hsub hL0_le
    dsimp [Q1]; rw [heq]; nlinarith
  have hm_le : m ≤ ((Fintype.card Q0 + 2) * max M.L0 2 + 1) * max M.L0 2 := by
    have : m = Fintype.card Q1 * max M.L0 2 := by
      dsimp only [m]; rw [Fintype.card_prod, Fintype.card_fin]; rfl
    rw [this]; exact Nat.mul_le_mul_right _ hQ1_le
  let Cfin : CSA (Fin m) (Fin s) M1.L0 :=
    { hL := hL
      s_init := eQ C0.s_init
      s_acc := eQ C0.s_acc
      edges := (fun e => (eQ e.1, eAlph e.2.1, eQ e.2.2.1, eAlph e.2.2.2)) '' C0.edges }
  have hinit_ne : Cfin.s_init ≠ Cfin.s_acc := by
    intro h
    exact normLBA_q0_ne_qacc M (congrArg Prod.fst (eQ.injective h))
  let w0 : Fin M1.L0 → Fin s := fun j => eAlph (cyclicBuf hL ⟨0, by omega⟩ (padTape M.blank w) j)
  have hcsa_equiv :
      CSAReach C0 (C0.s_init, cyclicBuf hL ⟨0, by omega⟩ (padTape M.blank w))
        (C0.s_acc, fun _ => M.blank) ↔
      CSAReach Cfin (Cfin.s_init, w0) (Cfin.s_acc, fun _ => ⟨0, by omega⟩) := by
    have hrot_comm : ∀ (d : Fin M1.L0 → Alph) (σ' : Alph),
        (fun j => eAlph (csaRotTape d σ' j)) = csaRotTape (fun j => eAlph (d j)) (eAlph σ') := by
      intro d σ'; funext j; simp only [csaRotTape]; split_ifs <;> rfl
    constructor
    · rintro ⟨n, hn⟩
      suffices ∀ (n : ℕ) (γ₁ γ₂ : (Q1 × Fin M1.L0) × (Fin M1.L0 → Alph)),
          CSAReachN C0 n γ₁ γ₂ →
          CSAReachN Cfin n (eQ γ₁.1, fun j => eAlph (γ₁.2 j)) (eQ γ₂.1, fun j => eAlph (γ₂.2 j)) by
        have h := this n _ _ hn
        have hblank_fun : (fun _ : Fin M1.L0 => eAlph M.blank) = (fun _ => ⟨0, by omega⟩) := by
          funext _; exact hblank0
        rw [hblank_fun] at h
        exact ⟨n, h⟩
      intro n γ₁ γ₂ hrun
      induction hrun with
      | refl γ => exact CSAReachN.refl _
      | @step k γa γb γc e he hstep _ ih =>
        rcases hstep with ⟨hq, hσ, rfl⟩
        refine CSAReachN.step ⟨e, he, rfl⟩ ⟨congrArg eQ hq, congrArg eAlph hσ, ?_⟩ ih
        exact Prod.ext rfl (hrot_comm γa.2 e.2.2.2)
    · rintro ⟨n, hn⟩
      suffices ∀ (n : ℕ) (δ₁ δ₂ : Fin m × (Fin M1.L0 → Fin s)),
          CSAReachN Cfin n δ₁ δ₂ →
          CSAReachN C0 n (eQ.symm δ₁.1, fun j => eAlph.symm (δ₁.2 j))
            (eQ.symm δ₂.1, fun j => eAlph.symm (δ₂.2 j)) by
        have h := this n _ _ hn
        have h1 : (eQ.symm Cfin.s_init, fun j => eAlph.symm (w0 j)) =
            (C0.s_init, cyclicBuf hL ⟨0, by omega⟩ (padTape M.blank w)) := by
          refine Prod.ext (eQ.symm_apply_apply _) ?_
          funext j; exact eAlph.symm_apply_apply _
        have h2 : (eQ.symm Cfin.s_acc, fun _ : Fin M1.L0 => eAlph.symm ⟨0, by omega⟩) =
            (C0.s_acc, fun _ => M.blank) := by
          refine Prod.ext (eQ.symm_apply_apply _) ?_
          funext _; rw [← hblank0, eAlph.symm_apply_apply]
        rw [h1, h2] at h
        exact ⟨n, h⟩
      intro n δ₁ δ₂ hrun
      induction hrun with
      | refl δ => exact CSAReachN.refl _
      | @step k δa δb δc ef he hstep _ ih =>
        rcases he with ⟨e, he0, rfl⟩
        rcases hstep with ⟨hq, hσ, rfl⟩
        have hq' : eQ.symm δa.1 = e.1 := by rw [hq, eQ.symm_apply_apply]
        have hσ' : eAlph.symm (δa.2 ⟨M1.L0 - 1, by omega⟩) = e.2.1 := by rw [hσ, eAlph.symm_apply_apply]
        have hrot' : (fun j => eAlph.symm (csaRotTape δa.2 (eAlph e.2.2.2) j)) =
            csaRotTape (fun j => eAlph.symm (δa.2 j)) e.2.2.2 := by
          funext j; simp only [csaRotTape]; split_ifs
          · exact eAlph.symm_apply_apply _
          · rfl
        refine CSAReachN.step he0 ⟨hq', hσ', ?_⟩ ih
        exact Prod.ext (eQ.symm_apply_apply _) hrot'
  have h1 := lemma1_cleanup_iff M w
  have h2 := lemma2_lba_to_csa_iff M1 hL headOfNormState
    (normLBA_head_q0 M) (normLBA_head_qacc M) (normLBA_head_consistent M) (padTape M.blank w)
  have h3 := lemma3_band_escape_iff hm hAlph Cfin hinit_ne w0
  have ⟨hk4, _, ha_lt, _⟩ := slopeA_bounds hm hAlph
  let Ffin : Finset AffineMap :=
    (Finset.univ.filter (fun e : Fin m × Fin s × Fin m × Fin s => e ∈ Cfin.edges)).image
      (affineOfEdge m s M1.L0)
  have hFfin_coe : (Ffin : Set AffineMap) = affineOfEdge m s M1.L0 '' Cfin.edges := by
    ext f; simp [Ffin]
  have hFfin_card : Ffin.card ≤
      (((Fintype.card Q0 + 2) * max M.L0 2 + 1) * max M.L0 2) * s *
      (((Fintype.card Q0 + 2) * max M.L0 2 + 1) * max M.L0 2) * s := by
    calc Ffin.card
        ≤ (Finset.univ : Finset (Fin m × Fin s × Fin m × Fin s)).card :=
          Finset.card_image_le.trans (Finset.card_le_card (Finset.filter_subset _ _))
      _ = m * s * m * s := by simp [Fintype.card_prod, Fintype.card_fin, mul_assoc]
      _ ≤ _ := Nat.mul_le_mul_right s (Nat.mul_le_mul (Nat.mul_le_mul_right s hm_le) hm_le)
  have ha_lt_bound : 2 ^ slopeExp m s <
      2 * (s + 1) * (((Fintype.card Q0 + 2) * max M.L0 2 + 1) * max M.L0 2 + 2) := by
    have h1 : 2 ^ slopeExp m s < 2 * ((s + 1) * (m + 2)) := ha_lt
    have h2 : (s + 1) * (m + 2) ≤
        (s + 1) * (((Fintype.card Q0 + 2) * max M.L0 2 + 1) * max M.L0 2 + 2) :=
      Nat.mul_le_mul_left _ (by omega)
    rw [mul_assoc]
    exact lt_of_lt_of_le h1 (Nat.mul_le_mul_left 2 h2)
  have hW_eq : (weightW m s M1.L0 : ℤ) = (2 ^ slopeExp m s : ℤ) ^ max M.L0 2 := by
    simp [weightW, slopeA, M1, normLBA]
  have hx_lt : encConf m s M1.L0 (Cfin.s_init, w0) <
      ((((Fintype.card Q0 + 2) * max M.L0 2 + 1) * max M.L0 2 : ℕ) : ℤ) *
        (2 ^ slopeExp m s : ℤ) ^ max M.L0 2 := by
    have hb := (encConf_bounds hm hAlph (Cfin.s_init, w0)).2
    rw [hW_eq] at hb
    exact lt_of_lt_of_le hb (mul_le_mul_of_nonneg_right (by exact_mod_cast hm_le) (by positivity))
  have hy_lt : encConf m s M1.L0 (Cfin.s_acc, fun _ => ⟨0, by omega⟩) <
      ((((Fintype.card Q0 + 2) * max M.L0 2 + 1) * max M.L0 2 : ℕ) : ℤ) *
        (2 ^ slopeExp m s : ℤ) ^ max M.L0 2 := by
    have hb := (encConf_bounds (L := M1.L0) hm hAlph (Cfin.s_acc, fun _ => ⟨0, by omega⟩)).2
    rw [hW_eq] at hb
    exact lt_of_lt_of_le hb (mul_le_mul_of_nonneg_right (by exact_mod_cast hm_le) (by positivity))
  refine ⟨slopeExp m s, encConf m s M1.L0 (Cfin.s_init, w0),
          encConf m s M1.L0 (Cfin.s_acc, fun _ => ⟨0, by omega⟩),
          Ffin,
          hk4, ha_lt_bound, hFfin_card,
          h3.1.1, hx_lt, h3.1.2.1, hy_lt, h3.1.2.2, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro f hf
    rw [hFfin_coe] at hf
    have ⟨ha, _, hdet⟩ := h3.2.1 f hf
    refine ⟨ha, hdet, ?_⟩
    rcases hf with ⟨e, _, rfl⟩
    have hb := affineOfEdge_b_abs_le (L := M1.L0) hm hAlph e
    have hm_b : ((m + 2 : ℕ) : ℤ) ≤
        ((((Fintype.card Q0 + 2) * max M.L0 2 + 1) * max M.L0 2 + 2 : ℕ) : ℤ) := by
      exact_mod_cast (by omega : m + 2 ≤ ((Fintype.card Q0 + 2) * max M.L0 2 + 1) * max M.L0 2 + 2)
    exact hb.trans (mul_le_mul_of_nonneg_right hm_b (by positivity))
  · rw [hFfin_coe]; exact h1.trans (h2.trans (hcsa_equiv.trans h3.2.2.1))
  · rw [hFfin_coe]; exact h1.trans (h2.trans (hcsa_equiv.trans (h3.2.2.1.trans h3.2.2.2.1)))
  · rw [hFfin_coe]; exact h1.trans (h2.trans (hcsa_equiv.trans (h3.2.2.1.trans (h3.2.2.2.1.trans h3.2.2.2.2.1))))
  · rw [hFfin_coe]; exact h1.trans (h2.trans (hcsa_equiv.trans
      (h3.2.2.1.trans (h3.2.2.2.1.trans (h3.2.2.2.2.1.trans h3.2.2.2.2.2.1)))))
  · rw [hFfin_coe]; exact h1.trans (h2.trans (hcsa_equiv.trans
      (h3.2.2.1.trans (h3.2.2.2.1.trans (h3.2.2.2.2.1.trans
        (h3.2.2.2.2.2.1.trans h3.2.2.2.2.2.2))))))

end OpenMath.Fremont13042639AffineReachZ
