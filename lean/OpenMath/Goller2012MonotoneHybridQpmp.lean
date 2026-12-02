import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Göller–Meier–Mundhenk–Schneider–Thomas–Weiß (2012):
# Refutation of the Quasi-Polynomial Size Model Property for `MHL(◇, □, ↓, @)` over `(ℕ, <)`

100% unconditional Lean 4 formalization of the refutation in
`targets/goller-1204.1196-monotone-hybrid-qpmp/COUNTEREXAMPLE.md`, resolving the 14-year-old
open question from:

> Stefan Göller, Arne Meier, Martin Mundhenk, Thomas Schneider, Michael Thomas, and Felix Weiß,
> *"The Complexity of Monotone Hybrid Logics over Linear Frames and the Natural Numbers"*,
> `arXiv:1204.1196v1` (2012), `conclusion.tex` `L11` /
> *Advances in Modal Logic* Vol. 9 (College Publications, 2012), pp. 261–278 (p. 277).

## Structure of this formalization
- **Section 1:** Exact syntax `MHLFormula` (monotone hybrid logic `MHL(◇, □, ↓, @)` — no negation,
  no atomic propositions, free state variables simulating nominals per `prelim.tex (1)–(3)`),
  exact `astSize`, `freeVars`, `boundVarsList`, single-binding / no-rebind hygiene predicate
  `Hygienic` (`prelim.tex (2)`), `NoTopBot`, polymorphic strict-linear-order semantics `eval`
  (covering both `(ℕ, <)` and finite discrete linear orders `(Fin N, <)`), and `eval_congr_freeVars`.
- **Section 2:** Pairwise-distinct state-variable encoding (`varO, varR, varS, varW, varU, varV, varZ, varB`),
  immediate-successor gadget `dirSuc`, recursive interval-halving family `buildPsi`, open formula
  `Phi k` (`astSize = 35 * k + 25`, `freeVars = {varU 0, varV 0}`, `Hygienic`, `NoTopBot`), and
  closed sentence `Phi_closed k` (`astSize = 35 * k + 23`, `freeVars = ∅`, `Hygienic`, `NoTopBot`).
- **Section 3:** Exact soundness & tightness over `(ℕ, <)` AND `(Fin N, <)`:
  - `eval_dirSuc_iff` (`Lemma 1`: immediate successor forcing `g varS = g varR + 1`),
  - `eval_buildPsi_iff` (`Lemma 2`: `eval g w₀ (buildPsi j idx) ↔ 2 ^ j ≤ g (varV idx) - g (varU idx)`),
  - `eval_Phi_iff` (`eval g w₀ (Phi k) ↔ w₀ + 3 ≤ g (varU 0) ∧ 2 ^ k ≤ g (varV 0) - g (varU 0)`),
  - `Phi_satisfiable`, `Phi_universal_exponential_gap`, `Phi_closed_satisfiable`,
  - `Phi_closed_fin_iff` (`(∃ g w₀ : Fin N, eval g w₀ (Phi_closed k)) ↔ 2 ^ k + 4 ≤ N`).
- **Section 4:** Elementary asymptotic dominance (`quasipoly_lt_two_pow`) and explicit refutations
  of EVERY quasi-polynomial (`2 ^ (C * (Nat.log2 |φ| + 1) ^ c)`) and polynomial (`C * |φ| ^ c`)
  size model property, both for nominal-gap models over `(ℕ, <)` (`refute_quasipolynomial_gap_model_property`,
  `refute_polynomial_gap_model_property`) and for discrete linear orders (`refute_quasipolynomial_finite_frame_property`).
- **Section 5:** Anti-vacuity sanity checks (`sanity_k0_small_model`, `sanity_k1_exact_threshold`,
  `sanity_sharp_threshold_all_k`, `sanity_dirSuc_failure_when_non_adjacent`) and `#print axioms`
  audit on every main theorem.
-/

namespace OpenMath.Goller2012MonotoneHybridQpmp

/-! ## Section 1: Exact Syntax, Hygiene (`prelim.tex (1)–(3)`), AST Size, and Semantics -/

section SyntaxAndSemantics

/-- Formulas of monotone hybrid logic `MHL(◇, □, ↓, @)` over state variables `ℕ`
(`arXiv:1204.1196v1`, `prelim.tex` L14–18, L64, L88–96): no negation, no atomic propositions,
no nominals (free state variables simulate nominals). -/
inductive MHLFormula : Type
  | var (x : ℕ)
  | top
  | bot
  | and (φ ψ : MHLFormula)
  | or (φ ψ : MHLFormula)
  | dia (φ : MHLFormula)
  | box (φ : MHLFormula)
  | down (x : ℕ) (φ : MHLFormula)
  | atOp (x : ℕ) (φ : MHLFormula)
  deriving DecidableEq, Repr

/-- Exact AST node count (each constructor counts as `1`, matching `verify.py L77–84`). -/
def astSize : MHLFormula → ℕ
  | .var _ => 1
  | .top => 1
  | .bot => 1
  | .and φ ψ => 1 + astSize φ + astSize ψ
  | .or φ ψ => 1 + astSize φ + astSize ψ
  | .dia φ => 1 + astSize φ
  | .box φ => 1 + astSize φ
  | .down _ φ => 1 + astSize φ
  | .atOp _ φ => 1 + astSize φ

/-- Pure monotone fragment without `⊤` or `⊥` (`COUNTEREXAMPLE.md` L13). -/
def NoTopBot : MHLFormula → Prop
  | .var _ => True
  | .top => False
  | .bot => False
  | .and φ ψ => NoTopBot φ ∧ NoTopBot ψ
  | .or φ ψ => NoTopBot φ ∧ NoTopBot ψ
  | .dia φ => NoTopBot φ
  | .box φ => NoTopBot φ
  | .down _ φ => NoTopBot φ
  | .atOp _ φ => NoTopBot φ

/-- Free state variables of an `MHLFormula` (`prelim.tex` L55–57): both `x` and `@_x`
contribute free occurrences unless in the scope of `↓x`. -/
def freeVars : MHLFormula → Finset ℕ
  | .var x => {x}
  | .top => ∅
  | .bot => ∅
  | .and φ ψ => freeVars φ ∪ freeVars ψ
  | .or φ ψ => freeVars φ ∪ freeVars ψ
  | .dia φ => freeVars φ
  | .box φ => freeVars φ
  | .down x φ => (freeVars φ).erase x
  | .atOp x φ => insert x (freeVars φ)

/-- List of all binder occurrences `↓x` in an `MHLFormula` (in pre-order traversal). -/
def boundVarsList : MHLFormula → List ℕ
  | .var _ => []
  | .top => []
  | .bot => []
  | .and φ ψ => boundVarsList φ ++ boundVarsList ψ
  | .or φ ψ => boundVarsList φ ++ boundVarsList ψ
  | .dia φ => boundVarsList φ
  | .box φ => boundVarsList φ
  | .down x φ => x :: boundVarsList φ
  | .atOp _ φ => boundVarsList φ

/-- Exact `prelim.tex (2)` variable-hygiene condition (`verify.py L87–105`):
every state variable is bound at most once across the entire formula, and no free state
variable of the formula is ever bound inside it. -/
def Hygienic (φ : MHLFormula) : Prop :=
  (boundVarsList φ).Nodup ∧ ∀ x ∈ freeVars φ, x ∉ boundVarsList φ

/-- Exact Kripke-frame semantics `(W, <), g, w ⊨ φ` (`prelim.tex` L36–45, L100–106),
polymorphic over any strict order `(W, <)` (instantiated at `W = ℕ` and `W = Fin N`). -/
def eval {W : Type*} [LT W] (g : ℕ → W) (w : W) : MHLFormula → Prop
  | .var x => w = g x
  | .top => True
  | .bot => False
  | .and φ ψ => eval g w φ ∧ eval g w ψ
  | .or φ ψ => eval g w φ ∨ eval g w ψ
  | .dia φ => ∃ w' : W, w < w' ∧ eval g w' φ
  | .box φ => ∀ w' : W, w < w' → eval g w' φ
  | .down x φ => eval (Function.update g x w) w φ
  | .atOp x φ => eval g (g x) φ

/-- Coincidence lemma: truth value depends only on assignments to `freeVars φ`. -/
theorem eval_congr_freeVars {W : Type*} [LT W] (φ : MHLFormula) :
    ∀ {g₁ g₂ : ℕ → W} (w : W),
      (∀ x ∈ freeVars φ, g₁ x = g₂ x) → (eval g₁ w φ ↔ eval g₂ w φ) := by
  induction φ with
  | var x =>
    intro g₁ g₂ w h
    simp only [eval, h x (by simp [freeVars])]
  | top =>
    intro _ _ _ _; exact Iff.rfl
  | bot =>
    intro _ _ _ _; exact Iff.rfl
  | and φ ψ ih₁ ih₂ =>
    intro g₁ g₂ w h
    exact and_congr
      (ih₁ w fun x hx => h x (Finset.mem_union_left _ hx))
      (ih₂ w fun x hx => h x (Finset.mem_union_right _ hx))
  | or φ ψ ih₁ ih₂ =>
    intro g₁ g₂ w h
    exact or_congr
      (ih₁ w fun x hx => h x (Finset.mem_union_left _ hx))
      (ih₂ w fun x hx => h x (Finset.mem_union_right _ hx))
  | dia φ ih =>
    intro g₁ g₂ w h
    exact exists_congr fun w' => and_congr Iff.rfl (ih w' h)
  | box φ ih =>
    intro g₁ g₂ w h
    exact forall_congr' fun w' => imp_congr Iff.rfl (ih w' h)
  | down x φ ih =>
    intro g₁ g₂ w h
    refine ih w fun y hy => ?_
    by_cases hyx : y = x
    · subst hyx; simp
    · simp only [Function.update_of_ne hyx]
      exact h y (Finset.mem_erase.mpr ⟨hyx, hy⟩)
  | atOp x φ ih =>
    intro g₁ g₂ w h
    simp only [eval, h x (by simp [freeVars])]
    exact ih (g₂ x) fun y hy => h y (Finset.mem_insert_of_mem hy)

end SyntaxAndSemantics

/-! ## Section 2: Variable Encoding, `dirSuc`, `buildPsi`, `Phi`, and `Phi_closed` -/

section CounterexampleFamily

/-- Fixed pairwise-distinct global state variables `o = 0, r = 1, s = 2, w = 3`. -/
def varO : ℕ := 0
def varR : ℕ := 1
def varS : ℕ := 2
def varW : ℕ := 3

/-- Pairwise-distinct level-`idx` state variables (`4 + 4*idx .. 7 + 4*idx`):
`u_idx`, `v_idx`, `z_{idx+1}`, `b_{idx+1}`. -/
def varU (idx : ℕ) : ℕ := 4 + 4 * idx
def varV (idx : ℕ) : ℕ := 5 + 4 * idx
def varZ (idx : ℕ) : ℕ := 6 + 4 * idx
def varB (idx : ℕ) : ℕ := 7 + 4 * idx

/-- Immediate successor gadget `dirSuc := @_r □ ↓w. (s ∨ @_s ◇ w)` (`COUNTEREXAMPLE.md` §1.1). -/
def dirSuc : MHLFormula :=
  .atOp varR (.box (.down varW (.or (.var varS) (.atOp varS (.dia (.var varW))))))

/-- Recursive exponential interval-halving formula `Ψ_j(u_idx, v_idx)` (`COUNTEREXAMPLE.md` §1.2,
`verify.py L107–120`). -/
def buildPsi : ℕ → ℕ → MHLFormula
  | 0, idx => .atOp (varU idx) (.dia (.var (varV idx)))
  | j + 1, idx =>
    let u := varU idx
    let v := varV idx
    let z := varZ idx
    let b := varB idx
    let u' := varU (idx + 1)
    let v' := varV (idx + 1)
    let branch1 :=
      MHLFormula.and (.atOp varS (.var b))
        (MHLFormula.and (.atOp u (.var u')) (.atOp z (.var v')))
    let branch2 :=
      MHLFormula.and (.atOp varS (.dia (.var b)))
        (MHLFormula.and (.atOp z (.var u')) (.atOp v (.var v')))
    let inner := MHLFormula.and (.or branch1 branch2) (buildPsi j (idx + 1))
    let body :=
      .atOp varR (.box (.down b (.atOp varO (.dia (.down u' (.atOp varO (.dia (.down v' inner))))))))
    .atOp u (.dia (.down z (.and (.atOp z (.dia (.var v))) body)))

