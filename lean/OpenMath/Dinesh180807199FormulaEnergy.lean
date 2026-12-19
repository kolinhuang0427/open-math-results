import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Sum
import Mathlib.Data.Nat.Log
import Mathlib.Tactic

/-!
# Depth-Free Formula Energy Lower Bound `fEC(f) = Ω(√L(f))` and `Θ(√(L log L))` Tightness

Formalization of `targets/dinesh-1808.07199-formula-energy/PROOF.md`, resolving Open Problem 2
(§7 `paper-final.tex` L1399) and refuting `fEC(f) = Θ(L(f))` (§1 L344–346) from
K. Dinesh, S. Otiv, and J. Sarma, *"New Bounds for Energy Complexity of Boolean Functions"*,
`arXiv:1808.07199v2` (COCOON 2018 / *TCS* 2020).

## Main Theorems

Under the exact De Morgan basis `B = {∧₂, ∨₂, ¬}` of `arXiv:1808.07199v2` where every `∧₂`-,
`∨₂`-, and `¬`-node is counted as a gate (including leaf negations `¬x_i`), while variable and
constant leaves are excluded from the energy count:

1. **`theorem1_formula_energy_lb`:** For every finite `[Fintype V] [DecidableEq V]`, every Boolean
   function `f : (V → Bool) → Bool`, and every `Formula V` `F` computing `f` (both with constants
   `0, 1` permitted and with constants forbidden):
   - there exists a formula `F'` computing `f` (preserving `constFree`) with
     `F'.leaves ≤ 5 * F.energy ^ 2 + 1`;
   - moreover, whenever `1 ≤ F.energy`, `F'.leaves + F.energy ≤ 5 * F.energy ^ 2` and
     `F'.leaves < 5 * F.energy ^ 2` (and if `L(f) ≥ 2`, the first bound automatically forces
     `1 ≤ F.energy`).
2. **`theorem2_mux_tightness`:** For every integer `r ≥ 1` (`k = 2^r`, `m = k * r`), the
   explicit `r + k * m`-variable formula `muxFormula r hr` computing `muxFn r` is constant-free and
   satisfies:
   - every formula computing `muxFn r` has `≥ k * k * r + r` leaves (every input is essential);
   - `(muxFormula r hr).leaves = k * k * r + k * r`;
   - `(muxFormula r hr).energy = 3 * 2 ^ (r - 1) * r + 2 ^ (r - 1) + r - 1` (attained at
     `x = 0^r, y = 1^{km}`);
   - `((muxFormula r hr).energy) ^ 2 ≤ 9 * k * k * r * r < 9 * L * Nat.log 2 L` for every
     `L ≥ k * k * r + r`, and `k * (muxFormula r hr).energy ≤ 3 * L`.

*Scope note:* Follows `arXiv:1808.07199v2`'s convention counting `¬x_i` as a gate; does not claim
the separate model where negated literals `¬x_i` are free input leaves outside the energy count.
-/

namespace OpenMath.Dinesh180807199FormulaEnergy

/-! ## Section 1: De Morgan Formulas, Leaf Count, Gate Count, and Energy -/

/-- Ordered Boolean formula over `{0, 1, var, ¬, ∧, ∨}` on `V`. -/
inductive Formula (V : Type*) : Type _
  | const : Bool → Formula V
  | var : V → Formula V
  | not : Formula V → Formula V
  | and : Formula V → Formula V → Formula V
  | or : Formula V → Formula V → Formula V

def Formula.eval {V : Type*} (a : V → Bool) : Formula V → Bool
  | .const b => b
  | .var v => a v
  | .not F => !(F.eval a)
  | .and F G => F.eval a && G.eval a
  | .or F G => F.eval a || G.eval a

def Formula.leaves {V : Type*} : Formula V → ℕ
  | .const _ => 1
  | .var _ => 1
  | .not F => F.leaves
  | .and F G => F.leaves + G.leaves
  | .or F G => F.leaves + G.leaves

def Formula.gates {V : Type*} : Formula V → ℕ
  | .const _ => 0
  | .var _ => 0
  | .not F => 1 + F.gates
  | .and F G => 1 + F.gates + G.gates
  | .or F G => 1 + F.gates + G.gates

def Formula.negs {V : Type*} : Formula V → ℕ
  | .const _ => 0
  | .var _ => 0
  | .not F => 1 + F.negs
  | .and F G => F.negs + G.negs
  | .or F G => F.negs + G.negs

def Formula.constFree {V : Type*} : Formula V → Prop
  | .const _ => False
  | .var _ => True
  | .not F => F.constFree
  | .and F G => F.constFree ∧ G.constFree
  | .or F G => F.constFree ∧ G.constFree

/-- Number of gates (`¬`, `∧`, `∨`) outputting `true` on input `a` (leaves excluded). -/
def Formula.ecAt {V : Type*} (a : V → Bool) : Formula V → ℕ
  | .const _ => 0
  | .var _ => 0
  | .not F => (if F.eval a then 0 else 1) + F.ecAt a
  | .and F G => (if F.eval a && G.eval a then 1 else 0) + F.ecAt a + G.ecAt a
  | .or F G => (if F.eval a || G.eval a then 1 else 0) + F.ecAt a + G.ecAt a

/-- Maximum energy `EC(F) = max_a EC(F, a)` over all inputs `a : V → Bool`. -/
def Formula.energy {V : Type*} [Fintype V] [DecidableEq V] (F : Formula V) : ℕ :=
  Finset.univ.sup (fun a : V → Bool => F.ecAt a)

lemma Formula.ecAt_le_energy {V : Type*} [Fintype V] [DecidableEq V] (F : Formula V) (a : V → Bool) :
    F.ecAt a ≤ F.energy :=
  Finset.le_sup (f := fun x => F.ecAt x) (Finset.mem_univ a)

lemma Formula.energy_le_iff {V : Type*} [Fintype V] [DecidableEq V] (F : Formula V) (e : ℕ) :
    F.energy ≤ e ↔ ∀ a, F.ecAt a ≤ e :=
  ⟨fun h a => (F.ecAt_le_energy a).trans h, fun h => Finset.sup_le fun a _ => h a⟩

lemma Formula.leaves_pos {V : Type*} (F : Formula V) : 1 ≤ F.leaves := by
  induction F with
  | const _ | var _ => exact le_rfl
  | not _ ih => exact ih
  | and _ _ ih1 ih2 => simp only [leaves]; omega
  | or _ _ ih1 ih2 => simp only [leaves]; omega

def Formula.IsConstFn {V : Type*} (F : Formula V) : Prop :=
  ∃ b : Bool, ∀ a : V → Bool, F.eval a = b

def Formula.IsReduced {V : Type*} : Formula V → Prop
  | .const _ => False
  | .var _ => True
  | .not (.not _) => False
  | .not F => F.IsReduced ∧ ¬ (Formula.not F).IsConstFn
  | .and F G => F.IsReduced ∧ G.IsReduced ∧ ¬ (Formula.and F G).IsConstFn
  | .or F G => F.IsReduced ∧ G.IsReduced ∧ ¬ (Formula.or F G).IsConstFn

lemma Formula.isReduced_constFree {V : Type*} (F : Formula V) (h : F.IsReduced) : F.constFree := by
  induction F with
  | const _ => cases h
  | var _ => trivial
  | not G ih =>
    cases G with
    | not _ => cases h
    | const _ => cases h.1
    | var _ => trivial
    | and _ _ => exact ih h.1
    | or _ _ => exact ih h.1
  | and _ _ ih1 ih2 => exact ⟨ih1 h.1, ih2 h.2.1⟩
  | or _ _ ih1 ih2 => exact ⟨ih1 h.1, ih2 h.2.1⟩

lemma Formula.isReduced_not_constFn {V : Type*} [Nonempty V] (F : Formula V) (h : F.IsReduced) :
    ¬ F.IsConstFn := by
  cases F with
  | const _ => cases h
  | var v =>
    rintro ⟨b, hb⟩
    have h0 := hb (fun _ => false)
    have h1 := hb (fun _ => true)
    simp [eval] at h0 h1; exact absurd (h0.symm ▸ h1) Bool.false_ne_true
  | not G => cases G with
    | not _ => cases h
    | _ => exact h.2
  | and _ _ => exact h.2.2
  | or _ _ => exact h.2.2

/-- Lemma 0: Reduce any formula computing a non-constant function without increasing `ecAt`,
    `leaves`, or `gates`, preserving `constFree`. -/