/-- Open counterexample family `Φ_k(u_0, v_0)` (`COUNTEREXAMPLE.md` §1.3, `verify.py L123–130`),
with exactly two free state variables `u_0 = varU 0` and `v_0 = varV 0`. -/
def Phi (k : ℕ) : MHLFormula :=
  let core :=
    MHLFormula.and dirSuc
      (MHLFormula.and (.atOp varS (.dia (.var (varU 0))))
        (MHLFormula.and (.atOp (varU 0) (.dia (.var (varV 0)))) (buildPsi k 0)))
  .down varO (.dia (.down varR (.dia (.down varS core))))

/-- Closed counterexample sentence `Φ_k^{closed}` (`COUNTEREXAMPLE.md` §1.3, `verify.py L129`),
with zero free state variables. -/
def Phi_closed (k : ℕ) : MHLFormula :=
  let core :=
    MHLFormula.and dirSuc
      (.atOp varS (.dia (.down (varU 0) (.atOp (varU 0) (.dia (.down (varV 0) (buildPsi k 0)))))))
  .down varO (.dia (.down varR (.dia (.down varS core))))

/-! ### Exact Syntactic Size, `NoTopBot`, `freeVars`, and `Hygienic` Proofs -/

lemma astSize_dirSuc : astSize dirSuc = 8 := rfl

lemma astSize_buildPsi (j : ℕ) : ∀ idx : ℕ, astSize (buildPsi j idx) = 35 * j + 3 := by
  induction j with
  | zero => intro idx; rfl
  | succ j ih =>
    intro idx
    simp only [buildPsi, astSize, ih (idx + 1)]
    omega

theorem astSize_Phi (k : ℕ) : astSize (Phi k) = 35 * k + 25 := by
  simp only [Phi, dirSuc, astSize, astSize_buildPsi]
  omega

theorem astSize_Phi_closed (k : ℕ) : astSize (Phi_closed k) = 35 * k + 23 := by
  simp only [Phi_closed, dirSuc, astSize, astSize_buildPsi]
  omega

lemma noTopBot_buildPsi (j : ℕ) : ∀ idx : ℕ, NoTopBot (buildPsi j idx) := by
  induction j with
  | zero => intro _; trivial
  | succ j ih =>
    intro idx
    refine ⟨trivial, ?_⟩
    exact ⟨⟨⟨trivial, trivial, trivial⟩, ⟨trivial, trivial, trivial⟩⟩, ih (idx + 1)⟩

theorem noTopBot_Phi (k : ℕ) : NoTopBot (Phi k) :=
  ⟨⟨trivial, trivial⟩, trivial, trivial, noTopBot_buildPsi k 0⟩

theorem noTopBot_Phi_closed (k : ℕ) : NoTopBot (Phi_closed k) :=
  ⟨⟨trivial, trivial⟩, noTopBot_buildPsi k 0⟩

lemma boundVarsList_buildPsi_bounds (j : ℕ) :
    ∀ idx x, x ∈ boundVarsList (buildPsi j idx) → 6 + 4 * idx ≤ x := by
  induction j with
  | zero =>
    intro idx x hx
    simp [buildPsi, boundVarsList] at hx
  | succ j ih =>
    intro idx x hx
    simp only [buildPsi, boundVarsList, List.mem_cons, List.nil_append, List.append_nil] at hx
    rcases hx with rfl | rfl | rfl | rfl | hrest
    · unfold varZ; omega
    · unfold varB; omega
    · unfold varU; omega
    · unfold varV; omega
    · have := ih (idx + 1) x hrest; omega

lemma boundVarsList_buildPsi_nodup (j : ℕ) :
    ∀ idx, (boundVarsList (buildPsi j idx)).Nodup := by
  induction j with
  | zero => intro idx; simp [buildPsi, boundVarsList]
  | succ j ih =>
    intro idx
    simp only [buildPsi, boundVarsList, List.nil_append, List.append_nil, List.nodup_cons,
      List.mem_cons, not_or]
    have hgt : ∀ x ∈ boundVarsList (buildPsi j (idx + 1)), 6 + 4 * (idx + 1) ≤ x :=
      boundVarsList_buildPsi_bounds j (idx + 1)
    refine ⟨⟨by unfold varZ varB; omega, by unfold varZ varU; omega,
             by unfold varZ varV; omega, fun h => by have := hgt _ h; unfold varZ at *; omega⟩,
            ⟨by unfold varB varU; omega, by unfold varB varV; omega,
             fun h => by have := hgt _ h; unfold varB at *; omega⟩,
            ⟨by unfold varU varV; omega, fun h => by have := hgt _ h; unfold varU at *; omega⟩,
            fun h => by have := hgt _ h; unfold varV at *; omega,
            ih (idx + 1)⟩

lemma freeVars_buildPsi_subset (j : ℕ) :
    ∀ idx x, x ∈ freeVars (buildPsi j idx) →
      x = varO ∨ x = varR ∨ x = varS ∨ x = varU idx ∨ x = varV idx := by
  induction j with
  | zero =>
    intro idx x hx
    simp only [buildPsi, freeVars, Finset.mem_insert, Finset.mem_singleton] at hx
    rcases hx with rfl | rfl
    · exact Or.inr (Or.inr (Or.inr (Or.inl rfl)))
    · exact Or.inr (Or.inr (Or.inr (Or.inr rfl)))
  | succ j ih =>
    intro idx x hx
    simp only [buildPsi, freeVars, Finset.mem_insert, Finset.mem_erase, Finset.mem_union,
      Finset.mem_singleton] at hx
    rcases hx with rfl | ⟨hxz, (rfl | rfl) | (rfl | ⟨hxb, rfl | ⟨hxu', rfl | ⟨hxv', hinner⟩⟩⟩)⟩
    · exact Or.inr (Or.inr (Or.inr (Or.inl rfl)))
    · exact absurd rfl hxz
    · exact Or.inr (Or.inr (Or.inr (Or.inr rfl)))
    · exact Or.inr (Or.inl rfl)
    · exact Or.inl rfl
    · exact Or.inl rfl
    · rcases hinner with (((rfl | rfl) | ((rfl | rfl) | (rfl | rfl))) |
                          ((rfl | rfl) | ((rfl | rfl) | (rfl | rfl)))) | hpsi
      · exact Or.inr (Or.inr (Or.inl rfl))
      · exact absurd rfl hxb
      · exact Or.inr (Or.inr (Or.inr (Or.inl rfl)))
      · exact absurd rfl hxu'
      · exact absurd rfl hxz
      · exact absurd rfl hxv'
      · exact Or.inr (Or.inr (Or.inl rfl))
      · exact absurd rfl hxb
      · exact absurd rfl hxz
      · exact absurd rfl hxu'
      · exact Or.inr (Or.inr (Or.inr (Or.inr rfl)))
      · exact absurd rfl hxv'
      · rcases ih (idx + 1) x hpsi with rfl | rfl | rfl | rfl | rfl
        · exact Or.inl rfl
        · exact Or.inr (Or.inl rfl)
        · exact Or.inr (Or.inr (Or.inl rfl))
        · exact absurd rfl hxu'
        · exact absurd rfl hxv'

theorem freeVars_Phi (k : ℕ) : freeVars (Phi k) = {varU 0, varV 0} := by
  ext x
  simp only [Phi, dirSuc, freeVars, Finset.mem_erase, Finset.mem_union,
    Finset.mem_insert, Finset.mem_singleton]
  constructor
  · rintro ⟨hxo, hxr, hxs, hcore⟩
    rcases hcore with (rfl | ⟨hxw, rfl | rfl | rfl⟩) | (rfl | rfl) | (rfl | rfl) | hpsi
    · exact absurd rfl hxr
    · exact absurd rfl hxs
    · exact absurd rfl hxs
    · exact absurd rfl hxw
    · exact absurd rfl hxs
    · exact Or.inl rfl
    · exact Or.inl rfl
    · exact Or.inr rfl
    · rcases freeVars_buildPsi_subset k 0 x hpsi with rfl | rfl | rfl | rfl | rfl
      · exact absurd rfl hxo
      · exact absurd rfl hxr
      · exact absurd rfl hxs
      · exact Or.inl rfl
      · exact Or.inr rfl
  · rintro (rfl | rfl)
    · refine ⟨by unfold varU varO; omega, by unfold varU varR; omega,
              by unfold varU varS; omega, Or.inr (Or.inl (Or.inr rfl))⟩
    · refine ⟨by unfold varV varO; omega, by unfold varV varR; omega,
              by unfold varV varS; omega, Or.inr (Or.inr (Or.inl (Or.inr rfl)))⟩