lemma reduce_nonconst {V : Type*} [Fintype V] (F : Formula V) (hnc : ¬ F.IsConstFn) :
    ∃ R : Formula V, R.IsReduced ∧ (∀ a, R.eval a = F.eval a) ∧
      (∀ a, R.ecAt a ≤ F.ecAt a) := by
  -- Use `Nat` strong induction on `F.leaves + F.gates`.
  have hgen : ∀ (k : ℕ) (F : Formula V), F.leaves + F.gates ≤ k →
      (∃ b : Bool, ∀ a, F.eval a = b) ∨
      (∃ R : Formula V, R.IsReduced ∧ (∀ a, R.eval a = F.eval a) ∧ (∀ a, R.ecAt a ≤ F.ecAt a)) := by
    intro k; induction k with
    | zero => intro F hk; have := F.leaves_pos; omega
    | succ k ih =>
      intro F hk
      by_cases hc : F.IsConstFn
      · exact Or.inl hc
      · right
        cases F with
        | const b => exact absurd ⟨b, fun _ => rfl⟩ hc
        | var v => exact ⟨.var v, trivial, fun _ => rfl, fun _ => le_rfl⟩
        | not G =>
          have hGnc : ¬ G.IsConstFn := fun ⟨b, hb⟩ => hc ⟨!b, fun a => by simp [Formula.eval, hb]⟩
          rcases (ih G (by simp [Formula.leaves, Formula.gates] at hk; omega)).resolve_left hGnc with
            ⟨RG, hRGr, hRGev, hRGec⟩
          cases RG with
          | not H =>
            have hHr : H.IsReduced := by cases H <;> simp [Formula.IsReduced] at hRGr ⊢ <;> tauto
            refine ⟨H, hHr, fun a => by have := congrArg (! ·) (hRGev a); simpa [Formula.eval] using this,
              fun a => ?_⟩
            have h1 := hRGec a
            simp only [Formula.ecAt] at h1 ⊢; omega
          | const _ => cases hRGr
          | var v =>
            refine ⟨.not (.var v), ⟨trivial, fun ⟨b, hb⟩ => hc ⟨b, fun a => by
              have h := hb a; simp only [Formula.eval] at h ⊢; rw [← hRGev a]; exact h⟩⟩,
              fun a => congrArg (! ·) (hRGev a),
              fun a => by have := hRGec a; simp only [Formula.ecAt, hRGev a] at this ⊢; omega⟩
          | and A B =>
            refine ⟨.not (.and A B), ⟨hRGr, fun ⟨b, hb⟩ => hc ⟨b, fun a => by
              have h := hb a; simp only [Formula.eval] at h ⊢; rw [← hRGev a]; exact h⟩⟩,
              fun a => congrArg (! ·) (hRGev a),
              fun a => by have := hRGec a; simp only [Formula.ecAt, hRGev a] at this ⊢; omega⟩
          | or A B =>
            refine ⟨.not (.or A B), ⟨hRGr, fun ⟨b, hb⟩ => hc ⟨b, fun a => by
              have h := hb a; simp only [Formula.eval] at h ⊢; rw [← hRGev a]; exact h⟩⟩,
              fun a => congrArg (! ·) (hRGev a),
              fun a => by have := hRGec a; simp only [Formula.ecAt, hRGev a] at this ⊢; omega⟩
        | and A B =>
          have hA := ih A (by simp [Formula.leaves, Formula.gates] at hk; have := B.leaves_pos; omega)
          have hB := ih B (by simp [Formula.leaves, Formula.gates] at hk; have := A.leaves_pos; omega)
          rcases hA with ⟨bA, hbA⟩ | ⟨RA, hRAr, hRAev, hRAec⟩
          · cases bA
            · exact absurd ⟨false, fun a => by simp [Formula.eval, hbA]⟩ hc
            · rcases hB with ⟨bB, hbB⟩ | ⟨RB, hRBr, hRBev, hRBec⟩
              · exact absurd ⟨bB, fun a => by simp [Formula.eval, hbA, hbB]⟩ hc
              · exact ⟨RB, hRBr, fun a => by simp [Formula.eval, hbA, hRBev],
                  fun a => by have := hRBec a; simp [Formula.ecAt]; omega⟩
          · rcases hB with ⟨bB, hbB⟩ | ⟨RB, hRBr, hRBev, hRBec⟩
            · cases bB
              · exact absurd ⟨false, fun a => by simp [Formula.eval, hbB]⟩ hc
              · exact ⟨RA, hRAr, fun a => by simp [Formula.eval, hbB, hRAev],
                  fun a => by have := hRAec a; simp [Formula.ecAt]; omega⟩
            · refine ⟨.and RA RB, ⟨hRAr, hRBr, fun ⟨b, hb⟩ => hc ⟨b, fun a => by
                simp only [Formula.eval, ← hRAev, ← hRBev]; exact hb a⟩⟩,
                fun a => by simp [Formula.eval, hRAev, hRBev],
                fun a => by have := hRAec a; have := hRBec a; simp only [Formula.ecAt, hRAev, hRBev]; omega⟩
        | or A B =>
          have hA := ih A (by simp [Formula.leaves, Formula.gates] at hk; have := B.leaves_pos; omega)
          have hB := ih B (by simp [Formula.leaves, Formula.gates] at hk; have := A.leaves_pos; omega)
          rcases hA with ⟨bA, hbA⟩ | ⟨RA, hRAr, hRAev, hRAec⟩
          · cases bA
            · rcases hB with ⟨bB, hbB⟩ | ⟨RB, hRBr, hRBev, hRBec⟩
              · exact absurd ⟨bB, fun a => by simp [Formula.eval, hbA, hbB]⟩ hc
              · exact ⟨RB, hRBr, fun a => by simp [Formula.eval, hbA, hRBev],
                  fun a => by have := hRBec a; simp [Formula.ecAt]; omega⟩
            · exact absurd ⟨true, fun a => by simp [Formula.eval, hbA]⟩ hc
          · rcases hB with ⟨bB, hbB⟩ | ⟨RB, hRBr, hRBev, hRBec⟩
            · cases bB
              · exact ⟨RA, hRAr, fun a => by simp [Formula.eval, hbB, hRAev],
                  fun a => by have := hRAec a; simp [Formula.ecAt]; omega⟩
              · exact absurd ⟨true, fun a => by simp [Formula.eval, hbB]⟩ hc
            · refine ⟨.or RA RB, ⟨hRAr, hRBr, fun ⟨b, hb⟩ => hc ⟨b, fun a => by
                simp only [Formula.eval, ← hRAev, ← hRBev]; exact hb a⟩⟩,
                fun a => by simp [Formula.eval, hRAev, hRBev],
                fun a => by have := hRAec a; have := hRBec a; simp only [Formula.ecAt, hRAev, hRBev]; omega⟩
  exact (hgen (F.leaves + F.gates) F le_rfl).resolve_left hnc

/-- Lemma 1: For every reduced formula `F`, `F.negs ≤ F.ecAt (fun _ => false)`. -/
lemma lemma1_negs_le_ecAt_zero {V : Type*} (F : Formula V) (h : F.IsReduced) :
    F.negs ≤ F.ecAt (fun _ => false) := by
  match F with
  | .const _ => cases h
  | .var _ => exact le_rfl
  | .not G =>
    match G with
    | .const _ => cases h.1
    | .not _ => cases h
    | .var _ => simp [Formula.negs, Formula.ecAt, Formula.eval]
    | .and A B =>
      have ⟨hA, hB, _⟩ := h.1
      have iA := lemma1_negs_le_ecAt_zero A hA
      have iB := lemma1_negs_le_ecAt_zero B hB
      simp only [Formula.negs, Formula.ecAt]
      by_cases hAe : A.eval (fun _ => false) = true <;> by_cases hBe : B.eval (fun _ => false) = true <;>
        simp [Formula.eval, hAe, hBe] <;> omega
    | .or A B =>
      have ⟨hA, hB, _⟩ := h.1
      have iA := lemma1_negs_le_ecAt_zero A hA
      have iB := lemma1_negs_le_ecAt_zero B hB
      simp only [Formula.negs, Formula.ecAt]
      by_cases hAe : A.eval (fun _ => false) = true <;> by_cases hBe : B.eval (fun _ => false) = true <;>
        simp [Formula.eval, hAe, hBe] <;> omega
  | .and A B =>
    have iA := lemma1_negs_le_ecAt_zero A h.1
    have iB := lemma1_negs_le_ecAt_zero B h.2.1
    simp only [Formula.negs, Formula.ecAt]; omega
  | .or A B =>
    have iA := lemma1_negs_le_ecAt_zero A h.1
    have iB := lemma1_negs_le_ecAt_zero B h.2.1
    simp only [Formula.negs, Formula.ecAt]; omega
termination_by F.gates
decreasing_by all_goals (simp [Formula.gates]; try omega)

lemma monotone_eval_zero_one {V : Type*} (F : Formula V) (hcf : F.constFree) (hn : F.negs = 0) :
    F.eval (fun _ => false) = false ∧ F.eval (fun _ => true) = true ∧
    F.ecAt (fun _ => true) + 1 = F.leaves := by
  induction F with
  | const _ => cases hcf
  | var _ => simp [Formula.eval, Formula.ecAt, Formula.leaves]
  | not _ => simp [Formula.negs] at hn
  | and A B ihA ihB =>
    simp only [Formula.negs, Nat.add_eq_zero_iff] at hn
    obtain ⟨a0, a1, ae⟩ := ihA hcf.1 hn.1
    obtain ⟨b0, b1, be⟩ := ihB hcf.2 hn.2
    simp [Formula.eval, Formula.ecAt, Formula.leaves, a0, a1, b0, b1]; omega
  | or A B ihA ihB =>
    simp only [Formula.negs, Nat.add_eq_zero_iff] at hn
    obtain ⟨a0, a1, ae⟩ := ihA hcf.1 hn.1
    obtain ⟨b0, b1, be⟩ := ihB hcf.2 hn.2
    simp [Formula.eval, Formula.ecAt, Formula.leaves, a0, a1, b0, b1]; omega

/-- A `¬`-free binary context `F₂` wrapping a single hole `F₁` (`PROOF.md` Lemma 2). -/
inductive MonCtx (V : Type*) : Type _
  | hole : MonCtx V
  | andL : MonCtx V → Formula V → MonCtx V
  | andR : Formula V → MonCtx V → MonCtx V
  | orL : MonCtx V → Formula V → MonCtx V
  | orR : Formula V → MonCtx V → MonCtx V

def MonCtx.plug {V : Type*} (F₁ : Formula V) : MonCtx V → Formula V
  | .hole => F₁
  | .andL C G => .and (C.plug F₁) G
  | .andR G C => .and G (C.plug F₁)
  | .orL C G => .or (C.plug F₁) G
  | .orR G C => .or G (C.plug F₁)

def MonCtx.IsPure {V : Type*} : MonCtx V → Prop
  | .hole => True
  | .andL C G | .andR G C | .orL C G | .orR G C => C.IsPure ∧ G.constFree ∧ G.negs = 0

lemma MonCtx.leaves_ge {V : Type*} (F₁ : Formula V) (C : MonCtx V) :
    F₁.leaves ≤ (C.plug F₁).leaves := by
  induction C <;> simp [plug, Formula.leaves] <;> omega

lemma MonCtx.ecAt_le {V : Type*} (F₁ : Formula V) (C : MonCtx V) (a : V → Bool) :
    F₁.ecAt a ≤ (C.plug F₁).ecAt a := by
  induction C <;> simp [plug, Formula.ecAt] <;> omega

/-- **Lemma 2 (Depth-free monotone context bound):** for any pure monotone context `C` around `F₁`
    such that `C.plug F₁` is reduced with energy `≤ e`, `(C.plug F₁).leaves ≤ F₁.leaves + 2 * e`. -/
lemma lemma2_monotone_context {V : Type*} (C : MonCtx V) (hp : C.IsPure) (F₁ : Formula V)
    (e : ℕ) (hred : (C.plug F₁).IsReduced) (he : ∀ a, (C.plug F₁).ecAt a ≤ e) :
    (C.plug F₁).leaves ≤ F₁.leaves + 2 * e := by
  have haux : ∀ (C : MonCtx V), C.IsPure → (C.plug F₁).IsReduced →
      (∀ a, (C.plug F₁).ecAt a ≤ e) →
      ∃ r : ℕ, r ≤ e ∧
        (C.plug F₁).leaves ≤ F₁.leaves + (C.plug F₁).ecAt (fun _ => true) + r ∧
        ((C.plug F₁).eval (fun _ => true) = false →
          ∀ a, (C.plug F₁).eval a = true → r ≤ (C.plug F₁).ecAt a) := by
    intro C; induction C with
    | hole => intro _ _ _; exact ⟨0, Nat.zero_le _, by simp [MonCtx.plug], fun _ _ _ => Nat.zero_le _⟩
    | andL C G ih =>
      rintro ⟨hCp, hGcf, hGn⟩ ⟨hCr, _, hnc⟩ hea
      rcases ih hCp hCr (fun a => by have := hea a; simp [MonCtx.plug, Formula.ecAt] at this; omega) with
        ⟨r, hre, hlv, hlow⟩
      obtain ⟨_, hG1, hGe⟩ := monotone_eval_zero_one G hGcf hGn
      cases hc1 : (C.plug F₁).eval (fun _ => true)
      · have hlow' : ∀ a, (Formula.and (C.plug F₁) G).eval a = true →
            r + 1 ≤ (Formula.and (C.plug F₁) G).ecAt a := by
          intro a ha
          simp only [Formula.eval, Bool.and_eq_true] at ha
          have := hlow hc1 a ha.1
          simp only [Formula.ecAt, ha.1, ha.2, Bool.and_self, ↓reduceIte]; omega
        have hpos : ∃ a, (Formula.and (C.plug F₁) G).eval a = true := by
          by_contra hall; push Not at hall
          exact hnc ⟨false, fun a => Bool.eq_false_iff.mpr (hall a)⟩
        rcases hpos with ⟨a₀, ha₀⟩
        refine ⟨r + 1, (hlow' a₀ ha₀).trans (hea a₀), ?_, fun _ => hlow'⟩
        simp only [MonCtx.plug, Formula.leaves, Formula.ecAt, hc1, hG1, Bool.false_and, ↓reduceIte]
        omega
      · refine ⟨r, hre, ?_, fun h => by simp [MonCtx.plug, Formula.eval, hc1, hG1] at h⟩
        simp only [MonCtx.plug, Formula.leaves, Formula.ecAt, hc1, hG1, Bool.and_self, ↓reduceIte]
        omega
    | andR G C ih =>
      rintro ⟨hCp, hGcf, hGn⟩ ⟨_, hCr, hnc⟩ hea
      rcases ih hCp hCr (fun a => by have := hea a; simp [MonCtx.plug, Formula.ecAt] at this; omega) with
        ⟨r, hre, hlv, hlow⟩
      obtain ⟨_, hG1, hGe⟩ := monotone_eval_zero_one G hGcf hGn
      cases hc1 : (C.plug F₁).eval (fun _ => true)
      · have hlow' : ∀ a, (Formula.and G (C.plug F₁)).eval a = true →
            r + 1 ≤ (Formula.and G (C.plug F₁)).ecAt a := by
          intro a ha
          simp only [Formula.eval, Bool.and_eq_true] at ha
          have := hlow hc1 a ha.2
          simp only [Formula.ecAt, ha.1, ha.2, Bool.and_self, ↓reduceIte]; omega
        have hpos : ∃ a, (Formula.and G (C.plug F₁)).eval a = true := by
          by_contra hall; push Not at hall
          exact hnc ⟨false, fun a => Bool.eq_false_iff.mpr (hall a)⟩
        rcases hpos with ⟨a₀, ha₀⟩
        refine ⟨r + 1, (hlow' a₀ ha₀).trans (hea a₀), ?_, fun _ => hlow'⟩
        simp only [MonCtx.plug, Formula.leaves, Formula.ecAt, hc1, hG1, Bool.and_false, ↓reduceIte]
        omega
      · refine ⟨r, hre, ?_, fun h => by simp [MonCtx.plug, Formula.eval, hc1, hG1] at h⟩
        simp only [MonCtx.plug, Formula.leaves, Formula.ecAt, hc1, hG1, Bool.and_self, ↓reduceIte]
        omega
    | orL C G ih =>
      rintro ⟨hCp, hGcf, hGn⟩ ⟨hCr, _, _⟩ hea
      rcases ih hCp hCr (fun a => by have := hea a; simp [MonCtx.plug, Formula.ecAt] at this; omega) with
        ⟨r, hre, hlv, _⟩
      obtain ⟨_, hG1, hGe⟩ := monotone_eval_zero_one G hGcf hGn
      refine ⟨r, hre, ?_, fun h => by simp [MonCtx.plug, Formula.eval, hG1] at h⟩
      simp only [MonCtx.plug, Formula.leaves, Formula.ecAt, hG1, Bool.or_true, ↓reduceIte]
      omega
    | orR G C ih =>
      rintro ⟨hCp, hGcf, hGn⟩ ⟨_, hCr, _⟩ hea
      rcases ih hCp hCr (fun a => by have := hea a; simp [MonCtx.plug, Formula.ecAt] at this; omega) with
        ⟨r, hre, hlv, _⟩
      obtain ⟨_, hG1, hGe⟩ := monotone_eval_zero_one G hGcf hGn
      refine ⟨r, hre, ?_, fun h => by simp [MonCtx.plug, Formula.eval, hG1] at h⟩
      simp only [MonCtx.plug, Formula.leaves, Formula.ecAt, hG1, Bool.true_or, ↓reduceIte]
      omega
  rcases haux C hp hred he with ⟨r, hre, hlv, _⟩
  have h1 := he (fun _ => true)
  omega

/-- Extract the minimal subformula `F₁` (LCA of all `¬`-gates) inside a reduced formula `F`
    with `F.negs ≥ 1`. -/
lemma split_neg_lca {V : Type*} (F : Formula V) (hcf : F.constFree) (hn : 1 ≤ F.negs) :
    ∃ (C : MonCtx V) (F₁ : Formula V), C.IsPure ∧ C.plug F₁ = F ∧ F₁.negs = F.negs ∧
      ((∃ E, F₁ = .not E) ∨
       (∃ A B, (F₁ = .and A B ∨ F₁ = .or A B) ∧ 1 ≤ A.negs ∧ 1 ≤ B.negs)) := by
  induction F with
  | const _ => cases hcf
  | var _ => simp [Formula.negs] at hn
  | not E => exact ⟨.hole, .not E, trivial, rfl, rfl, Or.inl ⟨E, rfl⟩⟩
  | and A B ihA ihB =>
    simp only [Formula.negs] at hn
    by_cases hA : A.negs = 0
    · rcases ihB hcf.2 (by omega) with ⟨C, F₁, hCp, hpl, hfn, hsh⟩
      exact ⟨.andR A C, F₁, ⟨hCp, hcf.1, hA⟩, by simp [MonCtx.plug, hpl], by simp [Formula.negs, hA, hfn], hsh⟩
    · by_cases hB : B.negs = 0
      · rcases ihA hcf.1 (by omega) with ⟨C, F₁, hCp, hpl, hfn, hsh⟩
        exact ⟨.andL C B, F₁, ⟨hCp, hcf.2, hB⟩, by simp [MonCtx.plug, hpl], by simp [Formula.negs, hB, hfn], hsh⟩
      · exact ⟨.hole, .and A B, trivial, rfl, rfl, Or.inr ⟨A, B, Or.inl rfl, by omega, by omega⟩⟩
  | or A B ihA ihB =>
    simp only [Formula.negs] at hn
    by_cases hA : A.negs = 0
    · rcases ihB hcf.2 (by omega) with ⟨C, F₁, hCp, hpl, hfn, hsh⟩
      exact ⟨.orR A C, F₁, ⟨hCp, hcf.1, hA⟩, by simp [MonCtx.plug, hpl], by simp [Formula.negs, hA, hfn], hsh⟩
    · by_cases hB : B.negs = 0
      · rcases ihA hcf.1 (by omega) with ⟨C, F₁, hCp, hpl, hfn, hsh⟩
        exact ⟨.orL C B, F₁, ⟨hCp, hcf.2, hB⟩, by simp [MonCtx.plug, hpl], by simp [Formula.negs, hB, hfn], hsh⟩
      · exact ⟨.hole, .or A B, trivial, rfl, rfl, Or.inr ⟨A, B, Or.inr rfl, by omega, by omega⟩⟩

lemma MonCtx.isReduced_inner {V : Type*} (C : MonCtx V) (F₁ : Formula V) (h : (C.plug F₁).IsReduced) :
    F₁.IsReduced := by
  induction C with
  | hole => exact h
  | andL _ _ ih => exact ih h.1
  | andR _ _ ih => exact ih h.2.1
  | orL _ _ ih => exact ih h.1
  | orR _ _ ih => exact ih h.2.1

/-- **Proposition 1 (`PROOF.md` §3):** for every reduced `F` with `t = F.negs` and `EC(F) ≤ e`,
    `L(F) ≤ e + 1` if `t = 0`, and `L(F) ≤ (5e + 1)t - 2e` if `t ≥ 1`. -/
theorem proposition1_reduced_leaves_le {V : Type*} (e : ℕ) :
    ∀ (t : ℕ) (F : Formula V), F.IsReduced → F.negs = t → (∀ a, F.ecAt a ≤ e) →
      (t = 0 → F.leaves ≤ e + 1) ∧ (1 ≤ t → F.leaves + 2 * e ≤ (5 * e + 1) * t) := by
  intro t
  induction t using Nat.strong_induction_on with
  | ind t ih =>
    intro F hred htn he
    constructor
    · intro ht0
      obtain ⟨_, _, hlv⟩ := monotone_eval_zero_one F (Formula.isReduced_constFree F hred) (htn.trans ht0)
      have := he (fun _ => true); omega
    · intro ht1
      rcases split_neg_lca F (Formula.isReduced_constFree F hred) (by omega) with ⟨C, F₁, hCp, rfl, hF1n, hsh⟩
      have hF1r : F₁.IsReduced := C.isReduced_inner F₁ hred
      have hF1e : ∀ a, F₁.ecAt a ≤ e := fun a => (C.ecAt_le F₁ a).trans (he a)
      have hF1_bound : F₁.leaves + 4 * e ≤ (5 * e + 1) * t := by
        rcases hsh with ⟨E, rfl⟩ | ⟨A, B, hAB, hAn, hBn⟩
        · have hEr : E.IsReduced := by cases E <;> simp [Formula.IsReduced] at hF1r ⊢ <;> tauto
          have hEn : E.negs = t - 1 := by simp [Formula.negs] at hF1n; omega
          have hEe : ∀ a, E.ecAt a ≤ e := fun a => by have := hF1e a; simp [Formula.ecAt] at this; omega
          obtain ⟨hb0, hb1⟩ := ih (t - 1) (by omega) E hEr hEn hEe
          by_cases ht_eq : t = 1
          · subst ht_eq; have := hb0 rfl; simp only [Formula.leaves]; omega
          · have := hb1 (by omega)
            have hmul : (5 * e + 1) * (t - 1) + (5 * e + 1) = (5 * e + 1) * t := by
              rw [← mul_add_one]; congr 1; omega
            simp only [Formula.leaves]; omega
        · rcases hAB with rfl | rfl
          · have hAn_eq : A.negs + B.negs = t := by simpa [Formula.negs] using hF1n.trans htn
            have iA := (ih A.negs (by omega) A hF1r.1 rfl
              (fun a => by have := hF1e a; simp [Formula.ecAt] at this; omega)).2 hAn
            have iB := (ih B.negs (by omega) B hF1r.2.1 rfl
              (fun a => by have := hF1e a; simp [Formula.ecAt] at this; omega)).2 hBn
            have hmul : (5 * e + 1) * A.negs + (5 * e + 1) * B.negs = (5 * e + 1) * t := by
              rw [← mul_add, hAn_eq]
            simp only [Formula.leaves]; omega
          · have hAn_eq : A.negs + B.negs = t := by simpa [Formula.negs] using hF1n.trans htn
            have iA := (ih A.negs (by omega) A hF1r.1 rfl
              (fun a => by have := hF1e a; simp [Formula.ecAt] at this; omega)).2 hAn
            have iB := (ih B.negs (by omega) B hF1r.2.1 rfl
              (fun a => by have := hF1e a; simp [Formula.ecAt] at this; omega)).2 hBn
            have hmul : (5 * e + 1) * A.negs + (5 * e + 1) * B.negs = (5 * e + 1) * t := by
              rw [← mul_add, hAn_eq]
            simp only [Formula.leaves]; omega
      have hctx := lemma2_monotone_context C hCp F₁ e hred he
      omega

/-- **Theorem 1 (`PROOF.md` §2):** Depth-free formula energy lower bound under both conventions
    (with and without constant leaves `0, 1`). -/
theorem theorem1_formula_energy_lb {V : Type*} [Fintype V] [DecidableEq V]
    (f : (V → Bool) → Bool) (F : Formula V) (hF : ∀ a, F.eval a = f a) :
    ∃ F' : Formula V, (∀ a, F'.eval a = f a) ∧ (F.constFree → F'.constFree) ∧
      F'.leaves ≤ 5 * F.energy ^ 2 + 1 ∧
      (1 ≤ F.energy → F'.leaves + F.energy ≤ 5 * F.energy ^ 2 ∧ F'.leaves < 5 * F.energy ^ 2) := by
  by_cases hc : F.IsConstFn
  · rcases hc with ⟨b, hb⟩
    by_cases hcf : F.constFree
    · have hne_v : ∃ v : V, True := by
        clear hF hb
        induction F with
        | const _ => cases hcf
        | var v => exact ⟨v, trivial⟩
        | not _ ih => exact ih hcf
        | and _ _ ih _ => exact ih hcf.1
        | or _ _ ih _ => exact ih hcf.1
      rcases hne_v with ⟨v, _⟩
      have he1 : 1 ≤ F.energy := by
        by_contra h0
        have hF0 : ∀ a, F.ecAt a = 0 := fun a => by have := F.ecAt_le_energy a; omega
        have hno_neg : ∀ G : Formula V, G.constFree → G.ecAt (fun _ => false) = 0 → G.negs = 0 := by
          intro G; induction G with
          | const _ => intro h; cases h
          | var _ => intros; rfl
          | not K ihK =>
            intro hKcf hK0
            simp only [Formula.ecAt] at hK0
            have hKn := ihK hKcf (by omega)
            obtain ⟨h0, _, _⟩ := monotone_eval_zero_one K hKcf hKn
            simp [h0] at hK0
          | and A B ihA ihB =>
            intro hcf h0; simp only [Formula.ecAt, Formula.negs] at h0 ⊢
            rw [ihA hcf.1 (by omega), ihB hcf.2 (by omega)]
          | or A B ihA ihB =>
            intro hcf h0; simp only [Formula.ecAt, Formula.negs] at h0 ⊢
            rw [ihA hcf.1 (by omega), ihB hcf.2 (by omega)]
        obtain ⟨h0v, h1v, _⟩ := monotone_eval_zero_one F hcf (hno_neg F hcf (hF0 _))
        have h01 := (hb (fun _ => false)).trans (hb (fun _ => true)).symm
        rw [h0v, h1v] at h01; cases h01
      let F' : Formula V := if b then .or (.var v) (.not (.var v)) else .and (.var v) (.not (.var v))
      have hsq : 1 ≤ F.energy ^ 2 := by nlinarith
      refine ⟨F', fun a => ?_, fun _ => by cases b <;> simp [F', Formula.constFree], ?_, fun _ => ?_⟩
      · rw [← hF, hb]; cases b <;> cases a v <;> simp [F', Formula.eval]
      · cases b <;> simp only [F', Formula.leaves, Bool.false_eq_true, ↓reduceIte] <;> nlinarith
      · cases b <;> simp only [F', Formula.leaves, Bool.false_eq_true, ↓reduceIte] <;> constructor <;> nlinarith
    · refine ⟨.const b, fun a => by rw [← hF, hb]; rfl, fun h => absurd h hcf, by simp [Formula.leaves], fun he1 => ?_⟩
      simp only [Formula.leaves]; constructor <;> nlinarith
  · rcases reduce_nonconst F hc with ⟨R, hRr, hRev, hRec⟩
    have hRe : ∀ a, R.ecAt a ≤ F.energy := fun a => (hRec a).trans (F.ecAt_le_energy a)
    have ht_le : R.negs ≤ F.energy := (lemma1_negs_le_ecAt_zero R hRr).trans (hRe _)
    obtain ⟨hb0, hb1⟩ := proposition1_reduced_leaves_le F.energy R.negs R hRr rfl hRe
    refine ⟨R, fun a => (hRev a).trans (hF a), fun _ => Formula.isReduced_constFree R hRr, ?_, fun he1 => ?_⟩
    · by_cases ht0 : R.negs = 0
      · have := hb0 ht0; nlinarith
      · have h1 := hb1 (by omega)
        have h2 : (5 * F.energy + 1) * R.negs ≤ (5 * F.energy + 1) * F.energy :=
          Nat.mul_le_mul_left _ ht_le
        nlinarith
    · by_cases ht0 : R.negs = 0
      · have := hb0 ht0; constructor <;> nlinarith
      · have h1 := hb1 (by omega)
        have h2 : (5 * F.energy + 1) * R.negs ≤ (5 * F.energy + 1) * F.energy :=
          Nat.mul_le_mul_left _ ht_le
        constructor <;> nlinarith

/-! ## Section 2: Theorem 2 (`MUX_{2^r}` Tightness up to `√log L` and Refutation of `Θ(L)`) -/

abbrev MuxVar (r : ℕ) := Fin r ⊕ ((Fin r → Bool) × Fin (2 ^ r * r))

def muxFn (r : ℕ) (σ : MuxVar r → Bool) : Bool :=
  decide (∀ q : Fin (2 ^ r * r), σ (.inr (fun j => σ (.inl j), q)) = true)

def litX (r : ℕ) (j : Fin r) (b : Bool) : Formula (MuxVar r) :=
  if b then .var (.inl j) else .not (.var (.inl j))

def foldAndL {V : Type*} (acc : Formula V) : List (Formula V) → Formula V
  | [] => acc
  | g :: rest => foldAndL (.and acc g) rest

lemma foldAndL_constFree {V : Type*} : ∀ (acc : Formula V) (L : List (Formula V)),
    acc.constFree → (∀ g ∈ L, g.constFree) → (foldAndL acc L).constFree
  | acc, [], ha, _ => ha
  | acc, g :: rest, ha, hL =>
    foldAndL_constFree (.and acc g) rest ⟨ha, hL g (by simp)⟩ fun x hx => hL x (List.mem_cons_of_mem _ hx)

lemma foldAndL_leaves {V : Type*} : ∀ (acc : Formula V) (L : List (Formula V)),
    (foldAndL acc L).leaves = acc.leaves + (L.map Formula.leaves).sum
  | acc, [] => by simp [foldAndL]
  | acc, g :: rest => by simp [foldAndL, foldAndL_leaves, Formula.leaves]; omega

lemma foldAndL_eval {V : Type*} (a : V → Bool) : ∀ (acc : Formula V) (L : List (Formula V)),
    (foldAndL acc L).eval a = (acc.eval a && decide (∀ g ∈ L, g.eval a = true))
  | acc, [] => by simp [foldAndL]
  | acc, g :: rest => by
    rw [foldAndL, foldAndL_eval]
    simp only [Formula.eval, List.mem_cons, forall_eq_or_imp, Bool.and_assoc]
    cases g.eval a <;> simp

lemma foldAndL_ecAt_vars {V : Type*} (a : V → Bool) : ∀ (acc : Formula V) (vs : List V),
    (foldAndL acc (vs.map Formula.var)).ecAt a =
      acc.ecAt a + (if acc.eval a then (vs.takeWhile (fun v => a v)).length else 0)
  | acc, [] => by simp [foldAndL]
  | acc, v :: rest => by
    rw [List.map_cons, foldAndL, foldAndL_ecAt_vars]
    simp only [Formula.ecAt, Formula.eval, add_zero]
    by_cases ha : acc.eval a = true <;> by_cases hv : a v = true <;> simp [List.takeWhile_cons, ha, hv] <;> omega

/-- Left-skewed prefix conjunction `x_0^{i_0} ∧ x_1^{i_1} ∧ ⋯ ∧ x_s^{i_s}`. -/
def prefChain (r : ℕ) (i : Fin r → Bool) : (s : ℕ) → s < r → Formula (MuxVar r)
  | 0, hs => litX r ⟨0, hs⟩ (i ⟨0, hs⟩)
  | s + 1, hs => .and (prefChain r i s (by omega)) (litX r ⟨s + 1, hs⟩ (i ⟨s + 1, hs⟩))

lemma prefChain_constFree (r : ℕ) (i : Fin r → Bool) :
    ∀ (s : ℕ) (hs : s < r), (prefChain r i s hs).constFree
  | 0, hs => by unfold prefChain litX; split_ifs <;> trivial
  | s + 1, hs => ⟨prefChain_constFree r i s (by omega),
      by unfold litX; split_ifs <;> trivial⟩

lemma prefChain_leaves (r : ℕ) (i : Fin r → Bool) :
    ∀ (s : ℕ) (hs : s < r), (prefChain r i s hs).leaves = s + 1
  | 0, hs => by unfold prefChain litX; split_ifs <;> rfl
  | s + 1, hs => by
    simp only [prefChain, Formula.leaves, prefChain_leaves r i s (by omega)]
    unfold litX; split_ifs <;> rfl

lemma prefChain_eval (r : ℕ) (i : Fin r → Bool) (x : Fin r → Bool)
    (y : (Fin r → Bool) × Fin (2 ^ r * r) → Bool) :
    ∀ (s : ℕ) (hs : s < r), (prefChain r i s hs).eval (Sum.elim x y) =
      decide (∀ t : Fin r, t.val ≤ s → x t = i t)
  | 0, hs => by
    apply Bool.eq_iff_iff.mpr
    simp only [prefChain, litX, decide_eq_true_eq]
    split_ifs with hi
    · simp only [Formula.eval, Sum.elim_inl]
      exact ⟨fun hx t ht => by have : t = ⟨0, hs⟩ := Fin.ext (by dsimp; omega); subst this; rw [hx, hi],
             fun h => by rw [h ⟨0, hs⟩ le_rfl, hi]⟩
    · simp only [Formula.eval, Sum.elim_inl, Bool.not_eq_true']
      have hif : i ⟨0, hs⟩ = false := Bool.eq_false_iff.mpr hi
      exact ⟨fun hx t ht => by have : t = ⟨0, hs⟩ := Fin.ext (by dsimp; omega); subst this; rw [hx, hif],
             fun h => by rw [h ⟨0, hs⟩ le_rfl, hif]⟩
  | s + 1, hs => by
    apply Bool.eq_iff_iff.mpr
    simp only [prefChain, Formula.eval, Bool.and_eq_true, prefChain_eval r i x y s (by omega),
      decide_eq_true_eq]
    have hlit : (litX r ⟨s + 1, hs⟩ (i ⟨s + 1, hs⟩)).eval (Sum.elim x y) = true ↔
        x ⟨s + 1, hs⟩ = i ⟨s + 1, hs⟩ := by
      cases hi : i ⟨s + 1, hs⟩ <;> simp [litX, Formula.eval, hi]
    rw [hlit]
    constructor
    · rintro ⟨h1, h2⟩ t ht
      by_cases he : t.val = s + 1
      · exact (Fin.ext he : t = ⟨s + 1, hs⟩).symm ▸ h2
      · exact h1 t (by omega)
    · intro h; exact ⟨fun t ht => h t (by omega), h ⟨s + 1, hs⟩ le_rfl⟩

lemma prefChain_ecAt (r : ℕ) (i : Fin r → Bool) (x : Fin r → Bool)
    (y : (Fin r → Bool) × Fin (2 ^ r * r) → Bool) :
    ∀ (s : ℕ) (hs : s < r), (prefChain r i s hs).ecAt (Sum.elim x y) =
      (Finset.univ.filter (fun t : Fin r => t.val ≤ s ∧ i t = false ∧ x t = false)).card +
      (Finset.univ.filter (fun t : Fin r => 1 ≤ t.val ∧ t.val ≤ s ∧ ∀ u : Fin r, u.val ≤ t.val → x u = i u)).card
  | 0, hs => by
    have h2 : Finset.univ.filter (fun t : Fin r => 1 ≤ t.val ∧ t.val ≤ 0 ∧ ∀ u : Fin r, u.val ≤ t.val → x u = i u) = ∅ := by
      ext t; simp; omega
    have h1 : (Finset.univ.filter (fun t : Fin r => t.val ≤ 0 ∧ i t = false ∧ x t = false)).card =
        if i ⟨0, hs⟩ = false ∧ x ⟨0, hs⟩ = false then 1 else 0 := by
      split_ifs with hc
      · rw [Finset.card_eq_one]; refine ⟨⟨0, hs⟩, ?_⟩
        ext t; simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_singleton]
        exact ⟨fun h => Fin.ext (by dsimp; omega), fun h => h ▸ ⟨le_rfl, hc⟩⟩
      · rw [Finset.card_eq_zero, Finset.filter_eq_empty_iff]
        intro t _ h; exact hc ((Fin.ext (by dsimp; omega) : t = ⟨0, hs⟩) ▸ h.2)
    rw [h2, Finset.card_empty, add_zero, h1]
    simp only [prefChain, litX]
    cases hi : i ⟨0, hs⟩ <;> cases hx : x ⟨0, hs⟩ <;> simp [Formula.ecAt, Formula.eval, hi, hx]
  | s + 1, hs => by
    simp only [prefChain, Formula.ecAt, prefChain_ecAt r i x y s (by omega), prefChain_eval]
    let p : Fin r := ⟨s + 1, hs⟩
    have hlit_ec : (litX r p (i p)).ecAt (Sum.elim x y) = if i p = false ∧ x p = false then 1 else 0 := by
      simp only [litX]; cases hi : i p <;> cases hx : x p <;> simp [Formula.ecAt, Formula.eval, hi, hx]
    have hlit_ev : (litX r p (i p)).eval (Sum.elim x y) = decide (x p = i p) := by
      simp only [litX]; cases hi : i p <;> cases hx : x p <;> simp [Formula.eval, hi, hx]
    rw [hlit_ec, hlit_ev]
    have hs1_eq : (Finset.univ.filter (fun t : Fin r => t.val ≤ s + 1 ∧ i t = false ∧ x t = false)).card =
        (Finset.univ.filter (fun t : Fin r => t.val ≤ s ∧ i t = false ∧ x t = false)).card +
        (if i p = false ∧ x p = false then 1 else 0) := by
      split_ifs with hc
      · have hset : Finset.univ.filter (fun t : Fin r => t.val ≤ s + 1 ∧ i t = false ∧ x t = false) =
            insert p (Finset.univ.filter (fun t : Fin r => t.val ≤ s ∧ i t = false ∧ x t = false)) := by
          ext t; simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_insert]
          constructor
          · intro h; by_cases ht : t = p
            · exact Or.inl ht
            · right; exact ⟨by have : t.val ≠ s + 1 := fun e => ht (Fin.ext e); omega, h.2⟩
          · rintro (rfl | h)
            · exact ⟨le_rfl, hc⟩
            · exact ⟨by omega, h.2⟩
        rw [hset, Finset.card_insert_of_notMem (by simp [p])]
      · rw [add_zero]; congr 1; ext t; simp only [Finset.mem_filter, Finset.mem_univ, true_and]
        exact ⟨fun h => ⟨by by_contra hgt; exact hc ((Fin.ext (by dsimp [p]; omega) : t = p) ▸ h.2), h.2⟩,
               fun h => ⟨by omega, h.2⟩⟩
    have hs2_eq : (Finset.univ.filter (fun t : Fin r => 1 ≤ t.val ∧ t.val ≤ s + 1 ∧ ∀ u : Fin r, u.val ≤ t.val → x u = i u)).card =
        (Finset.univ.filter (fun t : Fin r => 1 ≤ t.val ∧ t.val ≤ s ∧ ∀ u : Fin r, u.val ≤ t.val → x u = i u)).card +
        (if decide (∀ t : Fin r, t.val ≤ s → x t = i t) && decide (x p = i p) then 1 else 0) := by
      split_ifs with hc
      · simp only [Bool.and_eq_true, decide_eq_true_eq] at hc
        have hall : ∀ u : Fin r, u.val ≤ s + 1 → x u = i u := fun u hu => by
          by_cases he : u = p
          · exact he ▸ hc.2
          · exact hc.1 u (by have : u.val ≠ s + 1 := fun e => he (Fin.ext e); omega)
        have hset : Finset.univ.filter (fun t : Fin r => 1 ≤ t.val ∧ t.val ≤ s + 1 ∧ ∀ u : Fin r, u.val ≤ t.val → x u = i u) =
            insert p (Finset.univ.filter (fun t : Fin r => 1 ≤ t.val ∧ t.val ≤ s ∧ ∀ u : Fin r, u.val ≤ t.val → x u = i u)) := by
          ext t; simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_insert]
          constructor
          · intro h; by_cases ht : t = p
            · exact Or.inl ht
            · right; exact ⟨h.1, by have : t.val ≠ s + 1 := fun e => ht (Fin.ext e); omega, h.2.2⟩
          · rintro (rfl | h)
            · exact ⟨by simp [p], le_rfl, hall⟩
            · exact ⟨h.1, by omega, h.2.2⟩
        rw [hset, Finset.card_insert_of_notMem (by simp [p])]
      · simp only [Bool.and_eq_true, decide_eq_true_eq, not_and] at hc
        rw [add_zero]; congr 1; ext t; simp only [Finset.mem_filter, Finset.mem_univ, true_and]
        refine ⟨fun h => ⟨h.1, ?_, h.2.2⟩, fun h => ⟨h.1, by omega, h.2.2⟩⟩
        by_contra hgt
        have hte : t = p := Fin.ext (by dsimp [p]; omega)
        exact hc (fun u hu => h.2.2 u (by omega)) (h.2.2 p (by dsimp [p]; omega))
    omega

/-- Branch formula `B_i` of `F_r` (`r ≥ 1`). -/
def muxBranch (r : ℕ) (hr : 1 ≤ r) (i : Fin r → Bool) : Formula (MuxVar r) :=
  foldAndL (prefChain r i (r - 1) (by omega))
    ((List.finRange (2 ^ r * r)).map fun q => .var (.inr (i, q)))

/-- Complete balanced binary `∨`-tree of depth `d` over `Fin d → Bool`. -/
def orTree {V : Type*} : (d : ℕ) → ((Fin d → Bool) → Formula V) → Formula V
  | 0, f => f Fin.elim0
  | d + 1, f => .or (orTree d (fun p => f (Fin.cons false p))) (orTree d (fun p => f (Fin.cons true p)))

lemma orTree_constFree {V : Type*} : ∀ (d : ℕ) (f : (Fin d → Bool) → Formula V),
    (∀ p, (f p).constFree) → (orTree d f).constFree
  | 0, f, hf => hf _
  | d + 1, f, hf => ⟨orTree_constFree d _ (fun p => hf _), orTree_constFree d _ (fun p => hf _)⟩

lemma orTree_leaves {V : Type*} : ∀ (d : ℕ) (f : (Fin d → Bool) → Formula V),
    (orTree d f).leaves = ∑ p : Fin d → Bool, (f p).leaves
  | 0, f => by
    rw [Fintype.sum_unique]; rfl
  | d + 1, f => by
    simp only [orTree, Formula.leaves, orTree_leaves d]
    rw [← Fintype.sum_equiv (Fin.consEquiv (fun _ : Fin (d + 1) => Bool))
      (fun x : Bool × (Fin d → Bool) => (f (Fin.cons x.1 x.2)).leaves) _ (fun _ => rfl)]
    rw [Fintype.sum_prod_type, Fintype.sum_bool, add_comm]

lemma orTree_eval {V : Type*} (a : V → Bool) : ∀ (d : ℕ) (f : (Fin d → Bool) → Formula V),
    (orTree d f).eval a = true ↔ ∃ p : Fin d → Bool, (f p).eval a = true
  | 0, f => ⟨fun h => ⟨Fin.elim0, h⟩, fun ⟨p, hp⟩ => by simp only [orTree]; rwa [Subsingleton.elim Fin.elim0 p]⟩
  | d + 1, f => by
    simp only [orTree, Formula.eval, Bool.or_eq_true, orTree_eval a d]
    constructor
    · rintro (⟨p, hp⟩ | ⟨p, hp⟩)
      · exact ⟨Fin.cons false p, hp⟩
      · exact ⟨Fin.cons true p, hp⟩
    · rintro ⟨p, hp⟩
      have hpt : p = Fin.cons (p 0) (Fin.tail p) := (Fin.cons_self_tail p).symm
      rw [hpt] at hp
      cases h0 : p 0
      · left; exact ⟨Fin.tail p, h0 ▸ hp⟩
      · right; exact ⟨Fin.tail p, h0 ▸ hp⟩

lemma orTree_ecAt_atMostOne {V : Type*} (a : V → Bool) :
    ∀ (d : ℕ) (f : (Fin d → Bool) → Formula V) (p₀ : Fin d → Bool),
      (∀ p, (f p).eval a = true → p = p₀) →
      (orTree d f).ecAt a = (∑ p : Fin d → Bool, (f p).ecAt a) + (if (f p₀).eval a then d else 0)
  | 0, f, p₀, _ => by
    simp only [orTree, Fintype.sum_unique, add_zero, ite_self]; congr 2
  | d + 1, f, p₀, huniq => by
    have hsum : ∑ p : Fin (d + 1) → Bool, (f p).ecAt a =
        (∑ p : Fin d → Bool, (f (Fin.cons false p)).ecAt a) +
        (∑ p : Fin d → Bool, (f (Fin.cons true p)).ecAt a) := by
      rw [← Fintype.sum_equiv (Fin.consEquiv (fun _ : Fin (d + 1) => Bool))
        (fun x : Bool × (Fin d → Bool) => (f (Fin.cons x.1 x.2)).ecAt a) _ (fun _ => rfl),
        Fintype.sum_prod_type, Fintype.sum_bool, add_comm]
    simp only [orTree, Formula.ecAt, hsum]
    cases h0 : p₀ 0
    · have hp₀ : p₀ = Fin.cons false (Fin.tail p₀) := by rw [← h0, Fin.cons_self_tail]
      have hL := orTree_ecAt_atMostOne a d (fun p => f (Fin.cons false p)) (Fin.tail p₀)
        (fun p hp => by have := congrArg Fin.tail (huniq _ hp); simpa using this)
      have hR_all0 : ∀ p : Fin d → Bool, (f (Fin.cons true p)).eval a = false := fun p =>
        Bool.eq_false_iff.mpr fun h => by have := congrArg (· 0) (huniq _ h); simp [h0] at this
      have hR := orTree_ecAt_atMostOne a d (fun p => f (Fin.cons true p)) (Fin.tail p₀)
        (fun p hp => by rw [hR_all0] at hp; cases hp)
      simp only [hR_all0, Bool.false_eq_true, ↓reduceIte, add_zero] at hR
      have hRe : (orTree d (fun p => f (Fin.cons true p))).eval a = false :=
        Bool.eq_false_iff.mpr fun h => by rcases (orTree_eval a d _).mp h with ⟨p, hp⟩; rw [hR_all0] at hp; cases hp
      have hLe : (orTree d (fun p => f (Fin.cons false p))).eval a = (f p₀).eval a := by
        apply Bool.eq_iff_iff.mpr; rw [orTree_eval]
        exact ⟨fun ⟨p, hp⟩ => huniq _ hp ▸ hp, fun h => ⟨Fin.tail p₀, hp₀ ▸ h⟩⟩
      rw [hL, hR, hLe, hRe, Bool.or_false, hp₀]
      by_cases hv : (f (Fin.cons false (Fin.tail p₀))).eval a = true <;> simp [hv] <;> omega
    · have hp₀ : p₀ = Fin.cons true (Fin.tail p₀) := by rw [← h0, Fin.cons_self_tail]
      have hR := orTree_ecAt_atMostOne a d (fun p => f (Fin.cons true p)) (Fin.tail p₀)
        (fun p hp => by have := congrArg Fin.tail (huniq _ hp); simpa using this)
      have hL_all0 : ∀ p : Fin d → Bool, (f (Fin.cons false p)).eval a = false := fun p =>
        Bool.eq_false_iff.mpr fun h => by have := congrArg (· 0) (huniq _ h); simp [h0] at this
      have hL := orTree_ecAt_atMostOne a d (fun p => f (Fin.cons false p)) (Fin.tail p₀)
        (fun p hp => by rw [hL_all0] at hp; cases hp)
      simp only [hL_all0, Bool.false_eq_true, ↓reduceIte, add_zero] at hL
      have hLe : (orTree d (fun p => f (Fin.cons false p))).eval a = false :=
        Bool.eq_false_iff.mpr fun h => by rcases (orTree_eval a d _).mp h with ⟨p, hp⟩; rw [hL_all0] at hp; cases hp
      have hRe : (orTree d (fun p => f (Fin.cons true p))).eval a = (f p₀).eval a := by
        apply Bool.eq_iff_iff.mpr; rw [orTree_eval]
        exact ⟨fun ⟨p, hp⟩ => huniq _ hp ▸ hp, fun h => ⟨Fin.tail p₀, hp₀ ▸ h⟩⟩
      rw [hL, hR, hLe, hRe, Bool.false_or, hp₀]
      by_cases hv : (f (Fin.cons true (Fin.tail p₀))).eval a = true <;> simp [hv] <;> omega

/-- Explicit `MUX_{2^r}` witness formula `F_r` (`PROOF.md` §4). -/
def muxFormula (r : ℕ) (hr : 1 ≤ r) : Formula (MuxVar r) :=
  orTree r (muxBranch r hr)

private def Formula.vars {V : Type*} [DecidableEq V] : Formula V → Finset V
  | .const _ => ∅
  | .var v => {v}
  | .not G => G.vars
  | .and A B => A.vars ∪ B.vars
  | .or A B => A.vars ∪ B.vars

lemma Formula.essential_leaves_ge {V : Type*} [Fintype V] [DecidableEq V] (F : Formula V)
    (hess : ∀ v : V, ∃ a : V → Bool, F.eval (Function.update a v false) ≠ F.eval (Function.update a v true)) :
    Fintype.card V ≤ F.leaves := by
  have hcard : ∀ G : Formula V, G.vars.card ≤ G.leaves := by
    intro G; induction G with
    | const _ => simp [Formula.vars, Formula.leaves]
    | var _ => simp [Formula.vars, Formula.leaves]
    | not _ ih => exact ih
    | and A B ihA ihB => exact (Finset.card_union_le _ _).trans (Nat.add_le_add ihA ihB)
    | or A B ihA ihB => exact (Finset.card_union_le _ _).trans (Nat.add_le_add ihA ihB)
  have hcongr : ∀ (G : Formula V) (a₁ a₂ : V → Bool), (∀ v ∈ G.vars, a₁ v = a₂ v) → G.eval a₁ = G.eval a₂ := by
    intro G; induction G with
    | const _ => intros; rfl
    | var v => intro a₁ a₂ h; exact h v (by simp [Formula.vars])
    | not _ ih => intro a₁ a₂ h; simp [Formula.eval, ih a₁ a₂ h]
    | and _ _ ih1 ih2 =>
      intro a₁ a₂ h; simp only [Formula.eval,
        ih1 a₁ a₂ (fun v hv => h v (Finset.mem_union_left _ hv)),
        ih2 a₁ a₂ (fun v hv => h v (Finset.mem_union_right _ hv))]
    | or _ _ ih1 ih2 =>
      intro a₁ a₂ h; simp only [Formula.eval,
        ih1 a₁ a₂ (fun v hv => h v (Finset.mem_union_left _ hv)),
        ih2 a₁ a₂ (fun v hv => h v (Finset.mem_union_right _ hv))]
  have hsub : Finset.univ ⊆ F.vars := by
    intro v _
    by_contra hnv
    rcases hess v with ⟨a, ha⟩
    exact ha (hcongr F _ _ fun u hu => by
      have huv : u ≠ v := fun h => hnv (h ▸ hu)
      simp [Function.update_of_ne huv])
  exact (show Fintype.card V ≤ F.vars.card by simpa using Finset.card_le_card hsub).trans (hcard F)

lemma card_prefix_agree (r : ℕ) (x : Fin r → Bool) (t : Fin r) :
    (Finset.univ.filter (fun i : Fin r → Bool => ∀ u : Fin r, u.val ≤ t.val → x u = i u)).card =
      2 ^ (r - 1 - t.val) := by
  let S : Finset (Fin r → Bool) := Finset.univ.filter (fun i => ∀ u : Fin r, u.val ≤ t.val → x u = i u)
  let e : {i // i ∈ S} ≃ (Fin (r - 1 - t.val) → Bool) :=
    { toFun := fun i j => i.1 ⟨t.val + 1 + j.val, by have := j.isLt; have := t.isLt; omega⟩
      invFun := fun g =>
        ⟨fun u => if h : u.val ≤ t.val then x u else g ⟨u.val - (t.val + 1), by have := u.isLt; omega⟩,
         Finset.mem_filter.mpr ⟨Finset.mem_univ _, fun u hu => by simp [hu]⟩⟩
      left_inv := fun ⟨i, hi⟩ => Subtype.ext <| funext fun u => by
        dsimp only; split_ifs with h
        · exact (Finset.mem_filter.mp hi).2 u h
        · congr 1; exact Fin.ext (by dsimp; omega)
      right_inv := fun g => funext fun j => by
        have hnot : ¬ t.val + 1 + j.val ≤ t.val := by omega
        simp only [hnot, ↓reduceDIte]
        congr 1; exact Fin.ext (by dsimp; omega) }
  rw [← Fintype.card_coe, Fintype.card_congr e]
  simp

lemma sum_prefix_agree_cards (r : ℕ) (hr : 1 ≤ r) :
    ∑ t : Fin r, (if 1 ≤ t.val then 2 ^ (r - 1 - t.val) else 0) = 2 ^ (r - 1) - 1 := by
  induction r with
  | zero => omega
  | succ r _ =>
    rw [Fin.sum_univ_succ]
    simp only [Fin.val_zero, Nat.not_le_of_gt Nat.zero_lt_one, ↓reduceIte, zero_add, Fin.val_succ,
      Nat.succ_le_succ_iff, Nat.zero_le, Nat.add_sub_cancel]
    have hsum : ∀ n : ℕ, ∑ j : Fin n, 2 ^ (n - 1 - j.val) = 2 ^ n - 1 := by
      intro n; induction n with
      | zero => simp
      | succ n ihn =>
        rw [Fin.sum_univ_succ]
        simp only [Fin.val_zero, Nat.add_sub_cancel, Nat.sub_zero, Fin.val_succ]
        have heq : ∑ j : Fin n, 2 ^ (n - (j.val + 1)) = 2 ^ n - 1 := by
          rw [← ihn]; refine Finset.sum_congr rfl fun j _ => by rw [Nat.sub_sub, add_comm 1]
        rw [heq, pow_succ]
        have : 1 ≤ 2 ^ n := Nat.one_le_two_pow
        omega
    rw [← hsum r]; refine Finset.sum_congr rfl fun j _ => by rw [Nat.sub_sub, add_comm 1]

lemma card_coord_false (r : ℕ) (t : Fin r) :
    (Finset.univ.filter (fun i : Fin r → Bool => i t = false)).card = 2 ^ (r - 1) := by
  let e : {i : Fin r → Bool // i t = false} ≃ ({u : Fin r // u ≠ t} → Bool) :=
    { toFun := fun i u => i.1 u.1
      invFun := fun g => ⟨fun u => if h : u = t then false else g ⟨u, h⟩, by simp⟩
      left_inv := fun ⟨i, hi⟩ => Subtype.ext <| funext fun u => by
        dsimp only; split_ifs with h
        · exact (h ▸ hi).symm
        · rfl
      right_inv := fun g => funext fun ⟨u, hu⟩ => by simp [hu] }
  calc (Finset.univ.filter (fun i : Fin r → Bool => i t = false)).card
      = Fintype.card {i : Fin r → Bool // i t = false} :=
        (Fintype.card_of_subtype (Finset.univ.filter fun i : Fin r → Bool => i t = false) (fun _ => by simp)).symm
    _ = 2 ^ (r - 1) := by
        rw [Fintype.card_congr e, Fintype.card_fun, Fintype.card_bool,
            Fintype.card_subtype_compl, Fintype.card_subtype_eq, Fintype.card_fin]

/-- **Theorem 2 (`PROOF.md` §2 & §4):** `MUX_{2^r}` exact leaf count, essentiality lower bound,
    exact energy `3 * 2^(r-1) * r + 2^(r-1) + r - 1`, and `√(L log L)` / `3/k` corollaries. -/
theorem theorem2_mux_tightness (r : ℕ) (hr : 1 ≤ r) :
    let F := muxFormula r hr
    let k := 2 ^ r
    F.constFree ∧
    (∀ σ, F.eval σ = muxFn r σ) ∧
    F.leaves = k * k * r + k * r ∧
    (∀ G : Formula (MuxVar r), (∀ σ, G.eval σ = muxFn r σ) → k * k * r + r ≤ G.leaves) ∧
    F.energy = 3 * 2 ^ (r - 1) * r + 2 ^ (r - 1) + r - 1 ∧
    (∀ L : ℕ, k * k * r + r ≤ L →
      F.energy ^ 2 ≤ 9 * k * k * r * r ∧
      F.energy ^ 2 < 9 * L * Nat.log 2 L ∧
      k * F.energy ≤ 3 * L) := by
  intro F k
  have hk_pos : 1 ≤ k := Nat.one_le_two_pow
  have hk_eq : k = 2 * 2 ^ (r - 1) := by
    dsimp [k]; conv_lhs => rw [show r = (r - 1) + 1 by omega]; rw [pow_succ']
  have hcf : F.constFree := orTree_constFree r _ fun i =>
    foldAndL_constFree _ _ (prefChain_constFree r i _ _) fun g hg => by
      rcases List.mem_map.mp hg with ⟨_, _, rfl⟩; trivial
  have hbr_eval : ∀ (i : Fin r → Bool) (σ : MuxVar r → Bool),
      (muxBranch r hr i).eval σ = true ↔
        (∀ t : Fin r, σ (.inl t) = i t) ∧ ∀ q : Fin (2 ^ r * r), σ (.inr (i, q)) = true := by
    intro i σ
    have hσ : σ = Sum.elim (fun t => σ (.inl t)) (fun p => σ (.inr p)) := funext fun v => by cases v <;> rfl
    rw [muxBranch, foldAndL_eval]
    conv_lhs => rw [hσ]
    rw [prefChain_eval]
    simp only [Bool.and_eq_true, decide_eq_true_eq, List.mem_map, List.mem_finRange, true_and,
      forall_exists_index, forall_apply_eq_imp_iff, Formula.eval, Sum.elim_inr]
    constructor
    · rintro ⟨h1, h2⟩; exact ⟨fun t => h1 t (by have := t.isLt; omega), h2⟩
    · rintro ⟨h1, h2⟩; exact ⟨fun t _ => h1 t, h2⟩
  have heval : ∀ σ, F.eval σ = muxFn r σ := by
    intro σ; apply Bool.eq_iff_iff.mpr
    dsimp only [F, muxFormula]; rw [orTree_eval]
    simp only [hbr_eval, muxFn, decide_eq_true_eq]
    constructor
    · rintro ⟨i, hi, hq⟩
      have heq : (fun j => σ (.inl j)) = i := funext hi
      rwa [heq]
    · intro hq; exact ⟨fun j => σ (.inl j), fun _ => rfl, hq⟩
  have hleaves : F.leaves = k * k * r + k * r := by
    dsimp only [F, muxFormula]; rw [orTree_leaves]
    have hbr_l : ∀ i, (muxBranch r hr i).leaves = r + k * r := fun i => by
      simp only [muxBranch, foldAndL_leaves, prefChain_leaves, List.map_map, Function.comp_def,
        Formula.leaves, List.map_const', List.sum_replicate, smul_eq_mul, mul_one,
        List.length_finRange, k]
      omega
    simp only [hbr_l, Finset.sum_const, Finset.card_univ, Fintype.card_fun, Fintype.card_bool,
      Fintype.card_fin, smul_eq_mul, k]
    ring
  have hlb : ∀ G : Formula (MuxVar r), (∀ σ, G.eval σ = muxFn r σ) → k * k * r + r ≤ G.leaves := by
    intro G hG
    have hess : ∀ v : MuxVar r, ∃ σ, G.eval (Function.update σ v false) ≠ G.eval (Function.update σ v true) := by
      rintro (j | ⟨i, q⟩)
      · let σ : MuxVar r → Bool
          | .inl _ => false
          | .inr ⟨i', _⟩ => decide (i' = fun _ => false)
        refine ⟨σ, ?_⟩
        rw [hG, hG]
        have h0 : muxFn r (Function.update σ (.inl j) false) = true := by
          simp only [muxFn, decide_eq_true_eq]
          intro q'
          have : (fun t => Function.update σ (.inl j) false (.inl t)) = fun _ => false := by
            funext t; by_cases h : t = j <;> simp [σ, h]
          rw [this]; simp [σ]
        have h1 : muxFn r (Function.update σ (.inl j) true) = false := by
          simp only [muxFn, decide_eq_false_iff_not, not_forall]
          refine ⟨⟨0, by positivity⟩, ?_⟩
          have hne_i : (fun t => Function.update σ (.inl j) true (.inl t)) ≠ fun _ => false := by
            intro heq; have := congrFun heq j; simp at this
          rw [Function.update_of_ne Sum.inr_ne_inl]
          simp only [σ, decide_eq_true_eq, hne_i, not_false_eq_true]
        rw [h0, h1]; decide
      · let σ : MuxVar r → Bool
          | .inl t => i t
          | .inr _ => true
        refine ⟨σ, ?_⟩
        rw [hG, hG]
        have h0 : muxFn r (Function.update σ (.inr (i, q)) false) = false := by
          simp only [muxFn, decide_eq_false_iff_not, not_forall]
          refine ⟨q, ?_⟩
          have : (fun t => Function.update σ (.inr (i, q)) false (.inl t)) = i := funext fun t => by simp [σ]
          rw [this]; simp
        have h1 : muxFn r (Function.update σ (.inr (i, q)) true) = true := by
          simp only [muxFn, decide_eq_true_eq]
          intro q'
          by_cases hq' : q' = q
          · subst hq'
            have : (fun t => Function.update σ (.inr (i, q')) true (.inl t)) = i := funext fun t => by simp [σ]
            rw [this]; simp
          · have hne : Sum.inr (i, q') ≠ (Sum.inr (i, q) : MuxVar r) := fun h => by
              injection h with h'; injection h'; exact hq' ‹_›
            have : (fun t => Function.update σ (.inr (i, q)) true (.inl t)) = i := funext fun t => by simp [σ]
            rw [this]; simp [Function.update_of_ne hne, σ]
        rw [h0, h1]; decide
    have hc := Formula.essential_leaves_ge G hess
    have hcard : Fintype.card (MuxVar r) = k * k * r + r := by
      simp only [MuxVar, Fintype.card_sum, Fintype.card_prod, Fintype.card_fun,
        Fintype.card_bool, Fintype.card_fin, k]; ring
    omega
  have hec_formula : ∀ (x : Fin r → Bool) (y : (Fin r → Bool) × Fin (2 ^ r * r) → Bool),
      F.ecAt (Sum.elim x y) =
        (∑ t : Fin r, if x t = false then 2 ^ (r - 1) else 0) +
        (2 ^ (r - 1) - 1) +
        ((List.finRange (2 ^ r * r)).takeWhile (fun q => y (x, q))).length +
        (if ∀ q : Fin (2 ^ r * r), y (x, q) = true then r else 0) := by
    intro x y
    have htree := orTree_ecAt_atMostOne (Sum.elim x y) r (muxBranch r hr) x fun i hi => by
      exact funext fun t => (((hbr_eval i _).mp hi).1 t).symm
    dsimp only [F, muxFormula]; rw [htree]
    have hbr_x_ev : (muxBranch r hr x).eval (Sum.elim x y) = decide (∀ q, y (x, q) = true) := by
      apply Bool.eq_iff_iff.mpr; rw [hbr_eval]; simp
    have hsum_br : ∑ i : Fin r → Bool, (muxBranch r hr i).ecAt (Sum.elim x y) =
        (∑ t : Fin r, if x t = false then 2 ^ (r - 1) else 0) +
        (2 ^ (r - 1) - 1) +
        ((List.finRange (2 ^ r * r)).takeWhile (fun q => y (x, q))).length := by
      have hterm : ∀ i : Fin r → Bool, (muxBranch r hr i).ecAt (Sum.elim x y) =
          (prefChain r i (r - 1) (by omega)).ecAt (Sum.elim x y) +
          if i = x then ((List.finRange (2 ^ r * r)).takeWhile (fun q => y (x, q))).length else 0 := by
        intro i
        rw [muxBranch]
        have hmap : ((List.finRange (2 ^ r * r)).map fun q => Formula.var (Sum.inr (i, q) : MuxVar r)) =
            ((List.finRange (2 ^ r * r)).map fun q => (Sum.inr (i, q) : MuxVar r)).map Formula.var := by
          rw [List.map_map]; rfl
        rw [hmap, foldAndL_ecAt_vars, prefChain_eval]
        congr 1
        have hcond : (decide (∀ t : Fin r, t.val ≤ r - 1 → x t = i t)) = decide (i = x) := by
          apply Bool.eq_iff_iff.mpr; simp only [decide_eq_true_eq, funext_iff]
          exact ⟨fun h t => (h t (by have := t.isLt; omega)).symm, fun h t _ => (h t).symm⟩
        simp only [hcond, decide_eq_true_eq]
        split_ifs with hix
        · subst hix; rw [List.takeWhile_map, List.length_map]; rfl
        · rfl
      simp only [hterm, Finset.sum_add_distrib, Finset.sum_ite_eq', Finset.mem_univ, ↓reduceIte]
      congr 1
      simp only [prefChain_ecAt, Finset.sum_add_distrib]
      congr 1
      · simp only [Finset.card_filter]
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun t _ => ?_
        have ht : t.val ≤ r - 1 := by have := t.isLt; omega
        cases hx : x t
        · simpa [ht, hx, ← Finset.card_filter] using card_coord_false r t
        · simp [hx]
      · simp only [Finset.card_filter]
        rw [Finset.sum_comm]
        rw [← sum_prefix_agree_cards r hr]
        refine Finset.sum_congr rfl fun t _ => ?_
        have ht : t.val ≤ r - 1 := by have := t.isLt; omega
        by_cases h1 : 1 ≤ t.val
        · simpa [h1, ht, ← Finset.card_filter] using card_prefix_agree r x t
        · simp [h1]
    rw [hsum_br, hbr_x_ev]; simp only [decide_eq_true_eq]
  have henergy : F.energy = 3 * 2 ^ (r - 1) * r + 2 ^ (r - 1) + r - 1 := by
    apply le_antisymm
    · rw [Formula.energy_le_iff]; intro σ
      rw [show σ = Sum.elim (fun t => σ (.inl t)) (fun p => σ (.inr p)) from funext fun v => by cases v <;> rfl,
          hec_formula]
      have h1 : ∑ t : Fin r, (if σ (.inl t) = false then 2 ^ (r - 1) else 0) ≤ 2 ^ (r - 1) * r := by
        calc _ ≤ ∑ _t : Fin r, 2 ^ (r - 1) := Finset.sum_le_sum fun _ _ => by split_ifs <;> omega
          _ = r * 2 ^ (r - 1) := by simp
          _ = 2 ^ (r - 1) * r := mul_comm _ _
      have h2 : ((List.finRange (2 ^ r * r)).takeWhile (fun q => σ (.inr (fun t => σ (.inl t), q)))).length ≤ 2 * 2 ^ (r - 1) * r := by
        calc _ ≤ (List.finRange (2 ^ r * r)).length := List.Sublist.length_le (List.takeWhile_sublist _)
          _ = k * r := by simp [k]
          _ = 2 * 2 ^ (r - 1) * r := by rw [hk_eq]
      have h3 : (if ∀ q, σ (.inr (fun t => σ (.inl t), q)) = true then r else 0) ≤ r := by split_ifs <;> omega
      have h4 : 1 ≤ 2 ^ (r - 1) := Nat.one_le_two_pow
      have h3m : 3 * 2 ^ (r - 1) * r = 2 ^ (r - 1) * r + 2 * 2 ^ (r - 1) * r := by ring
      omega
    · have h0 := F.ecAt_le_energy (Sum.elim (fun _ => false) (fun _ => true))
      rw [hec_formula] at h0
      have htw_all : ∀ l : List (Fin (2 ^ r * r)), l.takeWhile (fun _ => true) = l := fun l => by
        induction l with
        | nil => rfl
        | cons _ _ ih => simp [ih]
      simp only [↓reduceIte, Finset.sum_const, Finset.card_univ, Fintype.card_fin, smul_eq_mul,
        htw_all, List.length_finRange, implies_true] at h0
      have h4 : 1 ≤ 2 ^ (r - 1) := Nat.one_le_two_pow
      have hkr : 2 ^ r * r = 2 * 2 ^ (r - 1) * r := by rw [← hk_eq]
      have hcomm : r * 2 ^ (r - 1) = 2 ^ (r - 1) * r := mul_comm _ _
      have h3m : 3 * 2 ^ (r - 1) * r = 2 ^ (r - 1) * r + 2 * 2 ^ (r - 1) * r := by ring
      omega
  refine ⟨hcf, heval, hleaves, hlb, henergy, fun L hL => ?_⟩
  have hE_le : F.energy ≤ 3 * k * r := by
    have h4 : 1 ≤ 2 ^ (r - 1) := Nat.one_le_two_pow
    have h5 : 2 ^ (r - 1) ≤ 2 ^ (r - 1) * r := Nat.le_mul_of_pos_right _ (by omega)
    have h6 : r ≤ 2 ^ (r - 1) * r := Nat.le_mul_of_pos_left _ (by omega)
    have h6m : 3 * k * r = 6 * (2 ^ (r - 1) * r) := by rw [hk_eq]; ring
    have h3m : 3 * 2 ^ (r - 1) * r = 3 * (2 ^ (r - 1) * r) := by ring
    omega
  have hsq : F.energy ^ 2 ≤ 9 * k * k * r * r := by
    have : F.energy ^ 2 ≤ (3 * k * r) ^ 2 := Nat.pow_le_pow_left hE_le 2
    nlinarith
  have hlog : r ≤ Nat.log 2 L := by
    apply (Nat.le_log_iff_pow_le (by omega) (by nlinarith)).mpr
    have h1 : k ≤ k * k := Nat.le_mul_of_pos_right _ hk_pos
    have h2 : k * k ≤ k * k * r := Nat.le_mul_of_pos_right _ (by omega)
    dsimp [k] at h1 h2 hL; omega
  have hlt : 9 * k * k * r * r < 9 * L * Nat.log 2 L := by
    have h1 : k * k * r < L := by omega
    have h2 : 9 * (k * k * r) * r < 9 * L * r := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
    have h3 : 9 * L * r ≤ 9 * L * Nat.log 2 L := Nat.mul_le_mul_left _ hlog
    nlinarith
  have hrat : k * F.energy ≤ 3 * L := by
    have h1 : k * F.energy ≤ k * (3 * k * r) := Nat.mul_le_mul_left _ hE_le
    nlinarith
  exact ⟨hsq, lt_of_le_of_lt hsq hlt, hrat⟩

end OpenMath.Dinesh180807199FormulaEnergy