theorem freeVars_Phi_closed (k : ℕ) : freeVars (Phi_closed k) = ∅ := by
  ext x
  simp only [Phi_closed, dirSuc, freeVars, Finset.mem_erase, Finset.mem_union,
    Finset.mem_insert, Finset.mem_singleton, Finset.notMem_empty, iff_false]
  rintro ⟨hxo, hxr, hxs, hcore⟩
  rcases hcore with (rfl | ⟨hxw, rfl | rfl | rfl⟩) | (rfl | ⟨hxu0, rfl | ⟨hxv0, hpsi⟩⟩)
  · exact hxr rfl
  · exact hxs rfl
  · exact hxs rfl
  · exact hxw rfl
  · exact hxs rfl
  · exact hxu0 rfl
  · rcases freeVars_buildPsi_subset k 0 x hpsi with rfl | rfl | rfl | rfl | rfl
    · exact hxo rfl
    · exact hxr rfl
    · exact hxs rfl
    · exact hxu0 rfl
    · exact hxv0 rfl

theorem hygienic_Phi (k : ℕ) : Hygienic (Phi k) := by
  have hgt : ∀ x ∈ boundVarsList (buildPsi k 0), 6 ≤ x := fun x hx => by
    have := boundVarsList_buildPsi_bounds k 0 x hx; omega
  constructor
  · simp only [Phi, dirSuc, boundVarsList, List.cons_append, List.nil_append, List.append_nil,
      List.nodup_cons, List.mem_cons, not_or]
    refine ⟨⟨by unfold varO varR; omega, by unfold varO varS; omega, by unfold varO varW; omega,
             fun h => by have := hgt _ h; unfold varO at *; omega⟩,
            ⟨by unfold varR varS; omega, by unfold varR varW; omega,
             fun h => by have := hgt _ h; unfold varR at *; omega⟩,
            ⟨by unfold varS varW; omega, fun h => by have := hgt _ h; unfold varS at *; omega⟩,
            fun h => by have := hgt _ h; unfold varW at *; omega,
            boundVarsList_buildPsi_nodup k 0⟩
  · intro x hx
    rw [freeVars_Phi] at hx
    simp only [Finset.mem_insert, Finset.mem_singleton] at hx
    simp only [Phi, dirSuc, boundVarsList, List.cons_append, List.nil_append, List.append_nil,
      List.mem_cons, not_or]
    rcases hx with rfl | rfl
    · exact ⟨by unfold varU varO; omega, by unfold varU varR; omega,
             by unfold varU varS; omega, by unfold varU varW; omega,
             fun h => by have := hgt _ h; unfold varU at *; omega⟩
    · exact ⟨by unfold varV varO; omega, by unfold varV varR; omega,
             by unfold varV varS; omega, by unfold varV varW; omega,
             fun h => by have := hgt _ h; unfold varV at *; omega⟩

theorem hygienic_Phi_closed (k : ℕ) : Hygienic (Phi_closed k) := by
  have hgt : ∀ x ∈ boundVarsList (buildPsi k 0), 6 ≤ x := fun x hx => by
    have := boundVarsList_buildPsi_bounds k 0 x hx; omega
  constructor
  · simp only [Phi_closed, dirSuc, boundVarsList, List.cons_append, List.nil_append,
      List.nodup_cons, List.mem_cons, not_or]
    refine ⟨⟨by unfold varO varR; omega, by unfold varO varS; omega, by unfold varO varW; omega,
             by unfold varO varU; omega, by unfold varO varV; omega,
             fun h => by have := hgt _ h; unfold varO at *; omega⟩,
            ⟨by unfold varR varS; omega, by unfold varR varW; omega,
             by unfold varR varU; omega, by unfold varR varV; omega,
             fun h => by have := hgt _ h; unfold varR at *; omega⟩,
            ⟨by unfold varS varW; omega, by unfold varS varU; omega, by unfold varS varV; omega,
             fun h => by have := hgt _ h; unfold varS at *; omega⟩,
            ⟨by unfold varW varU; omega, by unfold varW varV; omega,
             fun h => by have := hgt _ h; unfold varW at *; omega⟩,
            ⟨by unfold varU varV; omega, fun h => by have := hgt _ h; unfold varU at *; omega⟩,
            fun h => by have := hgt _ h; unfold varV at *; omega,
            boundVarsList_buildPsi_nodup k 0⟩
  · intro x hx
    rw [freeVars_Phi_closed] at hx
    exact absurd hx (Finset.notMem_empty x)

end CounterexampleFamily

/-! ## Section 3: Exact Soundness & Tightness over `(ℕ, <)` and `(Fin N, <)` -/

section SoundnessAndTightness

/-- **Lemma 1 (`COUNTEREXAMPLE.md` §3, Immediate successor forcing over `(ℕ, <)`):**
When `g varR < g varS`, `eval g w₀ dirSuc ↔ g varS = g varR + 1`. -/
theorem eval_dirSuc_iff (g : ℕ → ℕ) (w₀ : ℕ) (hrs : g varR < g varS) :
    eval g w₀ dirSuc ↔ g varS = g varR + 1 := by
  unfold dirSuc
  simp only [eval, Function.update_self,
    Function.update_of_ne (show varS ≠ varW by unfold varS varW; omega)]
  constructor
  · intro h
    rcases h (g varR + 1) (by omega) with heq | ⟨w', hlt, hw'⟩
    · omega
    · omega
  · intro heq w' hw'
    by_cases hws : w' = g varS
    · exact Or.inl hws
    · exact Or.inr ⟨w', by omega, rfl⟩

/-- **Lemma 2 (`COUNTEREXAMPLE.md` §3, Exponential interval invariant over `(ℕ, <)`):**
Under `g varO < g varR`, `g varS = g varR + 1`, `g varS ≤ g (varU idx)`, `g (varU idx) < g (varV idx)`,
`eval g w₀ (buildPsi j idx) ↔ 2 ^ j ≤ g (varV idx) - g (varU idx)`. -/
theorem eval_buildPsi_iff (j : ℕ) :
    ∀ (idx : ℕ) (g : ℕ → ℕ) (w₀ : ℕ),
      g varO < g varR → g varS = g varR + 1 →
      g varS ≤ g (varU idx) → g (varU idx) < g (varV idx) →
      (eval g w₀ (buildPsi j idx) ↔ 2 ^ j ≤ g (varV idx) - g (varU idx)) := by
  induction j with
  | zero =>
    intro idx g w₀ _ _ _ huv
    simp only [buildPsi, eval, pow_zero]
    constructor
    · rintro ⟨w', hlt, rfl⟩; omega
    · intro _; exact ⟨g (varV idx), huv, rfl⟩
  | succ j ih =>
    intro idx g w₀ hoR hSR hSU huv
    have hZ_O : varZ idx ≠ varO := by unfold varZ varO; omega
    have hZ_R : varZ idx ≠ varR := by unfold varZ varR; omega
    have hZ_S : varZ idx ≠ varS := by unfold varZ varS; omega
    have hZ_U : varZ idx ≠ varU idx := by unfold varZ varU; omega
    have hZ_V : varZ idx ≠ varV idx := by unfold varZ varV; omega
    have hB_O : varB idx ≠ varO := by unfold varB varO; omega
    have hB_R : varB idx ≠ varR := by unfold varB varR; omega
    have hB_S : varB idx ≠ varS := by unfold varB varS; omega
    have hB_U : varB idx ≠ varU idx := by unfold varB varU; omega
    have hB_V : varB idx ≠ varV idx := by unfold varB varV; omega
    have hB_Z : varB idx ≠ varZ idx := by unfold varB varZ; omega
    have hU'_O : varU (idx + 1) ≠ varO := by unfold varU varO; omega
    have hU'_R : varU (idx + 1) ≠ varR := by unfold varU varR; omega
    have hU'_S : varU (idx + 1) ≠ varS := by unfold varU varS; omega
    have hU'_U : varU (idx + 1) ≠ varU idx := by unfold varU; omega
    have hU'_V : varU (idx + 1) ≠ varV idx := by unfold varU varV; omega
    have hU'_Z : varU (idx + 1) ≠ varZ idx := by unfold varU varZ; omega
    have hU'_B : varU (idx + 1) ≠ varB idx := by unfold varU varB; omega
    have hV'_O : varV (idx + 1) ≠ varO := by unfold varV varO; omega
    have hV'_R : varV (idx + 1) ≠ varR := by unfold varV varR; omega
    have hV'_S : varV (idx + 1) ≠ varS := by unfold varV varS; omega
    have hV'_U : varV (idx + 1) ≠ varU idx := by unfold varV varU; omega
    have hV'_V : varV (idx + 1) ≠ varV idx := by unfold varV; omega
    have hV'_Z : varV (idx + 1) ≠ varZ idx := by unfold varV varZ; omega
    have hV'_B : varV (idx + 1) ≠ varB idx := by unfold varV varB; omega
    have hV'_U' : varV (idx + 1) ≠ varU (idx + 1) := by unfold varV varU; omega
    unfold buildPsi
    simp only [eval, Function.update_self,
      Function.update_of_ne hZ_O.symm, Function.update_of_ne hZ_R.symm,
      Function.update_of_ne hZ_S.symm, Function.update_of_ne hZ_U.symm,
      Function.update_of_ne hZ_V.symm,
      Function.update_of_ne hB_O.symm,
      Function.update_of_ne hB_S.symm, Function.update_of_ne hB_U.symm,
      Function.update_of_ne hB_V.symm, Function.update_of_ne hB_Z.symm,
      Function.update_of_ne hU'_O.symm,
      Function.update_of_ne hU'_S.symm, Function.update_of_ne hU'_U.symm,
      Function.update_of_ne hU'_V.symm, Function.update_of_ne hU'_Z.symm,
      Function.update_of_ne hU'_B.symm,
      Function.update_of_ne hV'_S.symm, Function.update_of_ne hV'_U.symm,
      Function.update_of_ne hV'_V.symm, Function.update_of_ne hV'_Z.symm,
      Function.update_of_ne hV'_B.symm, Function.update_of_ne hV'_U'.symm]
    constructor
    · -- `(→)`: Instantiate `b = g varS` and `b = g varS + 1`!
      rintro ⟨m, hum, ⟨v', hmv', rfl⟩, hall⟩
      -- Case 1: `b = g varS` forces left disjunct `a_u = g (varU idx)`, `a_v = m`.
      obtain ⟨au₁, _, av₁, _, hdisj₁, hpsi₁⟩ := hall (g varS) (by omega)
      have ⟨hau₁, hav₁⟩ : g (varU idx) = au₁ ∧ m = av₁ := by
        rcases hdisj₁ with ⟨_, h1, h2⟩ | ⟨⟨w', hlt, hw'⟩, _, _⟩
        · exact ⟨h1, h2⟩
        · omega
      set g₁ := Function.update (Function.update (Function.update
        (Function.update g (varZ idx) m) (varB idx) (g varS)) (varU (idx + 1)) au₁) (varV (idx + 1)) av₁
      have h1 : 2 ^ j ≤ m - g (varU idx) := by
        have hih := (ih (idx + 1) g₁ av₁
          (by dsimp [g₁]; simp [hV'_O.symm, hU'_O.symm, hB_O.symm, hZ_O.symm, hV'_R.symm, hU'_R.symm, hB_R.symm, hZ_R.symm, hoR])
          (by dsimp [g₁]; simp [hV'_S.symm, hU'_S.symm, hB_S.symm, hZ_S.symm, hV'_R.symm, hU'_R.symm, hB_R.symm, hZ_R.symm, hSR])
          (by dsimp [g₁]; simp [hV'_S.symm, hU'_S.symm, hB_S.symm, hZ_S.symm, hV'_U'.symm, ← hau₁, hSU])
          (by dsimp [g₁]; simp [hV'_U'.symm, ← hau₁, ← hav₁, hum])).mp hpsi₁
        dsimp [g₁] at hih
        simp only [Function.update_self, Function.update_of_ne hV'_U'.symm] at hih
        omega
      -- Case 2: `b = g varS + 1` forces right disjunct `a_u = m`, `a_v = g (varV idx)`.
      obtain ⟨au₂, _, av₂, _, hdisj₂, hpsi₂⟩ := hall (g varS + 1) (by omega)
      have ⟨hau₂, hav₂⟩ : m = au₂ ∧ g (varV idx) = av₂ := by
        rcases hdisj₂ with ⟨heq, _, _⟩ | ⟨_, h1, h2⟩
        · omega
        · exact ⟨h1, h2⟩
      set g₂ := Function.update (Function.update (Function.update
        (Function.update g (varZ idx) m) (varB idx) (g varS + 1)) (varU (idx + 1)) au₂) (varV (idx + 1)) av₂
      have h2 : 2 ^ j ≤ g (varV idx) - m := by
        have hih := (ih (idx + 1) g₂ av₂
          (by dsimp [g₂]; simp [hV'_O.symm, hU'_O.symm, hB_O.symm, hZ_O.symm, hV'_R.symm, hU'_R.symm, hB_R.symm, hZ_R.symm, hoR])
          (by dsimp [g₂]; simp [hV'_S.symm, hU'_S.symm, hB_S.symm, hZ_S.symm, hV'_R.symm, hU'_R.symm, hB_R.symm, hZ_R.symm, hSR])
          (by dsimp [g₂]; simp [hV'_S.symm, hU'_S.symm, hB_S.symm, hZ_S.symm, hV'_U'.symm, ← hau₂]; omega)
          (by dsimp [g₂]; simp [hV'_U'.symm, ← hau₂, ← hav₂, hmv'])).mp hpsi₂
        dsimp [g₂] at hih
        simp only [Function.update_self, Function.update_of_ne hV'_U'.symm] at hih
        omega
      have hpow : 2 ^ (j + 1) = 2 ^ j + 2 ^ j := by rw [pow_succ]; ring
      omega
    · -- `(←)`: Choose midpoint `m := g (varU idx) + 2 ^ j`!
      intro hgap
      have hpow_pos : 1 ≤ 2 ^ j := Nat.one_le_two_pow
      have hpow : 2 ^ (j + 1) = 2 ^ j + 2 ^ j := by rw [pow_succ]; ring
      let m := g (varU idx) + 2 ^ j
      refine ⟨m, by omega, ⟨g (varV idx), by omega, rfl⟩, ?_⟩
      intro b hrb
      by_cases hbs : b = g varS
      · -- `b = g varS`: choose `a_u := g (varU idx)`, `a_v := m`, use branch 1.
        refine ⟨g (varU idx), by omega, m, by omega, Or.inl ⟨hbs.symm, rfl, rfl⟩, ?_⟩
        set g₁ := Function.update (Function.update (Function.update
          (Function.update g (varZ idx) m) (varB idx) b) (varU (idx + 1)) (g (varU idx))) (varV (idx + 1)) m
        apply (ih (idx + 1) g₁ m
          (by dsimp [g₁]; simp [hV'_O.symm, hU'_O.symm, hB_O.symm, hZ_O.symm, hV'_R.symm, hU'_R.symm, hB_R.symm, hZ_R.symm, hoR])
          (by dsimp [g₁]; simp [hV'_S.symm, hU'_S.symm, hB_S.symm, hZ_S.symm, hV'_R.symm, hU'_R.symm, hB_R.symm, hZ_R.symm, hSR])
          (by dsimp [g₁]; simp [hV'_S.symm, hU'_S.symm, hB_S.symm, hZ_S.symm, hV'_U'.symm, hSU])
          (by dsimp [g₁]; simp [hV'_U'.symm]; omega)).mpr
        dsimp [g₁]
        simp only [Function.update_self, Function.update_of_ne hV'_U'.symm]
        omega
      · -- `g varS < b`: choose `a_u := m`, `a_v := g (varV idx)`, use branch 2.
        refine ⟨m, by omega, g (varV idx), by omega, Or.inr ⟨⟨b, by omega, rfl⟩, rfl, rfl⟩, ?_⟩
        set g₂ := Function.update (Function.update (Function.update
          (Function.update g (varZ idx) m) (varB idx) b) (varU (idx + 1)) m) (varV (idx + 1)) (g (varV idx))
        apply (ih (idx + 1) g₂ (g (varV idx))
          (by dsimp [g₂]; simp [hV'_O.symm, hU'_O.symm, hB_O.symm, hZ_O.symm, hV'_R.symm, hU'_R.symm, hB_R.symm, hZ_R.symm, hoR])
          (by dsimp [g₂]; simp [hV'_S.symm, hU'_S.symm, hB_S.symm, hZ_S.symm, hV'_R.symm, hU'_R.symm, hB_R.symm, hZ_R.symm, hSR])
          (by dsimp [g₂]; simp [hV'_S.symm, hU'_S.symm, hB_S.symm, hZ_S.symm, hV'_U'.symm]; omega)
          (by dsimp [g₂]; simp [hV'_U'.symm]; omega)).mpr
        dsimp [g₂]
        simp only [Function.update_self, Function.update_of_ne hV'_U'.symm]
        omega

/-- **Exact Characterization of `Phi k` over `(ℕ, <)`:**
`(ℕ, <), g, w₀ ⊨ Phi k  ↔  w₀ + 3 ≤ g (varU 0) ∧ 2 ^ k ≤ g (varV 0) - g (varU 0)`. -/
theorem eval_Phi_iff (k : ℕ) (g : ℕ → ℕ) (w₀ : ℕ) :
    eval g w₀ (Phi k) ↔ w₀ + 3 ≤ g (varU 0) ∧ 2 ^ k ≤ g (varV 0) - g (varU 0) := by
  have hO_R : varO ≠ varR := by unfold varO varR; omega
  have hO_S : varO ≠ varS := by unfold varO varS; omega
  have hO_U0 : varO ≠ varU 0 := by unfold varO varU; omega
  have hO_V0 : varO ≠ varV 0 := by unfold varO varV; omega
  have hR_S : varR ≠ varS := by unfold varR varS; omega
  have hR_U0 : varR ≠ varU 0 := by unfold varR varU; omega
  have hR_V0 : varR ≠ varV 0 := by unfold varR varV; omega
  have hS_U0 : varS ≠ varU 0 := by unfold varS varU; omega
  have hS_V0 : varS ≠ varV 0 := by unfold varS varV; omega
  unfold Phi
  simp only [eval]
  constructor
  · rintro ⟨r, hor, s, hrs, hsuc, ⟨u', hsu', hu'⟩, ⟨v', huv', hv'⟩, hpsi⟩
    set g' := Function.update (Function.update (Function.update g varO w₀) varR r) varS s
    have hgO : g' varO = w₀ := by dsimp [g']; simp [hO_S, hO_R]
    have hgR : g' varR = r := by dsimp [g']; simp [hR_S]
    have hgS : g' varS = s := by dsimp [g']; simp
    have hgU0 : g' (varU 0) = g (varU 0) := by
      dsimp [g']; simp [hS_U0.symm, hR_U0.symm, hO_U0.symm]
    have hgV0 : g' (varV 0) = g (varV 0) := by
      dsimp [g']; simp [hS_V0.symm, hR_V0.symm, hO_V0.symm]
    have hSR : s = r + 1 := by
      have := (eval_dirSuc_iff g' s (by rw [hgR, hgS]; exact hrs)).mp hsuc
      rw [hgR, hgS] at this; exact this
    rw [hgS] at hsu'
    rw [hgU0] at hu' huv'
    rw [hgV0] at hv'
    have hsu0 : s < g (varU 0) := hu' ▸ hsu'
    have hu0v0 : g (varU 0) < g (varV 0) := hv' ▸ huv'
    have hgap := (eval_buildPsi_iff k 0 g' s
      (by rw [hgO, hgR]; exact hor)
      (by rw [hgR, hgS]; exact hSR)
      (by rw [hgS, hgU0]; omega)
      (by rw [hgU0, hgV0]; exact hu0v0)).mp hpsi
    rw [hgU0, hgV0] at hgap
    exact ⟨by omega, hgap⟩
  · rintro ⟨hu0, hgap⟩
    have hpow_pos : 1 ≤ 2 ^ k := Nat.one_le_two_pow
    refine ⟨w₀ + 1, by omega, w₀ + 2, by omega, ?_, ?_, ?_, ?_⟩
    · set g' := Function.update (Function.update (Function.update g varO w₀) varR (w₀ + 1)) varS (w₀ + 2)
      apply (eval_dirSuc_iff g' (w₀ + 2) (by dsimp [g']; simp [hR_S])).mpr
      dsimp [g']; simp [hR_S]
    · refine ⟨g (varU 0), by simp; omega,
              by simp [hS_U0.symm, hR_U0.symm, hO_U0.symm]⟩
    · refine ⟨g (varV 0),
              by simp [hS_U0.symm, hR_U0.symm, hO_U0.symm]; omega,
              by simp [hS_V0.symm, hR_V0.symm, hO_V0.symm]⟩
    · set g' := Function.update (Function.update (Function.update g varO w₀) varR (w₀ + 1)) varS (w₀ + 2)
      have hgO : g' varO = w₀ := by dsimp [g']; simp [hO_S, hO_R]
      have hgR : g' varR = w₀ + 1 := by dsimp [g']; simp [hR_S]
      have hgS : g' varS = w₀ + 2 := by dsimp [g']; simp
      have hgU0 : g' (varU 0) = g (varU 0) := by
        dsimp [g']; simp [hS_U0.symm, hR_U0.symm, hO_U0.symm]
      have hgV0 : g' (varV 0) = g (varV 0) := by
        dsimp [g']; simp [hS_V0.symm, hR_V0.symm, hO_V0.symm]
      apply (eval_buildPsi_iff k 0 g' (w₀ + 2)
        (by rw [hgO, hgR]; omega)
        (by rw [hgR, hgS])
        (by rw [hgS, hgU0]; omega)
        (by rw [hgU0, hgV0]; omega)).mpr
      rw [hgU0, hgV0]
      exact hgap

/-- **Satisfiability of `Phi k` over `(ℕ, <)`** at `w₀ = 0, g(u_0) = 3, g(v_0) = 3 + 2^k`. -/
theorem Phi_satisfiable (k : ℕ) :
    let g := Function.update (Function.update (fun _ : ℕ => 0) (varU 0) 3) (varV 0) (3 + 2 ^ k)
    eval g 0 (Phi k) := by
  intro g
  rw [eval_Phi_iff]
  have hUV : varU 0 ≠ varV 0 := by unfold varU varV; omega
  have hgU : g (varU 0) = 3 := by dsimp [g]; simp [hUV]
  have hgV : g (varV 0) = 3 + 2 ^ k := by dsimp [g]; simp
  rw [hgU, hgV]
  omega

/-- **Universal Exponential Gap Lower Bound (`COUNTEREXAMPLE.md` Theorem 1 item 2):**
In EVERY `(ℕ, <)`-model `(g, w₀)` satisfying `Phi k`, `g (varU 0) < g (varV 0)` and
`2 ^ k ≤ g (varV 0) - g (varU 0)`. -/
theorem Phi_universal_exponential_gap (k : ℕ) (g : ℕ → ℕ) (w₀ : ℕ)
    (h : eval g w₀ (Phi k)) :
    g (varU 0) < g (varV 0) ∧ 2 ^ k ≤ g (varV 0) - g (varU 0) := by
  have ⟨_, hgap⟩ := (eval_Phi_iff k g w₀).mp h
  have hpow : 1 ≤ 2 ^ k := Nat.one_le_two_pow
  exact ⟨by omega, hgap⟩

/-- **Satisfiability of `Phi_closed k` over `(ℕ, <)`** at every `w₀` and `g`. -/
theorem Phi_closed_satisfiable (k : ℕ) (g : ℕ → ℕ) (w₀ : ℕ) :
    eval g w₀ (Phi_closed k) := by
  have hO_R : varO ≠ varR := by unfold varO varR; omega
  have hO_S : varO ≠ varS := by unfold varO varS; omega
  have hO_U0 : varO ≠ varU 0 := by unfold varO varU; omega
  have hO_V0 : varO ≠ varV 0 := by unfold varO varV; omega
  have hR_S : varR ≠ varS := by unfold varR varS; omega
  have hR_U0 : varR ≠ varU 0 := by unfold varR varU; omega
  have hR_V0 : varR ≠ varV 0 := by unfold varR varV; omega
  have hS_U0 : varS ≠ varU 0 := by unfold varS varU; omega
  have hS_V0 : varS ≠ varV 0 := by unfold varS varV; omega
  have hU0_V0 : varU 0 ≠ varV 0 := by unfold varU varV; omega
  have hpow_pos : 1 ≤ 2 ^ k := Nat.one_le_two_pow
  unfold Phi_closed
  simp only [eval]
  refine ⟨w₀ + 1, by omega, w₀ + 2, by omega, ?_, ?_⟩
  · set g' := Function.update (Function.update (Function.update g varO w₀) varR (w₀ + 1)) varS (w₀ + 2)
    apply (eval_dirSuc_iff g' (w₀ + 2) (by dsimp [g']; simp [hR_S])).mpr
    dsimp [g']; simp [hR_S]
  · refine ⟨w₀ + 3, by simp, w₀ + 3 + 2 ^ k, by simp, ?_⟩
    set g'' := Function.update (Function.update (Function.update (Function.update
      (Function.update g varO w₀) varR (w₀ + 1)) varS (w₀ + 2)) (varU 0) (w₀ + 3)) (varV 0) (w₀ + 3 + 2 ^ k)
    have hgO : g'' varO = w₀ := by dsimp [g'']; simp [hO_V0, hO_U0, hO_S, hO_R]
    have hgR : g'' varR = w₀ + 1 := by dsimp [g'']; simp [hR_V0, hR_U0, hR_S]
    have hgS : g'' varS = w₀ + 2 := by dsimp [g'']; simp [hS_V0, hS_U0]
    have hgU0 : g'' (varU 0) = w₀ + 3 := by dsimp [g'']; simp [hU0_V0]
    have hgV0 : g'' (varV 0) = w₀ + 3 + 2 ^ k := by dsimp [g'']; simp
    apply (eval_buildPsi_iff k 0 g'' (w₀ + 3 + 2 ^ k)
      (by rw [hgO, hgR]; omega)
      (by rw [hgR, hgS])
      (by rw [hgS, hgU0]; omega)
      (by rw [hgU0, hgV0]; omega)).mpr
    rw [hgU0, hgV0]; omega

/-! ### Exact Finite Discrete Linear Order `(Fin N, <)` Threshold for `Phi_closed k` -/

lemma eval_dirSuc_fin_iff {N : ℕ} (g : ℕ → Fin N) (w₀ : Fin N) (hrs : g varR < g varS) :
    eval g w₀ dirSuc ↔ (g varS).1 = (g varR).1 + 1 := by
  unfold dirSuc
  simp only [eval, Function.update_self,
    Function.update_of_ne (show varS ≠ varW by unfold varS varW; omega)]
  constructor
  · intro h
    have hltN : (g varR).1 + 1 < N := by have := (g varS).2; have : (g varR).1 < (g varS).1 := hrs; omega
    let nxt : Fin N := ⟨(g varR).1 + 1, hltN⟩
    have hgt : g varR < nxt := by show (g varR).1 < (g varR).1 + 1; omega
    rcases h nxt hgt with heq | ⟨w', hlt, hw'⟩
    · have := congrArg Fin.val heq; dsimp [nxt] at this; omega
    · have h1 : (g varS).1 < w'.1 := hlt
      have h2 := congrArg Fin.val hw'
      dsimp [nxt] at h2
      have h3 : (g varR).1 < (g varS).1 := hrs
      omega
  · intro heq w' hw'
    have h1 : (g varR).1 < w'.1 := hw'
    by_cases hws : w' = g varS
    · exact Or.inl hws
    · have hne : w'.1 ≠ (g varS).1 := fun h => hws (Fin.ext h)
      exact Or.inr ⟨w', by show (g varS).1 < w'.1; omega, rfl⟩

lemma eval_buildPsi_fin_iff {N : ℕ} (j : ℕ) :
    ∀ (idx : ℕ) (g : ℕ → Fin N) (w₀ : Fin N),
      (g varO).1 < (g varR).1 → (g varS).1 = (g varR).1 + 1 →
      (g varS).1 ≤ (g (varU idx)).1 → (g (varU idx)).1 < (g (varV idx)).1 →
      (eval g w₀ (buildPsi j idx) ↔ 2 ^ j ≤ (g (varV idx)).1 - (g (varU idx)).1) := by
  induction j with
  | zero =>
    intro idx g w₀ _ _ _ huv
    simp only [buildPsi, eval, pow_zero]
    constructor
    · rintro ⟨w', hlt, rfl⟩; have : (g (varU idx)).1 < (g (varV idx)).1 := hlt; omega
    · intro _; exact ⟨g (varV idx), huv, rfl⟩
  | succ j ih =>
    intro idx g w₀ hoR hSR hSU huv
    have hZ_O : varZ idx ≠ varO := by unfold varZ varO; omega
    have hZ_R : varZ idx ≠ varR := by unfold varZ varR; omega
    have hZ_S : varZ idx ≠ varS := by unfold varZ varS; omega
    have hZ_U : varZ idx ≠ varU idx := by unfold varZ varU; omega
    have hZ_V : varZ idx ≠ varV idx := by unfold varZ varV; omega
    have hB_O : varB idx ≠ varO := by unfold varB varO; omega
    have hB_R : varB idx ≠ varR := by unfold varB varR; omega
    have hB_S : varB idx ≠ varS := by unfold varB varS; omega
    have hB_U : varB idx ≠ varU idx := by unfold varB varU; omega
    have hB_V : varB idx ≠ varV idx := by unfold varB varV; omega
    have hB_Z : varB idx ≠ varZ idx := by unfold varB varZ; omega
    have hU'_O : varU (idx + 1) ≠ varO := by unfold varU varO; omega
    have hU'_R : varU (idx + 1) ≠ varR := by unfold varU varR; omega
    have hU'_S : varU (idx + 1) ≠ varS := by unfold varU varS; omega
    have hU'_U : varU (idx + 1) ≠ varU idx := by unfold varU; omega
    have hU'_V : varU (idx + 1) ≠ varV idx := by unfold varU varV; omega
    have hU'_Z : varU (idx + 1) ≠ varZ idx := by unfold varU varZ; omega
    have hU'_B : varU (idx + 1) ≠ varB idx := by unfold varU varB; omega
    have hV'_O : varV (idx + 1) ≠ varO := by unfold varV varO; omega
    have hV'_R : varV (idx + 1) ≠ varR := by unfold varV varR; omega
    have hV'_S : varV (idx + 1) ≠ varS := by unfold varV varS; omega
    have hV'_U : varV (idx + 1) ≠ varU idx := by unfold varV varU; omega
    have hV'_V : varV (idx + 1) ≠ varV idx := by unfold varV; omega
    have hV'_Z : varV (idx + 1) ≠ varZ idx := by unfold varV varZ; omega
    have hV'_B : varV (idx + 1) ≠ varB idx := by unfold varV varB; omega
    have hV'_U' : varV (idx + 1) ≠ varU (idx + 1) := by unfold varV varU; omega
    unfold buildPsi
    simp only [eval, Function.update_self,
      Function.update_of_ne hZ_O.symm, Function.update_of_ne hZ_R.symm,
      Function.update_of_ne hZ_S.symm, Function.update_of_ne hZ_U.symm,
      Function.update_of_ne hZ_V.symm,
      Function.update_of_ne hB_O.symm,
      Function.update_of_ne hB_S.symm, Function.update_of_ne hB_U.symm,
      Function.update_of_ne hB_V.symm, Function.update_of_ne hB_Z.symm,
      Function.update_of_ne hU'_O.symm,
      Function.update_of_ne hU'_S.symm, Function.update_of_ne hU'_U.symm,
      Function.update_of_ne hU'_V.symm, Function.update_of_ne hU'_Z.symm,
      Function.update_of_ne hU'_B.symm,
      Function.update_of_ne hV'_S.symm, Function.update_of_ne hV'_U.symm,
      Function.update_of_ne hV'_V.symm, Function.update_of_ne hV'_Z.symm,
      Function.update_of_ne hV'_B.symm, Function.update_of_ne hV'_U'.symm]
    constructor
    · rintro ⟨m, hum, ⟨v', hmv', rfl⟩, hall⟩
      have hum' : (g (varU idx)).1 < m.1 := hum
      have hmv'' : m.1 < (g (varV idx)).1 := hmv'
      -- Instantiate `b = g varS`:
      obtain ⟨au₁, _, av₁, _, hdisj₁, hpsi₁⟩ := hall (g varS) (show (g varR).1 < (g varS).1 by omega)
      have ⟨hau₁, hav₁⟩ : g (varU idx) = au₁ ∧ m = av₁ := by
        rcases hdisj₁ with ⟨_, h1, h2⟩ | ⟨⟨w', hlt, hw'⟩, _, _⟩
        · exact ⟨h1, h2⟩
        · have h1 : (g varS).1 < w'.1 := hlt
          have h2 := congrArg Fin.val hw'
          omega
      set g₁ := Function.update (Function.update (Function.update
        (Function.update g (varZ idx) m) (varB idx) (g varS)) (varU (idx + 1)) au₁) (varV (idx + 1)) av₁
      have h1 : 2 ^ j ≤ m.1 - (g (varU idx)).1 := by
        have hih := (ih (idx + 1) g₁ av₁
          (by dsimp [g₁]; simp [hV'_O.symm, hU'_O.symm, hB_O.symm, hZ_O.symm, hV'_R.symm, hU'_R.symm, hB_R.symm, hZ_R.symm, hoR])
          (by dsimp [g₁]; simp [hV'_S.symm, hU'_S.symm, hB_S.symm, hZ_S.symm, hV'_R.symm, hU'_R.symm, hB_R.symm, hZ_R.symm, hSR])
          (by dsimp [g₁]; simp [hV'_S.symm, hU'_S.symm, hB_S.symm, hZ_S.symm, hV'_U'.symm, ← hau₁, hSU])
          (by dsimp [g₁]; simp [hV'_U'.symm, ← hau₁, ← hav₁, hum'])).mp hpsi₁
        dsimp [g₁] at hih
        simp only [Function.update_self, Function.update_of_ne hV'_U'.symm] at hih
        rw [← hau₁, ← hav₁] at hih; exact hih
      -- Instantiate `b = ⟨(g varS).1 + 1, _⟩` (valid in `Fin N` since `(g varS).1 + 1 ≤ (g (varV idx)).1 < N`!):
      let b2 : Fin N := ⟨(g varS).1 + 1, by have := (g (varV idx)).2; omega⟩
      obtain ⟨au₂, _, av₂, _, hdisj₂, hpsi₂⟩ := hall b2 (show (g varR).1 < b2.1 by dsimp [b2]; omega)
      have ⟨hau₂, hav₂⟩ : m = au₂ ∧ g (varV idx) = av₂ := by
        rcases hdisj₂ with ⟨heq, _, _⟩ | ⟨_, h1, h2⟩
        · have := congrArg Fin.val heq; dsimp [b2] at this; omega
        · exact ⟨h1, h2⟩
      set g₂ := Function.update (Function.update (Function.update
        (Function.update g (varZ idx) m) (varB idx) b2) (varU (idx + 1)) au₂) (varV (idx + 1)) av₂
      have h2 : 2 ^ j ≤ (g (varV idx)).1 - m.1 := by
        have hih := (ih (idx + 1) g₂ av₂
          (by dsimp [g₂]; simp [hV'_O.symm, hU'_O.symm, hB_O.symm, hZ_O.symm, hV'_R.symm, hU'_R.symm, hB_R.symm, hZ_R.symm, hoR])
          (by dsimp [g₂]; simp [hV'_S.symm, hU'_S.symm, hB_S.symm, hZ_S.symm, hV'_R.symm, hU'_R.symm, hB_R.symm, hZ_R.symm, hSR])
          (by dsimp [g₂]; simp [hV'_S.symm, hU'_S.symm, hB_S.symm, hZ_S.symm, hV'_U'.symm, ← hau₂]; omega)
          (by dsimp [g₂]; simp [hV'_U'.symm, ← hau₂, ← hav₂, hmv''])).mp hpsi₂
        dsimp [g₂] at hih
        simp only [Function.update_self, Function.update_of_ne hV'_U'.symm] at hih
        rw [← hau₂, ← hav₂] at hih; exact hih
      have hpow : 2 ^ (j + 1) = 2 ^ j + 2 ^ j := by rw [pow_succ]; ring
      omega
    · intro hgap
      have hpow_pos : 1 ≤ 2 ^ j := Nat.one_le_two_pow
      have hpow : 2 ^ (j + 1) = 2 ^ j + 2 ^ j := by rw [pow_succ]; ring
      let m : Fin N := ⟨(g (varU idx)).1 + 2 ^ j, by have := (g (varV idx)).2; omega⟩
      refine ⟨m, show (g (varU idx)).1 < m.1 by dsimp [m]; omega,
        ⟨g (varV idx), show m.1 < (g (varV idx)).1 by dsimp [m]; omega, rfl⟩, ?_⟩
      intro b hrb
      have hrb' : (g varR).1 < b.1 := hrb
      by_cases hbs : b = g varS
      · refine ⟨g (varU idx), show (g varO).1 < (g (varU idx)).1 by omega,
          m, show (g varO).1 < m.1 by dsimp [m]; omega, Or.inl ⟨hbs.symm, rfl, rfl⟩, ?_⟩
        set g₁ := Function.update (Function.update (Function.update
          (Function.update g (varZ idx) m) (varB idx) b) (varU (idx + 1)) (g (varU idx))) (varV (idx + 1)) m
        apply (ih (idx + 1) g₁ m
          (by dsimp [g₁]; simp [hV'_O.symm, hU'_O.symm, hB_O.symm, hZ_O.symm, hV'_R.symm, hU'_R.symm, hB_R.symm, hZ_R.symm, hoR])
          (by dsimp [g₁]; simp [hV'_S.symm, hU'_S.symm, hB_S.symm, hZ_S.symm, hV'_R.symm, hU'_R.symm, hB_R.symm, hZ_R.symm, hSR])
          (by dsimp [g₁]; simp [hV'_S.symm, hU'_S.symm, hB_S.symm, hZ_S.symm, hV'_U'.symm, hSU])
          (by dsimp [g₁]; simp [hV'_U'.symm]; dsimp [m]; omega)).mpr
        dsimp [g₁]
        simp only [Function.update_self, Function.update_of_ne hV'_U'.symm]
        dsimp [m]; omega
      · have hbs_ne : b.1 ≠ (g varS).1 := fun h => hbs (Fin.ext h)
        refine ⟨m, show (g varO).1 < m.1 by dsimp [m]; omega,
          g (varV idx), show (g varO).1 < (g (varV idx)).1 by omega,
          Or.inr ⟨⟨b, show (g varS).1 < b.1 by omega, rfl⟩, rfl, rfl⟩, ?_⟩
        set g₂ := Function.update (Function.update (Function.update
          (Function.update g (varZ idx) m) (varB idx) b) (varU (idx + 1)) m) (varV (idx + 1)) (g (varV idx))
        apply (ih (idx + 1) g₂ (g (varV idx))
          (by dsimp [g₂]; simp [hV'_O.symm, hU'_O.symm, hB_O.symm, hZ_O.symm, hV'_R.symm, hU'_R.symm, hB_R.symm, hZ_R.symm, hoR])
          (by dsimp [g₂]; simp [hV'_S.symm, hU'_S.symm, hB_S.symm, hZ_S.symm, hV'_R.symm, hU'_R.symm, hB_R.symm, hZ_R.symm, hSR])
          (by dsimp [g₂]; simp [hV'_S.symm, hU'_S.symm, hB_S.symm, hZ_S.symm, hV'_U'.symm]; dsimp [m]; omega)
          (by dsimp [g₂]; simp [hV'_U'.symm]; dsimp [m]; omega)).mpr
        dsimp [g₂]
        simp only [Function.update_self, Function.update_of_ne hV'_U'.symm]
        dsimp [m]; omega

/-- **Exact Minimal Finite Discrete Linear Order Size for `Phi_closed k` (`COUNTEREXAMPLE.md` L7, L63):**
`Phi_closed k` is satisfiable on `(Fin N, <)` if and only if `N ≥ 2 ^ k + 4`. -/
theorem Phi_closed_fin_iff (k N : ℕ) :
    (∃ (g : ℕ → Fin N) (w₀ : Fin N), eval g w₀ (Phi_closed k)) ↔ 2 ^ k + 4 ≤ N := by
  have hO_R : varO ≠ varR := by unfold varO varR; omega
  have hO_S : varO ≠ varS := by unfold varO varS; omega
  have hO_U0 : varO ≠ varU 0 := by unfold varO varU; omega
  have hO_V0 : varO ≠ varV 0 := by unfold varO varV; omega
  have hR_S : varR ≠ varS := by unfold varR varS; omega
  have hR_U0 : varR ≠ varU 0 := by unfold varR varU; omega
  have hR_V0 : varR ≠ varV 0 := by unfold varR varV; omega
  have hS_U0 : varS ≠ varU 0 := by unfold varS varU; omega
  have hS_V0 : varS ≠ varV 0 := by unfold varS varV; omega
  have hU0_V0 : varU 0 ≠ varV 0 := by unfold varU varV; omega
  constructor
  · rintro ⟨g, w₀, h⟩
    unfold Phi_closed at h
    simp only [eval] at h
    rcases h with ⟨r, hor, s, hrs, hsuc, u0, hsu0, v0, huv0, hpsi⟩
    set g₁ := Function.update (Function.update (Function.update g varO w₀) varR r) varS s
    have hSR : s.1 = r.1 + 1 := by
      have h1 := (eval_dirSuc_fin_iff g₁ s (by dsimp [g₁]; simp [hR_S]; exact hrs)).mp hsuc
      dsimp [g₁] at h1; simp [hR_S] at h1; exact h1
    set g₂ := Function.update (Function.update g₁ (varU 0) u0) (varV 0) v0
    have hsu0' : s.1 < u0.1 := by dsimp [g₁] at hsu0; simp at hsu0; exact hsu0
    have huv0' : u0.1 < v0.1 := by simp at huv0; exact huv0
    have hgap := (eval_buildPsi_fin_iff k 0 g₂ v0
      (by dsimp [g₂, g₁]; simp [hO_V0, hO_U0, hO_S, hO_R, hR_V0, hR_U0, hR_S]; exact hor)
      (by dsimp [g₂, g₁]; simp [hS_V0, hS_U0, hR_V0, hR_U0, hR_S]; exact hSR)
      (by dsimp [g₂, g₁]; simp [hS_V0, hS_U0, hU0_V0]; omega)
      (by dsimp [g₂, g₁]; simp [hU0_V0]; exact huv0')).mp hpsi
    dsimp [g₂, g₁] at hgap
    simp only [Function.update_self, Function.update_of_ne hU0_V0] at hgap
    have hv0_lt : v0.1 < N := v0.2
    have hor' : w₀.1 < r.1 := hor
    omega
  · intro hN
    have hpow_pos : 1 ≤ 2 ^ k := Nat.one_le_two_pow
    let w0 : Fin N := ⟨0, by omega⟩
    let r : Fin N := ⟨1, by omega⟩
    let s : Fin N := ⟨2, by omega⟩
    let u0 : Fin N := ⟨3, by omega⟩
    let v0 : Fin N := ⟨3 + 2 ^ k, by omega⟩
    refine ⟨fun _ => w0, w0, ?_⟩
    unfold Phi_closed
    simp only [eval]
    refine ⟨r, show w0.1 < r.1 by dsimp [w0, r]; omega,
            s, show r.1 < s.1 by dsimp [r, s]; omega, ?_, ?_⟩
    · set g₁ := Function.update (Function.update (Function.update (fun _ : ℕ => w0) varO w0) varR r) varS s
      apply (eval_dirSuc_fin_iff g₁ s (by dsimp [g₁]; simp [hR_S]; show r.1 < s.1; dsimp [r, s]; omega)).mpr
      dsimp [g₁]; simp [hR_S]; dsimp [r, s]
    · refine ⟨u0, by simp; show s.1 < u0.1; dsimp [s, u0]; omega,
              v0, by simp; show u0.1 < v0.1; dsimp [u0, v0]; omega, ?_⟩
      set g₂ := Function.update (Function.update (Function.update (Function.update
        (Function.update (fun _ : ℕ => w0) varO w0) varR r) varS s) (varU 0) u0) (varV 0) v0
      apply (eval_buildPsi_fin_iff k 0 g₂ v0
        (by dsimp [g₂]; simp [hO_V0, hO_U0, hO_S, hO_R, hR_V0, hR_U0, hR_S]; dsimp [w0, r]; omega)
        (by dsimp [g₂]; simp [hS_V0, hS_U0, hR_V0, hR_U0, hR_S]; dsimp [r, s])
        (by dsimp [g₂]; simp [hS_V0, hS_U0, hU0_V0]; dsimp [s, u0]; omega)
        (by dsimp [g₂]; simp [hU0_V0]; dsimp [u0, v0]; omega)).mpr
      dsimp [g₂]
      simp only [Function.update_self, Function.update_of_ne hU0_V0]
      dsimp [u0, v0]; omega

end SoundnessAndTightness

/-! ## Section 4: Asymptotic Dominance & Refutation of Every Quasi-Polynomial Size Model Property -/

section RefutationOfQPMP

private lemma nat_lt_two_pow (n : ℕ) : n < 2 ^ n := by
  induction n with
  | zero => decide
  | succ k ih =>
    have hpow : 2 ^ (k + 1) = 2 ^ k + 2 ^ k := by rw [pow_succ]; ring
    have h1 : 1 ≤ 2 ^ k := Nat.one_le_two_pow
    omega

private lemma sq_lt_two_pow_add_four (n : ℕ) : n * n < 2 ^ (n + 4) := by
  induction n with
  | zero => decide
  | succ k ih =>
    have hlin : 2 * k + 1 < 2 ^ (k + 4) := by
      have hk := nat_lt_two_pow k
      have hpow : 2 ^ (k + 4) = 16 * 2 ^ k := by
        rw [pow_add]; ring
      omega
    have hpow : 2 ^ (k + 1 + 4) = 2 ^ (k + 4) + 2 ^ (k + 4) := by
      rw [show k + 1 + 4 = (k + 4) + 1 by omega, pow_succ]; ring
    have hsq : (k + 1) * (k + 1) = k * k + (2 * k + 1) := by ring
    omega

private lemma linear_lt_two_pow (A B : ℕ) : ∃ s : ℕ, A * s + B < 2 ^ s := by
  let n := A + B + 10
  refine ⟨n + 4, ?_⟩
  have hsq : n * n < 2 ^ (n + 4) := sq_lt_two_pow_add_four n
  have hle : A * (n + 4) + B ≤ n * n := by
    dsimp [n]
    nlinarith
  omega

/-- Elementary polynomial-vs-exponential domination: for every `C c : ℕ`, there exists `m : ℕ`
with `C * (m + 6) ^ c < 2 ^ m`. -/
private lemma poly_shift_lt_two_pow (C c : ℕ) : ∃ m : ℕ, C * (m + 6) ^ c < 2 ^ m := by
  by_cases hc : c = 0
  · subst hc
    refine ⟨C + 1, ?_⟩
    have h1 := nat_lt_two_pow (C + 1)
    simp only [pow_zero, mul_one]
    omega
  · obtain ⟨s, hs⟩ := linear_lt_two_pow ((C + 1) * c) ((C + 1) * 6)
    refine ⟨c * s, ?_⟩
    have hbase : (C + 1) * (c * s + 6) < 2 ^ s := by
      have heq : (C + 1) * (c * s + 6) = (C + 1) * c * s + (C + 1) * 6 := by ring
      omega
    have hpow_lt : ((C + 1) * (c * s + 6)) ^ c < (2 ^ s) ^ c :=
      Nat.pow_lt_pow_left hbase hc
    have hC_le : C ≤ (C + 1) ^ c :=
      le_trans (Nat.le_succ C) (Nat.le_self_pow hc (C + 1))
    calc C * (c * s + 6) ^ c
        ≤ (C + 1) ^ c * (c * s + 6) ^ c := Nat.mul_le_mul_right _ hC_le
      _ = ((C + 1) * (c * s + 6)) ^ c := (mul_pow (C + 1) (c * s + 6) c).symm
      _ < (2 ^ s) ^ c := hpow_lt
      _ = 2 ^ (s * c) := (pow_mul 2 s c).symm
      _ = 2 ^ (c * s) := by rw [mul_comm]

/-- For every `C c : ℕ`, there exists `k : ℕ` such that the exponential gap `2 ^ k` strictly
exceeds the quasi-polynomial bound `2 ^ (C * (Nat.log2 (35 * k + 25) + 1) ^ c)`. -/
theorem quasipoly_lt_two_pow (C c : ℕ) :
    ∃ k : ℕ, 2 ^ (C * (Nat.log2 (35 * k + 25) + 1) ^ c) < 2 ^ k := by
  obtain ⟨m, hm⟩ := poly_shift_lt_two_pow C c
  refine ⟨2 ^ m, ?_⟩
  apply Nat.pow_lt_pow_right (by decide : 1 < 2)
  have hlt_pow : 35 * 2 ^ m + 25 < 2 ^ (m + 6) := by
    have h1 : 1 ≤ 2 ^ m := Nat.one_le_two_pow
    have hpow : 2 ^ (m + 6) = 64 * 2 ^ m := by rw [pow_add]; ring
    omega
  have hlog : Nat.log2 (35 * 2 ^ m + 25) < m + 6 :=
    (Nat.log2_lt (by omega)).mpr hlt_pow
  have hle : C * (Nat.log2 (35 * 2 ^ m + 25) + 1) ^ c ≤ C * (m + 6) ^ c :=
    Nat.mul_le_mul_left C (Nat.pow_le_pow_left (by omega) c)
  omega

/-- **Main Theorem 1 (Refutation of Quasi-Polynomial Size Model Property over `(ℕ, <)`):**
For EVERY quasi-polynomial bound `n ↦ 2 ^ (C * (Nat.log2 n + 1) ^ c)`, there exists a
satisfiable, hygienic, `⊤/⊥`-free `MHL(◇, □, ↓, @)` formula `φ = Phi k` with two free state
variables (`u_0, v_0`) such that EVERY satisfying `(ℕ, <)`-model `(g, w₀)` has nominal gap
`g (varV 0) - g (varU 0) > 2 ^ (C * (Nat.log2 (astSize φ) + 1) ^ c)`. -/
theorem refute_quasipolynomial_gap_model_property (C c : ℕ) :
    ∃ φ : MHLFormula,
      Hygienic φ ∧ NoTopBot φ ∧ freeVars φ = {varU 0, varV 0} ∧
      (∃ (g : ℕ → ℕ) (w₀ : ℕ), eval g w₀ φ) ∧
      ∀ (g : ℕ → ℕ) (w₀ : ℕ), eval g w₀ φ →
        2 ^ (C * (Nat.log2 (astSize φ) + 1) ^ c) < g (varV 0) - g (varU 0) := by
  obtain ⟨k, hk⟩ := quasipoly_lt_two_pow C c
  refine ⟨Phi k, hygienic_Phi k, noTopBot_Phi k, freeVars_Phi k,
    ⟨_, 0, Phi_satisfiable k⟩, ?_⟩
  intro g w₀ hsat
  have hgap := (Phi_universal_exponential_gap k g w₀ hsat).2
  rw [astSize_Phi k]
  omega

/-- **Main Theorem 2 (Refutation of Quasi-Polynomial Discrete Frame Size for Closed Sentences):**
For EVERY quasi-polynomial bound `n ↦ 2 ^ (C * (Nat.log2 n + 1) ^ c)`, there exists a
satisfiable, hygienic, `⊤/⊥`-free CLOSED `MHL(◇, □, ↓, @)` sentence `φ = Phi_closed k`
that has NO satisfying model on any finite discrete linear order `(Fin N, <)` with
`N ≤ 2 ^ (C * (Nat.log2 (astSize φ) + 1) ^ c)`. -/
theorem refute_quasipolynomial_finite_frame_property (C c : ℕ) :
    ∃ φ : MHLFormula,
      Hygienic φ ∧ NoTopBot φ ∧ freeVars φ = ∅ ∧
      (∃ (g : ℕ → ℕ) (w₀ : ℕ), eval g w₀ φ) ∧
      ∀ (N : ℕ) (g : ℕ → Fin N) (w₀ : Fin N), eval g w₀ φ →
        2 ^ (C * (Nat.log2 (astSize φ) + 1) ^ c) < N := by
  obtain ⟨k, hk⟩ := quasipoly_lt_two_pow C c
  refine ⟨Phi_closed k, hygienic_Phi_closed k, noTopBot_Phi_closed k, freeVars_Phi_closed k,
    ⟨fun _ => 0, 0, Phi_closed_satisfiable k (fun _ => 0) 0⟩, ?_⟩
  intro N g w₀ hsat
  have hN : 2 ^ k + 4 ≤ N := (Phi_closed_fin_iff k N).mp ⟨g, w₀, hsat⟩
  rw [astSize_Phi_closed k]
  have hlog_le : Nat.log2 (35 * k + 23) ≤ Nat.log2 (35 * k + 25) := by
    by_cases h0 : 35 * k + 23 = 0
    · omega
    · by_contra hgt
      have h1 : Nat.log2 (35 * k + 25) < Nat.log2 (35 * k + 23) := by omega
      have h2 := (Nat.log2_lt (by omega : 35 * k + 25 ≠ 0)).mp h1
      have h3 := Nat.log2_self_le h0
      omega
  have hqp_le : 2 ^ (C * (Nat.log2 (35 * k + 23) + 1) ^ c) ≤
      2 ^ (C * (Nat.log2 (35 * k + 25) + 1) ^ c) :=
    Nat.pow_le_pow_right (by decide : 0 < 2)
      (Nat.mul_le_mul_left C (Nat.pow_le_pow_left (by omega) c))
  omega

/-- **Main Theorem 3 (Direct Refutation of Any Polynomial Size Model Property):**
For every `C c : ℕ`, there exists a satisfiable, hygienic `Phi k` whose every satisfying
`(ℕ, <)`-model has nominal gap strictly exceeding `C * (astSize (Phi k)) ^ c`. -/
theorem refute_polynomial_gap_model_property (C c : ℕ) :
    ∃ φ : MHLFormula,
      Hygienic φ ∧ NoTopBot φ ∧ freeVars φ = {varU 0, varV 0} ∧
      (∃ (g : ℕ → ℕ) (w₀ : ℕ), eval g w₀ φ) ∧
      ∀ (g : ℕ → ℕ) (w₀ : ℕ), eval g w₀ φ →
        C * (astSize φ) ^ c < g (varV 0) - g (varU 0) := by
  -- Use `C * n ^ c ≤ 2 ^ (C + c * (Nat.log2 n + 1)) ≤ 2 ^ ((C + c) * (Nat.log2 n + 1) ^ 1)`!
  obtain ⟨φ, hhyg, hntb, hfv, hsat, hbound⟩ :=
    refute_quasipolynomial_gap_model_property (C + c) 1
  refine ⟨φ, hhyg, hntb, hfv, hsat, fun g w₀ h => ?_⟩
  have h1 := hbound g w₀ h
  have hsz_pos : 1 ≤ astSize φ := by cases φ <;> simp [astSize] <;> omega
  have hn_lt : astSize φ < 2 ^ (Nat.log2 (astSize φ) + 1) :=
    (Nat.log2_lt (by omega)).mp (Nat.lt_succ_self _)
  have hC_le : C ≤ 2 ^ C := le_of_lt (nat_lt_two_pow C)
  have hpow_le : (astSize φ) ^ c ≤ (2 ^ (Nat.log2 (astSize φ) + 1)) ^ c :=
    Nat.pow_le_pow_left (le_of_lt hn_lt) c
  have hle : C * (astSize φ) ^ c ≤ 2 ^ ((C + c) * (Nat.log2 (astSize φ) + 1) ^ 1) := by
    calc C * (astSize φ) ^ c
        ≤ 2 ^ C * (2 ^ (Nat.log2 (astSize φ) + 1)) ^ c := Nat.mul_le_mul hC_le hpow_le
      _ = 2 ^ C * 2 ^ ((Nat.log2 (astSize φ) + 1) * c) := by rw [← pow_mul]
      _ = 2 ^ (C + (Nat.log2 (astSize φ) + 1) * c) := (pow_add 2 _ _).symm
      _ ≤ 2 ^ ((C + c) * (Nat.log2 (astSize φ) + 1) ^ 1) := by
          apply Nat.pow_le_pow_right (by decide : 0 < 2)
          have hlog1 : 1 ≤ Nat.log2 (astSize φ) + 1 := by omega
          simp only [pow_one]
          nlinarith
  omega

end RefutationOfQPMP

/-! ## Section 5: Anti-Vacuity Sanity Checks & Axiom Audit -/

section SanityChecks

/-- **Sanity Check 1 (`k = 0` explicit small models):**
`Phi 0` is satisfied at `w₀ = 0, u₀ = 3, v₀ = 4` (gap `1 = 2^0`), and `Phi_closed 0` is
SAT on `Fin 5` and UNSAT on `Fin 4`. -/
theorem sanity_k0_small_model :
    let g := Function.update (Function.update (fun _ : ℕ => 0) (varU 0) 3) (varV 0) 4
    eval g 0 (Phi 0) ∧
    (∃ (g' : ℕ → Fin 5) (w₀ : Fin 5), eval g' w₀ (Phi_closed 0)) ∧
    ¬ (∃ (g' : ℕ → Fin 4) (w₀ : Fin 4), eval g' w₀ (Phi_closed 0)) := by
  refine ⟨?_, (Phi_closed_fin_iff 0 5).mpr (by decide), ?_⟩
  · simpa using Phi_satisfiable 0
  · rw [Phi_closed_fin_iff]; decide

/-- **Sanity Check 2 (`k = 1` exact threshold):**
At `w₀ = 0, u₀ = 3`, `Phi 1` is SAT at `v₀ = 5` (gap `2 = 2^1`), UNSAT at `v₀ = 4` (gap `1`),
and `Phi_closed 1` is SAT on `Fin 6` and UNSAT on `Fin 5`. -/
theorem sanity_k1_exact_threshold :
    let gSat := Function.update (Function.update (fun _ : ℕ => 0) (varU 0) 3) (varV 0) 5
    let gUnsat := Function.update (Function.update (fun _ : ℕ => 0) (varU 0) 3) (varV 0) 4
    eval gSat 0 (Phi 1) ∧
    ¬ eval gUnsat 0 (Phi 1) ∧
    (∃ (g' : ℕ → Fin 6) (w₀ : Fin 6), eval g' w₀ (Phi_closed 1)) ∧
    ¬ (∃ (g' : ℕ → Fin 5) (w₀ : Fin 5), eval g' w₀ (Phi_closed 1)) := by
  refine ⟨?_, ?_, (Phi_closed_fin_iff 1 6).mpr (by decide), ?_⟩
  · simpa using Phi_satisfiable 1
  · intro h
    have hgap := (Phi_universal_exponential_gap 1 _ 0 h).2
    have hUV : varU 0 ≠ varV 0 := by unfold varU varV; omega
    simp only [Function.update_self, Function.update_of_ne hUV] at hgap
    omega
  · rw [Phi_closed_fin_iff]; decide

/-- **Sanity Check 3 (Universal exact sharpness at gap `2^k - 1` UNSAT vs `2^k` SAT for ALL `k`):** -/
theorem sanity_sharp_threshold_all_k (k : ℕ) :
    let gSat := Function.update (Function.update (fun _ : ℕ => 0) (varU 0) 3) (varV 0) (3 + 2 ^ k)
    let gUnsat := Function.update (Function.update (fun _ : ℕ => 0) (varU 0) 3) (varV 0) (3 + 2 ^ k - 1)
    eval gSat 0 (Phi k) ∧ ¬ eval gUnsat 0 (Phi k) := by
  refine ⟨Phi_satisfiable k, ?_⟩
  intro h
  have hgap := (Phi_universal_exponential_gap k _ 0 h).2
  have hUV : varU 0 ≠ varV 0 := by unfold varU varV; omega
  have hpow : 1 ≤ 2 ^ k := Nat.one_le_two_pow
  simp only [Function.update_self, Function.update_of_ne hUV] at hgap
  omega

/-- **Sanity Check 4 (`dirSuc` non-vacuity):** When `g varS = g varR + 2`, `dirSuc` is false. -/
theorem sanity_dirSuc_failure_when_non_adjacent (g : ℕ → ℕ) (w₀ : ℕ)
    (h : g varS = g varR + 2) : ¬ eval g w₀ dirSuc := by
  rw [eval_dirSuc_iff g w₀ (by omega)]
  omega

end SanityChecks

#print axioms eval_congr_freeVars
#print axioms astSize_Phi
#print axioms astSize_Phi_closed
#print axioms noTopBot_Phi
#print axioms noTopBot_Phi_closed
#print axioms freeVars_Phi
#print axioms freeVars_Phi_closed
#print axioms hygienic_Phi
#print axioms hygienic_Phi_closed
#print axioms eval_dirSuc_iff
#print axioms eval_buildPsi_iff
#print axioms eval_Phi_iff
#print axioms Phi_satisfiable
#print axioms Phi_universal_exponential_gap
#print axioms Phi_closed_satisfiable
#print axioms Phi_closed_fin_iff
#print axioms quasipoly_lt_two_pow
#print axioms refute_quasipolynomial_gap_model_property
#print axioms refute_quasipolynomial_finite_frame_property
#print axioms refute_polynomial_gap_model_property
#print axioms sanity_k0_small_model
#print axioms sanity_k1_exact_threshold
#print axioms sanity_sharp_threshold_all_k
#print axioms sanity_dirSuc_failure_when_non_adjacent

end OpenMath.Goller2012MonotoneHybridQpmp
