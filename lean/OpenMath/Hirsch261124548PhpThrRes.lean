import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Prod
import Mathlib.Tactic

/-!
# Degree-of-Falsity Transition for `PHP^{n+1}_n` in Threshold Resolution (`ThrRes`)

Formalization of `targets/hirsch-2611.24548-php-thrres/PROOF.md` settling the open question of
Edward A. Hirsch and Dmitrii Sluch, *"Further simulations between tropical and linear programming"*,
`arXiv:2611.24548v1` (§5.3 Proposition 5.4 `prop:php-hierarchy` and §6 Open questions).

## Contents

1. **Primary-Source `ThrRes` Proof System (`def:thrres`, `def:degree-falsity`, `thm:thrres-sound`):**
   - Threshold conditions `f ≥ s` with nonnegative integer literal coefficients and integer thresholds.
   - DAG-ordered proofs starting from the unique source `0 ≥ 0` using the five rules
     `Cl`, `Res`, `Weak`, `Intro`, `Sim`; refutations derive `0 ≥ 1`; degree of falsity
     `df(π) = max { s : (f ≥ s) ∈ π }`.
   - Soundness theorem (`thrRes_sound`): no satisfiable CNF admits a `ThrRes` refutation.
2. **Ordinary Pigeonhole Principle `PHP^{n+1}_n` (`prop:php-hierarchy`):**
   - Variables `p_{i,j}` for `(i, j) : Fin (n + 1) × Fin n`, pigeon clauses `⋁_j p_{i,j}`,
     and hole clauses `¬p_{i,j} ∨ ¬p_{i',j}` (`i ≠ i'`).
3. **Part 1 — Main Upper Bound (`hirsch_php_thrres_upper_bound`):**
   - **Lemma 1 (`lemma1_hole_elimination`):** Threshold-preserving hole elimination deriving
     `A ≥ s - 1` from `A + ∑_{i=1}^{n+1} p_{i,j} ≥ s` in `(n + 1)(3n + 4)/2` additional lines
     with all intermediate thresholds in `{s - 1, s}` and all literal coefficients in `{0, 1}`.
   - **Theorem Part 1 (`hirsch_php_thrres_upper_bound`):** For every `n ≥ 2`, constructs an
     explicit `ThrRes` refutation `π` of `PHP^{n+1}_n` with:
     - exact line count `π.lines.length = (3 * n ^ 3 + 7 * n ^ 2 + 6 * n + 4) / 2`
       (and `2 * π.lines.length = 3 * n ^ 3 + 7 * n ^ 2 + 6 * n + 4`),
     - exact degree of falsity `π.df = n + 1` (halving Proposition 5.4's `2n + 1`),
     - all literal coefficients in `{0, 1}`, and
     - explicit polynomial unary size `O(n^5)`.
4. **Part 2 Structural Core — Restriction (`lemma2_restriction`) and Semantic Complexity
   (`lemma3_semantic_complexity`, `lemma3_structural`):**
   - **Lemma 2:** Every `ThrRes` refutation of `PHP^{n+1}_n` restricts under any partial matching `ρ`
     leaving `m ≥ 1` unset holes to a `ThrRes` refutation `π|_ρ` of `PHP^{m+1}_m` whose every
     non-source line `L'` satisfies `|S⁺(L')| ≤ |S⁺(L)| + 1` and `|H⁻(L')| ≤ |H⁻(L)| + 1`
     for some line `L ∈ π` with `s_ρ(L) ≥ 1`.
   - **Lemma 3:** Semantic complexity `μ_m` satisfies `μ_m(0 ≥ 0) = 0`, `μ_m(0 ≥ 1) = m + 1`,
     rule monotonicity/subadditivity, existence of a medium-complexity line `L*` with
     `m / 5 ≤ μ_m(L*) < 2m / 5` (for `m ≥ 10`), and the structural lower bound
     `|H⁻(L')| < m / 5 → |S⁺(L')| ≥ 2m² / 25`.
   - **Corollary (`part2_deterministic_heavy_line_survival`):** For every `n ≥ 400`, every
     `ThrRes` refutation `π` of `PHP^{n+1}_n`, and every partial matching `ρ` leaving `⌈n/2⌉` holes,
     some heavy line `L ∈ π` (`11 * |H⁻(L)| ≥ n ∨ 80 * |S⁺(L)| ≥ n²`) survives `ρ` (`s_ρ(L) ≥ 1`).
-/

namespace OpenMath.Hirsch261124548PhpThrRes

/-! ## Section 1: Literals, Clauses, and Threshold Conditions -/

/-- A Boolean literal over variable type `V`. -/
inductive Literal (V : Type*) where
  | pos : V → Literal V
  | neg : V → Literal V
  deriving DecidableEq, Repr

namespace Literal

/-- Underlying variable of a literal. -/
def var {V : Type*} : Literal V → V
  | pos v => v
  | neg v => v

/-- Complementary literal. -/
def negate {V : Type*} : Literal V → Literal V
  | pos v => neg v
  | neg v => pos v

@[simp] lemma negate_pos {V : Type*} (v : V) : (pos v).negate = neg v := rfl
@[simp] lemma negate_neg {V : Type*} (v : V) : (neg v).negate = pos v := rfl
@[simp] lemma negate_negate {V : Type*} (l : Literal V) : l.negate.negate = l := by
  cases l <;> rfl

/-- Boolean evaluation of a literal under a truth assignment `α : V → Bool`. -/
def eval {V : Type*} (α : V → Bool) : Literal V → Bool
  | pos v => α v
  | neg v => !(α v)

@[simp] lemma eval_pos {V : Type*} (α : V → Bool) (v : V) : (pos v).eval α = α v := rfl
@[simp] lemma eval_neg {V : Type*} (α : V → Bool) (v : V) : (neg v).eval α = !(α v) := rfl

lemma eval_negate {V : Type*} (α : V → Bool) (l : Literal V) :
    l.negate.eval α = !(l.eval α) := by
  cases l <;> simp [eval, negate]

end Literal

/-- A CNF clause represented as a finite set of literals. -/
abbrev Clause (V : Type*) := Finset (Literal V)

/-- A clause is satisfied by `α` if at least one of its literals evaluates to `true`. -/
def Clause.Sat {V : Type*} (α : V → Bool) (C : Clause V) : Prop :=
  ∃ l ∈ C, l.eval α = true

/-- A CNF formula `F` is satisfied by `α` if every clause in `F` is satisfied by `α`. -/
def CNFSat {V : Type*} (F : Set (Clause V)) (α : V → Bool) : Prop :=
  ∀ C ∈ F, C.Sat α

/-- A nonnegative integer linear combination `f = ∑_v (a_v x_v + b_v ¬x_v)` of literals
(`report-arxiv.tex` §2 / `sec:thrres-def`). -/
@[ext]
structure ThrForm (V : Type*) where
  pos : V → ℕ
  neg : V → ℕ

namespace ThrForm

variable {V : Type*}

instance : Zero (ThrForm V) := ⟨⟨fun _ => 0, fun _ => 0⟩⟩
instance : Add (ThrForm V) := ⟨fun f g => ⟨fun v => f.pos v + g.pos v, fun v => f.neg v + g.neg v⟩⟩

@[simp] lemma zero_pos (v : V) : (0 : ThrForm V).pos v = 0 := rfl
@[simp] lemma zero_neg (v : V) : (0 : ThrForm V).neg v = 0 := rfl
@[simp] lemma add_pos (f g : ThrForm V) (v : V) : (f + g).pos v = f.pos v + g.pos v := rfl
@[simp] lemma add_neg (f g : ThrForm V) (v : V) : (f + g).neg v = f.neg v + g.neg v := rfl

instance : AddCommMonoid (ThrForm V) where
  add_assoc a b c := by ext v <;> simp [Nat.add_assoc]
  zero_add a := by ext v <;> simp
  add_zero a := by ext v <;> simp
  add_comm a b := by ext v <;> simp [Nat.add_comm]
  nsmul := nsmulRec

/-- Pointwise dominance `f ≤ g` on literal coefficients. -/
def Le (f g : ThrForm V) : Prop :=
  ∀ v, f.pos v ≤ g.pos v ∧ f.neg v ≤ g.neg v

lemma le_refl (f : ThrForm V) : f.Le f := fun _ => ⟨le_rfl, le_rfl⟩

lemma le_trans {f g h : ThrForm V} (h1 : f.Le g) (h2 : g.Le h) : f.Le h :=
  fun v => ⟨_root_.le_trans (h1 v).1 (h2 v).1, _root_.le_trans (h1 v).2 (h2 v).2⟩

lemma le_add_right (f g : ThrForm V) : f.Le (f + g) :=
  fun _ => ⟨Nat.le_add_right _ _, Nat.le_add_right _ _⟩

lemma add_le_add_left {f g : ThrForm V} (h : f.Le g) (a : ThrForm V) : (a + f).Le (a + g) :=
  fun v => ⟨Nat.add_le_add_left (h v).1 _, Nat.add_le_add_left (h v).2 _⟩

/-- Every literal coefficient of `f` lies in `{0, 1}`. -/
def CoeffLeOne (f : ThrForm V) : Prop :=
  ∀ v, f.pos v ≤ 1 ∧ f.neg v ≤ 1

lemma coeffLeOne_zero : (0 : ThrForm V).CoeffLeOne := fun _ => ⟨by simp, by simp⟩

lemma sum_pos {ι : Type*} (s : Finset ι) (F : ι → ThrForm V) (v : V) :
    (∑ i ∈ s, F i).pos v = ∑ i ∈ s, (F i).pos v := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | insert a s ha ih => simp [Finset.sum_insert ha, ih]

lemma sum_neg {ι : Type*} (s : Finset ι) (F : ι → ThrForm V) (v : V) :
    (∑ i ∈ s, F i).neg v = ∑ i ∈ s, (F i).neg v := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | insert a s ha ih => simp [Finset.sum_insert ha, ih]

/-- Single literal with coefficient `1`. -/
def singleLit [DecidableEq V] : Literal V → ThrForm V
  | Literal.pos v => ⟨fun u => if u = v then 1 else 0, fun _ => 0⟩
  | Literal.neg v => ⟨fun _ => 0, fun u => if u = v then 1 else 0⟩

@[simp] lemma singleLit_pos_pos [DecidableEq V] (v u : V) :
    (singleLit (Literal.pos v)).pos u = if u = v then 1 else 0 := rfl
@[simp] lemma singleLit_pos_neg [DecidableEq V] (v u : V) :
    (singleLit (Literal.pos v)).neg u = 0 := rfl
@[simp] lemma singleLit_neg_pos [DecidableEq V] (v u : V) :
    (singleLit (Literal.neg v)).pos u = 0 := rfl
@[simp] lemma singleLit_neg_neg [DecidableEq V] (v u : V) :
    (singleLit (Literal.neg v)).neg u = if u = v then 1 else 0 := rfl

/-- Linear encoding `∑_{l ∈ C} l` of a CNF clause `C`. -/
def ofClause [DecidableEq V] (C : Clause V) : ThrForm V :=
  ∑ l ∈ C, singleLit l

/-- Evaluation `f(α) = ∑_v (a_v [α(v)=1] + b_v [α(v)=0])` on a Boolean point `α : V → Bool`. -/
def eval [Fintype V] (α : V → Bool) (f : ThrForm V) : ℕ :=
  ∑ v : V, if α v then f.pos v else f.neg v

@[simp] lemma eval_zero [Fintype V] (α : V → Bool) : (0 : ThrForm V).eval α = 0 := by
  simp [eval]

lemma eval_add [Fintype V] (α : V → Bool) (f g : ThrForm V) :
    (f + g).eval α = f.eval α + g.eval α := by
  simp only [eval, add_pos, add_neg, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun v _ => ?_
  cases α v <;> simp

lemma eval_sum [Fintype V] {ι : Type*} (α : V → Bool) (s : Finset ι) (F : ι → ThrForm V) :
    (∑ i ∈ s, F i).eval α = ∑ i ∈ s, (F i).eval α := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | insert a s ha ih => rw [Finset.sum_insert ha, Finset.sum_insert ha, eval_add, ih]

lemma eval_singleLit [Fintype V] [DecidableEq V] (α : V → Bool) (l : Literal V) :
    (singleLit l).eval α = if l.eval α then 1 else 0 := by
  cases l with
  | pos v =>
    unfold eval
    rw [Finset.sum_eq_single v]
    · cases h : α v <;> simp [Literal.eval, h]
    · intro u _ huv
      cases α u <;> simp [huv]
    · intro hv; exact (hv (Finset.mem_univ v)).elim
  | neg v =>
    unfold eval
    rw [Finset.sum_eq_single v]
    · cases h : α v <;> simp [Literal.eval, h]
    · intro u _ huv
      cases α u <;> simp [huv]
    · intro hv; exact (hv (Finset.mem_univ v)).elim

lemma eval_comp_pair [Fintype V] [DecidableEq V] (α : V → Bool) (l : Literal V) :
    (singleLit l + singleLit l.negate).eval α = 1 := by
  rw [eval_add, eval_singleLit, eval_singleLit, Literal.eval_negate]
  cases l.eval α <;> decide

lemma eval_ofClause_pos [Fintype V] [DecidableEq V] {α : V → Bool} {C : Clause V}
    (hC : C.Sat α) : 1 ≤ (ofClause C).eval α := by
  rcases hC with ⟨l, hl, hsat⟩
  unfold ofClause
  rw [eval_sum, ← Finset.add_sum_erase _ _ hl, eval_singleLit, hsat]
  simp

/-- Total literal multiplicity `|f| = ∑_l a_l` (`report-arxiv.tex` L508). -/
def totalWeight [Fintype V] (f : ThrForm V) : ℕ :=
  ∑ v : V, (f.pos v + f.neg v)

lemma totalWeight_le_of_coeffLeOne [Fintype V] {f : ThrForm V} (hf : f.CoeffLeOne) :
    f.totalWeight ≤ 2 * Fintype.card V := by
  unfold totalWeight
  calc ∑ v : V, (f.pos v + f.neg v)
      ≤ ∑ _v : V, 2 := Finset.sum_le_sum fun v _ => by
        have hv := hf v; omega
    _ = Fintype.card V * 2 := by simp
    _ = 2 * Fintype.card V := Nat.mul_comm _ _

end ThrForm

/-- A threshold condition `f ≥ s` (`report-arxiv.tex` `def:thrres`). -/
@[ext]
structure ThrLine (V : Type*) where
  form : ThrForm V
  thresh : ℤ

namespace ThrLine

/-- The source axiom `0 ≥ 0`. -/
def zero {V : Type*} : ThrLine V := ⟨0, 0⟩

/-- The contradiction line `0 ≥ 1`. -/
def bot {V : Type*} : ThrLine V := ⟨0, 1⟩

/-- Boolean satisfaction of `f ≥ s` at `α : V → Bool`. -/
def Sat {V : Type*} [Fintype V] (α : V → Bool) (L : ThrLine V) : Prop :=
  L.thresh ≤ (L.form.eval α : ℤ)

/-- Unary encoding size of a single line: `1` (the vertex) plus unary length of all literal
coefficients `|f|` plus unary length `|s|` of its threshold (`def:thrres`). -/
def unarySize {V : Type*} [Fintype V] (L : ThrLine V) : ℕ :=
  1 + L.form.totalWeight + L.thresh.natAbs

end ThrLine

/-! ## Section 2: Threshold Resolution (`ThrRes`), Degree of Falsity, and Soundness -/

/-- One inference step of Threshold Resolution (`def:thrres`, `report-arxiv.tex` L519–525):
deriving a line from previously derived lines in `ctx` relative to input CNF `F`. -/
inductive ThrStep {V : Type*} [DecidableEq V] (F : Set (Clause V)) (ctx : List (ThrLine V)) :
    ThrLine V → Prop where
  /-- `Cl`: from `f ≥ s` derive `f + ∑_{l ∈ C} l ≥ s + 1` for a clause `C ∈ F`. -/
  | cl {L : ThrLine V} {C : Clause V} :
      L ∈ ctx → C ∈ F → ThrStep F ctx ⟨L.form + ThrForm.ofClause C, L.thresh + 1⟩
  /-- `Res`: from `f + x_v ≥ s` and `f + ¬x_v ≥ s` derive `f ≥ s`. -/
  | res {f : ThrForm V} {s : ℤ} (v : V) :
      ⟨f + ThrForm.singleLit (Literal.pos v), s⟩ ∈ ctx →
      ⟨f + ThrForm.singleLit (Literal.neg v), s⟩ ∈ ctx →
      ThrStep F ctx ⟨f, s⟩
  /-- `Weak`: from `f ≥ s` derive `f + l ≥ s` for any literal `l`. -/
  | weak {L : ThrLine V} (l : Literal V) :
      L ∈ ctx → ThrStep F ctx ⟨L.form + ThrForm.singleLit l, L.thresh⟩
  /-- `Intro`: from `f ≥ s` derive `f + l + ¬l ≥ s + 1`. -/
  | intro {L : ThrLine V} (l : Literal V) :
      L ∈ ctx →
      ThrStep F ctx ⟨L.form + ThrForm.singleLit l + ThrForm.singleLit l.negate, L.thresh + 1⟩
  /-- `Sim`: from `f + l + ¬l ≥ s` derive `f ≥ s - 1`. -/
  | sim {f : ThrForm V} {s : ℤ} (l : Literal V) :
      ⟨f + ThrForm.singleLit l + ThrForm.singleLit l.negate, s⟩ ∈ ctx →
      ThrStep F ctx ⟨f, s - 1⟩

lemma ThrStep.mono {V : Type*} [DecidableEq V] {F : Set (Clause V)}
    {ctx₁ ctx₂ : List (ThrLine V)} {L : ThrLine V}
    (hsub : ∀ x, x ∈ ctx₁ → x ∈ ctx₂) (h : ThrStep F ctx₁ L) : ThrStep F ctx₂ L := by
  cases h with
  | cl hL hC => exact ThrStep.cl (hsub _ hL) hC
  | res v h1 h2 => exact ThrStep.res v (hsub _ h1) (hsub _ h2)
  | weak l hL => exact ThrStep.weak l (hsub _ hL)
  | intro l hL => exact ThrStep.intro l (hsub _ hL)
  | sim l hL => exact ThrStep.sim l (hsub _ hL)

lemma ThrStep.sound {V : Type*} [Fintype V] [DecidableEq V] {F : Set (Clause V)}
    {ctx : List (ThrLine V)} {L : ThrLine V} {α : V → Bool}
    (hF : CNFSat F α) (hctx : ∀ M ∈ ctx, M.Sat α) (hstep : ThrStep F ctx L) : L.Sat α := by
  cases hstep with
  | cl hL hC =>
    have h1 := hctx _ hL
    have h2 : 1 ≤ (ThrForm.ofClause _).eval α := ThrForm.eval_ofClause_pos (hF _ hC)
    unfold ThrLine.Sat at h1 ⊢
    rw [ThrForm.eval_add]
    push_cast
    omega
  | res v h1 h2 =>
    have hs1 := hctx _ h1
    have hs2 := hctx _ h2
    unfold ThrLine.Sat at hs1 hs2 ⊢
    rw [ThrForm.eval_add, ThrForm.eval_singleLit] at hs1 hs2
    cases hv : α v
    · simp [Literal.eval, hv] at hs1; exact hs1
    · simp [Literal.eval, hv] at hs2; exact hs2
  | weak l hL =>
    have h1 := hctx _ hL
    unfold ThrLine.Sat at h1 ⊢
    rw [ThrForm.eval_add]
    push_cast
    omega
  | intro l hL =>
    have h1 := hctx _ hL
    unfold ThrLine.Sat at h1 ⊢
    rw [add_assoc, ThrForm.eval_add, ThrForm.eval_comp_pair]
    push_cast
    omega
  | sim l hL =>
    have h1 := hctx _ hL
    unfold ThrLine.Sat at h1 ⊢
    dsimp only at h1 ⊢
    rw [add_assoc, ThrForm.eval_add, ThrForm.eval_comp_pair] at h1
    push_cast at h1
    omega

/-- A `ThrRes` proof (`def:thrres`) in topological DAG order: a nonempty finite sequence of lines
starting from the single source `0 ≥ 0`, where every subsequent line is derived by one of
`Cl`, `Res`, `Weak`, `Intro`, `Sim` from strictly earlier lines. -/
structure ThrProof {V : Type*} [DecidableEq V] (F : Set (Clause V)) where
  lines : List (ThrLine V)
  nonempty : lines ≠ []
  source_zero : lines[0]'(List.length_pos_of_ne_nil nonempty) = ThrLine.zero
  step_valid : ∀ (k : ℕ) (hk : k < lines.length), 0 < k →
    ThrStep F (lines.take k) (lines[k]'hk)

namespace ThrProof

private lemma foldl_max_ge_init {V : Type*} (ls : List (ThrLine V)) (init : ℤ) :
    init ≤ ls.foldl (fun acc L => max acc L.thresh) init := by
  induction ls generalizing init with
  | nil => exact le_rfl
  | cons a t ih =>
    exact le_trans (le_max_left init a.thresh) (ih (max init a.thresh))

private lemma foldl_max_ge_mem {V : Type*} (ls : List (ThrLine V)) (init : ℤ) {L : ThrLine V} (hL : L ∈ ls) :
    L.thresh ≤ ls.foldl (fun acc M => max acc M.thresh) init := by
  induction ls generalizing init with
  | nil => cases hL
  | cons a t ih =>
    simp only [List.foldl_cons]
    rcases List.mem_cons.mp hL with rfl | ht
    · exact le_trans (le_max_right init L.thresh) (foldl_max_ge_init t _)
    · exact ih _ ht

private lemma foldl_max_le {V : Type*} (ls : List (ThrLine V)) (init B : ℤ)
    (hinit : init ≤ B) (hls : ∀ L ∈ ls, L.thresh ≤ B) :
    ls.foldl (fun acc M => max acc M.thresh) init ≤ B := by
  induction ls generalizing init with
  | nil => exact hinit
  | cons a t ih =>
    simp only [List.foldl_cons]
    exact ih (max init a.thresh) (max_le hinit (hls a (List.mem_cons_self ..)))
      (fun L hL => hls L (List.mem_cons_of_mem a hL))

private lemma foldl_max_eq_init_or_mem {V : Type*} (ls : List (ThrLine V)) (init : ℤ) :
    ls.foldl (fun acc M => max acc M.thresh) init = init ∨
      ∃ L ∈ ls, ls.foldl (fun acc M => max acc M.thresh) init = L.thresh := by
  induction ls generalizing init with
  | nil => exact Or.inl rfl
  | cons a t ih =>
    simp only [List.foldl_cons]
    rcases ih (max init a.thresh) with h | ⟨L, hL, hEq⟩
    · rw [h]
      rcases le_total init a.thresh with hle | hle
      · right; exact ⟨a, List.mem_cons_self .., max_eq_right hle⟩
      · left; exact max_eq_left hle
    · right; exact ⟨L, List.mem_cons_of_mem a hL, hEq⟩

variable {V : Type*} [DecidableEq V] {F : Set (Clause V)}

/-- A `ThrRes` proof is a refutation if it contains the line `0 ≥ 1` (`def:thrres`). -/
def IsRefutation (π : ThrProof F) : Prop :=
  ThrLine.bot ∈ π.lines

/-- Degree of falsity `df(π) = max { s : (f ≥ s) ∈ π }` (`def:degree-falsity`,
`report-arxiv.tex` L569–576). Since `0 ≥ 0` is always a line of `π`, the maximum is `≥ 0`. -/
def df (π : ThrProof F) : ℤ :=
  π.lines.foldl (fun acc L => max acc L.thresh) 0

/-- All literal coefficients throughout `π` lie in `{0, 1}`. -/
def AllCoeffsZeroOne (π : ThrProof F) : Prop :=
  ∀ L ∈ π.lines, L.form.CoeffLeOne

/-- Unary size of a `ThrRes` proof (`def:thrres` L528). -/
def unarySize [Fintype V] (π : ThrProof F) : ℕ :=
  (π.lines.map ThrLine.unarySize).sum

lemma zero_mem (π : ThrProof F) : ThrLine.zero ∈ π.lines := by
  have hpos : 0 < π.lines.length := List.length_pos_of_ne_nil π.nonempty
  rw [← π.source_zero]
  exact List.getElem_mem hpos

lemma le_df (π : ThrProof F) {L : ThrLine V} (hL : L ∈ π.lines) : L.thresh ≤ π.df :=
  foldl_max_ge_mem π.lines 0 hL

lemma df_le (π : ThrProof F) {B : ℤ} (hB0 : 0 ≤ B) (h : ∀ L ∈ π.lines, L.thresh ≤ B) :
    π.df ≤ B :=
  foldl_max_le π.lines 0 B hB0 h

lemma exists_line_eq_df (π : ThrProof F) : ∃ L ∈ π.lines, L.thresh = π.df := by
  rcases foldl_max_eq_init_or_mem π.lines 0 with h0 | ⟨L, hL, hEq⟩
  · exact ⟨ThrLine.zero, π.zero_mem, by rw [df, h0]; rfl⟩
  · exact ⟨L, hL, hEq.symm⟩

lemma df_eq_of_bounds (π : ThrProof F) {B : ℤ} (hB0 : 0 ≤ B)
    (hle : ∀ L ∈ π.lines, L.thresh ≤ B) (hex : ∃ L ∈ π.lines, L.thresh = B) :
    π.df = B := by
  apply le_antisymm
  · exact π.df_le hB0 hle
  · rcases hex with ⟨L, hL, rfl⟩
    exact π.le_df hL

/-- Soundness of every line in a `ThrRes` proof (`thm:thrres-sound`). -/
lemma sound_getElem [Fintype V] (π : ThrProof F) {α : V → Bool} (hF : CNFSat F α) :
    ∀ (k : ℕ) (hk : k < π.lines.length), (π.lines[k]'hk).Sat α := by
  intro k
  induction k using Nat.strong_induction_on with
  | ind k ih =>
    intro hk
    by_cases hk0 : k = 0
    · subst hk0
      rw [π.source_zero]
      unfold ThrLine.Sat ThrLine.zero
      simp
    · have hkpos : 0 < k := Nat.pos_of_ne_zero hk0
      apply ThrStep.sound hF _ (π.step_valid k hk hkpos)
      intro M hM
      rw [List.mem_iff_getElem] at hM
      rcases hM with ⟨j, hj, rfl⟩
      have hj_lt_k : j < k := by
        rw [List.length_take] at hj
        exact lt_of_lt_of_le hj (Nat.min_le_left _ _)
      have hj_lt_len : j < π.lines.length := lt_trans hj_lt_k hk
      have hget : (π.lines.take k)[j]'hj = π.lines[j]'hj_lt_len := List.getElem_take
      rw [hget]
      exact ih j hj_lt_k hj_lt_len

lemma sound_lines [Fintype V] (π : ThrProof F) {α : V → Bool} (hF : CNFSat F α)
    {L : ThrLine V} (hL : L ∈ π.lines) : L.Sat α := by
  rw [List.mem_iff_getElem] at hL
  rcases hL with ⟨k, hk, rfl⟩
  exact π.sound_getElem hF k hk

/-- **Theorem (`thm:thrres-sound`, `arXiv:2611.24548v1`):**
If a CNF formula `F` is satisfiable, no `ThrRes` refutation of `F` exists. -/
theorem sound [Fintype V] {α : V → Bool} (hF : CNFSat F α) (π : ThrProof F) :
    ¬ π.IsRefutation := by
  intro href
  have hbot : ThrLine.bot.Sat α := π.sound_lines hF href
  unfold ThrLine.Sat ThrLine.bot at hbot
  simp at hbot

/-- The trivial 1-line `ThrRes` proof consisting solely of the source `0 ≥ 0`. -/
def base (F : Set (Clause V)) : ThrProof F where
  lines := [ThrLine.zero]
  nonempty := by simp
  source_zero := rfl
  step_valid := fun k hk hpos => by simp at hk; omega

end ThrProof

/-- Composable valid extension of a `ThrRes` proof context `ctx` by a list of lines `ext`. -/
def ValidExt {V : Type*} [DecidableEq V] (F : Set (Clause V)) :
    List (ThrLine V) → List (ThrLine V) → Prop
  | _, [] => True
  | ctx, L :: rest => ThrStep F ctx L ∧ ValidExt F (ctx ++ [L]) rest

namespace ValidExt

variable {V : Type*} [DecidableEq V] {F : Set (Clause V)}

lemma nil (ctx : List (ThrLine V)) : ValidExt F ctx [] := trivial

lemma single {ctx : List (ThrLine V)} {L : ThrLine V} (h : ThrStep F ctx L) :
    ValidExt F ctx [L] := ⟨h, trivial⟩

lemma mono {ctx₁ ctx₂ ext : List (ThrLine V)}
    (hsub : ∀ x, x ∈ ctx₁ → x ∈ ctx₂) (h : ValidExt F ctx₁ ext) : ValidExt F ctx₂ ext := by
  induction ext generalizing ctx₁ ctx₂ with
  | nil => trivial
  | cons L rest ih =>
    refine ⟨h.1.mono hsub, ih (fun x hx => ?_) h.2⟩
    rcases List.mem_append.mp hx with h1 | h2
    · exact List.mem_append_left _ (hsub x h1)
    · exact List.mem_append_right _ h2

lemma append {ctx ext₁ ext₂ : List (ThrLine V)}
    (h1 : ValidExt F ctx ext₁) (h2 : ValidExt F (ctx ++ ext₁) ext₂) :
    ValidExt F ctx (ext₁ ++ ext₂) := by
  induction ext₁ generalizing ctx with
  | nil => simpa using h2
  | cons L rest ih =>
    refine ⟨h1.1, ih h1.2 ?_⟩
    simpa [List.append_assoc] using h2

lemma step_at {ctx ext : List (ThrLine V)} (h : ValidExt F ctx ext) :
    ∀ (j : ℕ) (hj : j < ext.length), ThrStep F (ctx ++ ext.take j) (ext[j]'hj) := by
  induction ext generalizing ctx with
  | nil => intro j hj; simp at hj
  | cons L rest ih =>
    intro j hj
    cases j with
    | zero => simpa using h.1
    | succ j =>
      have hj' : j < rest.length := by simpa using hj
      have hstep := ih h.2 j hj'
      simpa [List.append_assoc] using hstep

end ValidExt

/-- Append a valid extension `ext` to an existing `ThrProof F`. -/
def ThrProof.appendExt {V : Type*} [DecidableEq V] {F : Set (Clause V)}
    (π : ThrProof F) (ext : List (ThrLine V)) (hext : ValidExt F π.lines ext) : ThrProof F where
  lines := π.lines ++ ext
  nonempty := fun h => π.nonempty (List.append_eq_nil_iff.mp h).1
  source_zero := by
    have hpos : 0 < π.lines.length := List.length_pos_of_ne_nil π.nonempty
    rw [List.getElem_append_left hpos]
    exact π.source_zero
  step_valid := by
    intro k hk hkpos
    by_cases hlt : k < π.lines.length
    · rw [List.take_append_of_le_length (le_of_lt hlt), List.getElem_append_left hlt]
      exact π.step_valid k hlt hkpos
    · have hle : π.lines.length ≤ k := Nat.le_of_not_lt hlt
      let j := k - π.lines.length
      have hj : j < ext.length := by
        have hlen : (π.lines ++ ext).length = π.lines.length + ext.length := List.length_append
        omega
      have htake : (π.lines ++ ext).take k = π.lines ++ ext.take j := by
        rw [List.take_append, List.take_of_length_le hle]
      have hget : (π.lines ++ ext)[k]'hk = ext[j]'hj := List.getElem_append_right hle
      rw [htake, hget]
      exact ValidExt.step_at hext j hj

/-! ## Section 3: Ordinary Pigeonhole Principle `PHP^{n+1}_n` -/

/-- Variables `p_{i,j}` of `PHP^{n+1}_n` (`i ∈ Fin (n + 1)`, `j ∈ Fin n`). -/
abbrev PHPVar (n : ℕ) := Fin (n + 1) × Fin n

/-- Pigeon clause `C_i = ⋁_{j ∈ [n]} p_{i,j}`. -/
def pigeonClause (n : ℕ) (i : Fin (n + 1)) : Clause (PHPVar n) :=
  Finset.univ.image (fun j : Fin n => Literal.pos (i, j))

/-- Hole clause `H_{i, i', j} = ¬p_{i,j} ∨ ¬p_{i',j}` (`i ≠ i'`). -/
def holeClause (n : ℕ) (i i' : Fin (n + 1)) (j : Fin n) : Clause (PHPVar n) :=
  {Literal.neg (i, j), Literal.neg (i', j)}

/-- The ordinary pigeonhole principle CNF `PHP^{n+1}_n` (`prop:php-hierarchy`,
`report-arxiv.tex` L1279). -/
def phpCNF (n : ℕ) : Set (Clause (PHPVar n)) :=
  { C | (∃ i : Fin (n + 1), C = pigeonClause n i) ∨
        (∃ (i i' : Fin (n + 1)) (j : Fin n), i ≠ i' ∧ C = holeClause n i i' j) }

lemma pigeonClause_mem_phpCNF (n : ℕ) (i : Fin (n + 1)) :
    pigeonClause n i ∈ phpCNF n :=
  Or.inl ⟨i, rfl⟩

lemma holeClause_mem_phpCNF (n : ℕ) {i i' : Fin (n + 1)} (hne : i ≠ i') (j : Fin n) :
    holeClause n i i' j ∈ phpCNF n :=
  Or.inr ⟨i, i', j, hne, rfl⟩

lemma ofClause_pigeonClause (n : ℕ) (i : Fin (n + 1)) :
    ThrForm.ofClause (pigeonClause n i) = ∑ j : Fin n, ThrForm.singleLit (Literal.pos (i, j)) := by
  unfold ThrForm.ofClause pigeonClause
  rw [Finset.sum_image]
  intro j₁ _ j₂ _ h
  have h1 : (i, j₁) = (i, j₂) := Literal.pos.inj h
  exact (Prod.mk.inj h1).2

lemma ofClause_holeClause (n : ℕ) {i i' : Fin (n + 1)} (hne : i ≠ i') (j : Fin n) :
    ThrForm.ofClause (holeClause n i i' j) =
      ThrForm.singleLit (Literal.neg (i, j)) + ThrForm.singleLit (Literal.neg (i', j)) := by
  unfold ThrForm.ofClause holeClause
  rw [Finset.sum_pair]
  intro h
  exact hne (Prod.mk.inj (Literal.neg.inj h)).1

/-! ## Section 4: Part 1 — Threshold-Preserving Hole Elimination & Degree `n + 1` Refutation -/

/-- Sum of positive literals `∑_{i ∈ Fin (n+1)} p_{i,j}` at hole `j`. -/
def holePosSum (n : ℕ) (j : Fin n) : ThrForm (PHPVar n) :=
  ∑ i : Fin (n + 1), ThrForm.singleLit (Literal.pos (i, j))

/-- Partial sum `∑_{r ≥ t, r ≠ i} p_{r,j}` used in the induction of Lemma 1. -/
def remHoleForm (n : ℕ) (j : Fin n) (t : ℕ) (i : Fin (n + 1)) : ThrForm (PHPVar n) :=
  ∑ r ∈ Finset.univ.filter (fun r : Fin (n + 1) => t ≤ r.val ∧ r ≠ i),
    ThrForm.singleLit (Literal.pos (r, j))

/-- `A` contains no literals (positive or negative) at hole `j`. -/
def DisjointFromHole (n : ℕ) (j : Fin n) (A : ThrForm (PHPVar n)) : Prop :=
  ∀ i : Fin (n + 1), A.pos (i, j) = 0 ∧ A.neg (i, j) = 0

lemma holePosSum_pos (n : ℕ) (j : Fin n) (v : PHPVar n) :
    (holePosSum n j).pos v = if v.2 = j then 1 else 0 := by
  rcases v with ⟨i, h⟩
  unfold holePosSum
  rw [ThrForm.sum_pos]
  by_cases hh : h = j
  · subst hh
    rw [Finset.sum_eq_single i]
    · simp
    · intro r _ hr
      have hne : (i, h) ≠ (r, h) := fun eq => hr (Prod.mk.inj eq).1.symm
      simp [hne]
    · intro hi; exact (hi (Finset.mem_univ i)).elim
  · simp only [hh, ↓reduceIte]
    refine Finset.sum_eq_zero fun r _ => ?_
    have hne : (i, h) ≠ (r, j) := fun eq => hh (Prod.mk.inj eq).2
    simp [hne]

lemma holePosSum_neg (n : ℕ) (j : Fin n) (v : PHPVar n) :
    (holePosSum n j).neg v = 0 := by
  unfold holePosSum
  rw [ThrForm.sum_neg]
  simp

lemma remHoleForm_pos (n : ℕ) (j : Fin n) (t : ℕ) (i : Fin (n + 1)) (v : PHPVar n) :
    (remHoleForm n j t i).pos v = if v.2 = j ∧ t ≤ v.1.val ∧ v.1 ≠ i then 1 else 0 := by
  rcases v with ⟨a, h⟩
  unfold remHoleForm
  rw [ThrForm.sum_pos]
  by_cases hcond : h = j ∧ t ≤ a.val ∧ a ≠ i
  · rcases hcond with ⟨rfl, hta, hne⟩
    simp only [true_and, hta, ne_eq, hne, not_false_eq_true, ↓reduceIte]
    rw [Finset.sum_eq_single a]
    · simp
    · intro r _ hra
      have hneq : (a, h) ≠ (r, h) := fun eq => hra (Prod.mk.inj eq).1.symm
      simp [hneq]
    · intro ha
      exact (ha (Finset.mem_filter.mpr ⟨Finset.mem_univ a, hta, hne⟩)).elim
  · simp only [hcond, ↓reduceIte]
    refine Finset.sum_eq_zero fun r hr => ?_
    have hr' := (Finset.mem_filter.mp hr).2
    have hneq : (a, h) ≠ (r, j) := by
      intro eq
      rcases Prod.mk.inj eq with ⟨rfl, rfl⟩
      exact hcond ⟨rfl, hr'.1, hr'.2⟩
    simp [hneq]

lemma remHoleForm_neg (n : ℕ) (j : Fin n) (t : ℕ) (i : Fin (n + 1)) (v : PHPVar n) :
    (remHoleForm n j t i).neg v = 0 := by
  unfold remHoleForm
  rw [ThrForm.sum_neg]
  simp

lemma remHoleForm_zero_add (n : ℕ) (j : Fin n) (i : Fin (n + 1)) :
    remHoleForm n j 0 i + ThrForm.singleLit (Literal.pos (i, j)) = holePosSum n j := by
  ext ⟨a, h⟩
  · simp only [ThrForm.add_pos, remHoleForm_pos, ThrForm.singleLit_pos_pos, holePosSum_pos]
    by_cases hh : h = j
    · subst hh
      by_cases hai : a = i
      · subst hai; simp
      · have hneq : (a, h) ≠ (i, h) := fun eq => hai (Prod.mk.inj eq).1
        simp [hai, hneq]
    · have hneq : (a, h) ≠ (i, j) := fun eq => hh (Prod.mk.inj eq).2
      simp [hh, hneq]
  · simp [remHoleForm_neg, holePosSum_neg]

lemma remHoleForm_step_self (n : ℕ) (j : Fin n) {t : ℕ} (ht : t < n)
    {i : Fin (n + 1)} (hi : t + 1 ≤ i.val) :
    remHoleForm n j t ⟨t, by omega⟩ =
      remHoleForm n j (t + 1) i + ThrForm.singleLit (Literal.pos (i, j)) := by
  ext ⟨a, h⟩
  · simp only [ThrForm.add_pos, remHoleForm_pos, ThrForm.singleLit_pos_pos]
    by_cases hh : h = j
    · subst hh
      by_cases hai : a = i
      · subst hai
        have hne : a ≠ ⟨t, by omega⟩ := fun eq => by
          have := congrArg Fin.val eq; dsimp at this; omega
        have hta : t ≤ a.val := by omega
        simp [hta, hne]
      · have hneq : (a, h) ≠ (i, h) := fun eq => hai (Prod.mk.inj eq).1
        have hiff : (t ≤ a.val ∧ a ≠ ⟨t, by omega⟩) ↔ t + 1 ≤ a.val := by
          constructor
          · rintro ⟨h1, h2⟩
            have : a.val ≠ t := fun eq => h2 (Fin.ext eq)
            omega
          · intro h1
            exact ⟨by omega, fun eq => by have := congrArg Fin.val eq; dsimp at this; omega⟩
        simp [hai, hneq, hiff]
    · have hneq : (a, h) ≠ (i, j) := fun eq => hh (Prod.mk.inj eq).2
      simp [hh, hneq]
  · simp [remHoleForm_neg]

lemma remHoleForm_step_other (n : ℕ) (j : Fin n) {t : ℕ} (ht : t < n)
    {i : Fin (n + 1)} (hi : t + 1 ≤ i.val) :
    remHoleForm n j t i =
      remHoleForm n j (t + 1) i + ThrForm.singleLit (Literal.pos (⟨t, by omega⟩, j)) := by
  ext ⟨a, h⟩
  · simp only [ThrForm.add_pos, remHoleForm_pos, ThrForm.singleLit_pos_pos]
    by_cases hh : h = j
    · subst hh
      by_cases hat : a = ⟨t, by omega⟩
      · subst hat
        have hne : (⟨t, by omega⟩ : Fin (n + 1)) ≠ i := fun eq => by
          have := congrArg Fin.val eq; dsimp at this; omega
        simp [hne]
      · have hneq : (a, h) ≠ (⟨t, by omega⟩, h) := fun eq => hat (Prod.mk.inj eq).1
        have hiff : t ≤ a.val ↔ t + 1 ≤ a.val := by
          have : a.val ≠ t := fun eq => hat (Fin.ext eq)
          omega
        simp [hneq, hiff]
    · have hneq : (a, h) ≠ (⟨t, by omega⟩, j) := fun eq => hh (Prod.mk.inj eq).2
      simp [hh, hneq]
  · simp [remHoleForm_neg]

lemma remHoleForm_last (n : ℕ) (j : Fin n) :
    remHoleForm n j n ⟨n, by omega⟩ = 0 := by
  ext ⟨a, h⟩
  · simp only [remHoleForm_pos, ThrForm.zero_pos]
    have hnot : ¬ (h = j ∧ n ≤ a.val ∧ a ≠ ⟨n, by omega⟩) := by
      rintro ⟨_, hle, hne⟩
      have ha := a.isLt
      exact hne (Fin.ext (by dsimp; omega))
    simp [hnot]
  · simp [remHoleForm_neg]

/-- Base level (`t = 1` in `PROOF.md`) of Lemma 1: for each `i ∈ Fin (n + 1)`, apply
`Weak(¬p_{i,j})` then `Sim(p_{i,j})` (`2(n + 1)` lines). -/
def holeElimBaseExt (n : ℕ) (j : Fin n) (A : ThrForm (PHPVar n)) (s : ℤ) :
    List (ThrLine (PHPVar n)) :=
  (List.finRange (n + 1)).flatMap fun i =>
    [ ⟨A + holePosSum n j + ThrForm.singleLit (Literal.neg (i, j)), s⟩,
      ⟨A + remHoleForm n j 0 i, s - 1⟩ ]

lemma holeElimBaseExt_length (n : ℕ) (j : Fin n) (A : ThrForm (PHPVar n)) (s : ℤ) :
    (holeElimBaseExt n j A s).length = 2 * (n + 1) := by
  unfold holeElimBaseExt
  rw [List.length_flatMap]
  simp [Nat.mul_comm]

lemma holeElimBaseExt_valid (n : ℕ) (j : Fin n) (A : ThrForm (PHPVar n)) (s : ℤ)
    (ctx : List (ThrLine (PHPVar n)))
    (hstart : ⟨A + holePosSum n j, s⟩ ∈ ctx) :
    ValidExt (phpCNF n) ctx (holeElimBaseExt n j A s) := by
  unfold holeElimBaseExt
  have hgen : ∀ (ls : List (Fin (n + 1))) (c : List (ThrLine (PHPVar n))),
      ⟨A + holePosSum n j, s⟩ ∈ c →
      ValidExt (phpCNF n) c (ls.flatMap fun i =>
        [ ⟨A + holePosSum n j + ThrForm.singleLit (Literal.neg (i, j)), s⟩,
          ⟨A + remHoleForm n j 0 i, s - 1⟩ ]) := by
    intro ls
    induction ls with
    | nil => intro c _; trivial
    | cons i rest ih =>
      intro c hc
      simp only [List.flatMap_cons, List.cons_append, List.nil_append]
      refine ⟨ThrStep.weak (Literal.neg (i, j)) hc, ?_, ?_⟩
      · have hform : A + holePosSum n j + ThrForm.singleLit (Literal.neg (i, j)) =
            (A + remHoleForm n j 0 i) + ThrForm.singleLit (Literal.pos (i, j)) +
              ThrForm.singleLit (Literal.pos (i, j)).negate := by
          rw [← remHoleForm_zero_add n j i, Literal.negate_pos]
          abel
        have hmem : ⟨(A + remHoleForm n j 0 i) + ThrForm.singleLit (Literal.pos (i, j)) +
            ThrForm.singleLit (Literal.pos (i, j)).negate, s⟩ ∈
            c ++ [⟨A + holePosSum n j + ThrForm.singleLit (Literal.neg (i, j)), s⟩] := by
          rw [← hform]
          exact List.mem_append_right _ (List.mem_cons_self ..)
        exact ThrStep.sim (Literal.pos (i, j)) hmem
      · exact ih _ (List.mem_append_left _ (List.mem_append_left _ hc))
  exact hgen (List.finRange (n + 1)) ctx hstart

lemma holeElimBaseExt_mem_Q0 (n : ℕ) (j : Fin n) (A : ThrForm (PHPVar n)) (s : ℤ)
    (i : Fin (n + 1)) :
    ⟨A + remHoleForm n j 0 i, s - 1⟩ ∈ holeElimBaseExt n j A s := by
  unfold holeElimBaseExt
  rw [List.mem_flatMap]
  exact ⟨i, List.mem_finRange i, by simp⟩

lemma holeElimBaseExt_props (n : ℕ) (j : Fin n) {A : ThrForm (PHPVar n)} {s : ℤ}
    (hA1 : A.CoeffLeOne) (hAdisj : DisjointFromHole n j A) :
    ∀ L ∈ holeElimBaseExt n j A s, (L.thresh = s - 1 ∨ L.thresh = s) ∧ L.form.CoeffLeOne := by
  intro L hL
  unfold holeElimBaseExt at hL
  rw [List.mem_flatMap] at hL
  rcases hL with ⟨i, _, hmem⟩
  simp only [List.mem_cons, List.not_mem_nil, or_false] at hmem
  rcases hmem with rfl | rfl
  · refine ⟨Or.inr rfl, fun ⟨a, h⟩ => ?_⟩
    simp only [ThrForm.add_pos, ThrForm.add_neg, holePosSum_pos, holePosSum_neg,
      ThrForm.singleLit_neg_pos, ThrForm.singleLit_neg_neg]
    by_cases hh : h = j
    · subst hh
      have h0 := hAdisj a
      split_ifs <;> omega
    · have h1 := hA1 (a, h)
      have hneq : (a, h) ≠ (i, j) := fun eq => hh (Prod.mk.inj eq).2
      simp [hh, hneq]; omega
  · refine ⟨Or.inl rfl, fun ⟨a, h⟩ => ?_⟩
    simp only [ThrForm.add_pos, ThrForm.add_neg, remHoleForm_pos, remHoleForm_neg]
    by_cases hh : h = j
    · subst hh
      have h0 := hAdisj a
      split_ifs <;> omega
    · have h1 := hA1 (a, h)
      simp [hh]; omega

/-- Single inductive level `t` (`0 ≤ t < n`) of Lemma 1: eliminates `p_{t,j}` from all
`Q^{(t)}_i` (`t + 1 ≤ i ≤ n`) using `Cl`, `Sim`, `Res` (`3(n - t)` lines). -/
def holeElimStepExt (n : ℕ) (j : Fin n) (A : ThrForm (PHPVar n)) (s : ℤ)
    (t : ℕ) (ht : t < n) : List (ThrLine (PHPVar n)) :=
  let pt : Fin (n + 1) := ⟨t, by omega⟩
  (List.finRange (n - t)).flatMap fun d =>
    let pi : Fin (n + 1) := ⟨t + 1 + d.val, by omega⟩
    [ ⟨A + remHoleForm n j t pt + ThrForm.ofClause (holeClause n pt pi j), s⟩,
      ⟨A + remHoleForm n j (t + 1) pi + ThrForm.singleLit (Literal.neg (pt, j)), s - 1⟩,
      ⟨A + remHoleForm n j (t + 1) pi, s - 1⟩ ]

lemma holeElimStepExt_length (n : ℕ) (j : Fin n) (A : ThrForm (PHPVar n)) (s : ℤ)
    (t : ℕ) (ht : t < n) :
    (holeElimStepExt n j A s t ht).length = 3 * (n - t) := by
  unfold holeElimStepExt
  rw [List.length_flatMap]
  simp [Nat.mul_comm]

lemma holeElimStepExt_valid (n : ℕ) (j : Fin n) (A : ThrForm (PHPVar n)) (s : ℤ)
    (t : ℕ) (ht : t < n) (ctx : List (ThrLine (PHPVar n)))
    (hQ : ∀ i : Fin (n + 1), t ≤ i.val → ⟨A + remHoleForm n j t i, s - 1⟩ ∈ ctx) :
    ValidExt (phpCNF n) ctx (holeElimStepExt n j A s t ht) := by
  unfold holeElimStepExt
  dsimp only
  let pt : Fin (n + 1) := ⟨t, by omega⟩
  have hgen : ∀ (ds : List (Fin (n - t))) (c : List (ThrLine (PHPVar n))),
      (∀ i : Fin (n + 1), t ≤ i.val → ⟨A + remHoleForm n j t i, s - 1⟩ ∈ c) →
      ValidExt (phpCNF n) c (ds.flatMap fun d =>
        let pi : Fin (n + 1) := ⟨t + 1 + d.val, by omega⟩
        [ ⟨A + remHoleForm n j t pt + ThrForm.ofClause (holeClause n pt pi j), s⟩,
          ⟨A + remHoleForm n j (t + 1) pi + ThrForm.singleLit (Literal.neg (pt, j)), s - 1⟩,
          ⟨A + remHoleForm n j (t + 1) pi, s - 1⟩ ]) := by
    intro ds
    induction ds with
    | nil => intro c _; trivial
    | cons d rest ih =>
      intro c hc
      simp only [List.flatMap_cons, List.cons_append, List.nil_append]
      let pi : Fin (n + 1) := ⟨t + 1 + d.val, by omega⟩
      have hne : pt ≠ pi := fun eq => by
        have := congrArg Fin.val eq; dsimp [pt, pi] at this; omega
      have hpi : t + 1 ≤ pi.val := by dsimp [pi]; omega
      have hQt_mem : ⟨A + remHoleForm n j t pt, s - 1⟩ ∈ c := hc pt (by dsimp [pt]; omega)
      have hQi_mem : ⟨A + remHoleForm n j t pi, s - 1⟩ ∈ c := hc pi (by dsimp [pi]; omega)
      have hs_eq : (s - 1) + 1 = s := by omega
      refine ⟨?_, ?_, ?_, ?_⟩
      · have hcl := ThrStep.cl hQt_mem (holeClause_mem_phpCNF n hne j)
        rwa [hs_eq] at hcl
      · have hform1 : A + remHoleForm n j t pt + ThrForm.ofClause (holeClause n pt pi j) =
            (A + remHoleForm n j (t + 1) pi + ThrForm.singleLit (Literal.neg (pt, j))) +
              ThrForm.singleLit (Literal.pos (pi, j)) +
              ThrForm.singleLit (Literal.pos (pi, j)).negate := by
          rw [remHoleForm_step_self n j ht hpi, ofClause_holeClause n hne j, Literal.negate_pos]
          abel
        have hmem1 : ⟨(A + remHoleForm n j (t + 1) pi + ThrForm.singleLit (Literal.neg (pt, j))) +
            ThrForm.singleLit (Literal.pos (pi, j)) +
            ThrForm.singleLit (Literal.pos (pi, j)).negate, s⟩ ∈
            c ++ [⟨A + remHoleForm n j t pt + ThrForm.ofClause (holeClause n pt pi j), s⟩] := by
          rw [← hform1]
          exact List.mem_append_right _ (List.mem_cons_self ..)
        exact ThrStep.sim (Literal.pos (pi, j)) hmem1
      · have hpos_mem : ⟨A + remHoleForm n j (t + 1) pi + ThrForm.singleLit (Literal.pos (pt, j)), s - 1⟩ ∈
            (c ++ [⟨A + remHoleForm n j t pt + ThrForm.ofClause (holeClause n pt pi j), s⟩]) ++
              [⟨A + remHoleForm n j (t + 1) pi + ThrForm.singleLit (Literal.neg (pt, j)), s - 1⟩] := by
          have hform2 : A + remHoleForm n j (t + 1) pi + ThrForm.singleLit (Literal.pos (pt, j)) =
              A + remHoleForm n j t pi := by
            rw [remHoleForm_step_other n j ht hpi, add_assoc]
          rw [hform2]
          exact List.mem_append_left _ (List.mem_append_left _ hQi_mem)
        have hneg_mem : ⟨A + remHoleForm n j (t + 1) pi + ThrForm.singleLit (Literal.neg (pt, j)), s - 1⟩ ∈
            (c ++ [⟨A + remHoleForm n j t pt + ThrForm.ofClause (holeClause n pt pi j), s⟩]) ++
              [⟨A + remHoleForm n j (t + 1) pi + ThrForm.singleLit (Literal.neg (pt, j)), s - 1⟩] :=
          List.mem_append_right _ (List.mem_cons_self ..)
        exact ThrStep.res (pt, j) hpos_mem hneg_mem
      · exact ih _ fun i hi =>
          List.mem_append_left _ (List.mem_append_left _ (List.mem_append_left _ (hc i hi)))
  exact hgen (List.finRange (n - t)) ctx hQ

lemma holeElimStepExt_mem_Q (n : ℕ) (j : Fin n) (A : ThrForm (PHPVar n)) (s : ℤ)
    (t : ℕ) (ht : t < n) (i : Fin (n + 1)) (hi : t + 1 ≤ i.val) :
    ⟨A + remHoleForm n j (t + 1) i, s - 1⟩ ∈ holeElimStepExt n j A s t ht := by
  unfold holeElimStepExt
  dsimp only
  rw [List.mem_flatMap]
  refine ⟨⟨i.val - (t + 1), by have := i.isLt; omega⟩, List.mem_finRange _, ?_⟩
  have hpi : (⟨t + 1 + (i.val - (t + 1)), by have := i.isLt; omega⟩ : Fin (n + 1)) = i :=
    Fin.ext (by dsimp; omega)
  simp [hpi]

lemma holeElimStepExt_props (n : ℕ) (j : Fin n) {A : ThrForm (PHPVar n)} {s : ℤ}
    (t : ℕ) (ht : t < n) (hA1 : A.CoeffLeOne) (hAdisj : DisjointFromHole n j A) :
    ∀ L ∈ holeElimStepExt n j A s t ht,
      (L.thresh = s - 1 ∨ L.thresh = s) ∧ L.form.CoeffLeOne := by
  intro L hL
  unfold holeElimStepExt at hL
  dsimp only at hL
  rw [List.mem_flatMap] at hL
  rcases hL with ⟨d, _, hmem⟩
  let pt : Fin (n + 1) := ⟨t, by omega⟩
  let pi : Fin (n + 1) := ⟨t + 1 + d.val, by omega⟩
  have hne : pt ≠ pi := fun eq => by
    have := congrArg Fin.val eq; dsimp [pt, pi] at this; omega
  simp only [List.mem_cons, List.not_mem_nil, or_false] at hmem
  rcases hmem with rfl | rfl | rfl
  · refine ⟨Or.inr rfl, fun ⟨a, h⟩ => ?_⟩
    rw [ofClause_holeClause n hne j]
    simp only [ThrForm.add_pos, ThrForm.add_neg, remHoleForm_pos, remHoleForm_neg,
      ThrForm.singleLit_neg_pos, ThrForm.singleLit_neg_neg]
    by_cases hh : h = j
    · subst hh
      have h0 := hAdisj a
      by_cases hapt : a = pt
      · subst hapt
        have hneq : (pt, h) ≠ (pi, h) := fun eq => hne (Prod.mk.inj eq).1
        rw [h0.1, h0.2]
        simp only [hneq, ↓reduceIte]
        split_ifs <;> omega
      · have hneq1 : (a, h) ≠ (pt, h) := fun eq => hapt (Prod.mk.inj eq).1
        split_ifs <;> omega
    · have h1 := hA1 (a, h)
      have hneq1 : (a, h) ≠ (pt, j) := fun eq => hh (Prod.mk.inj eq).2
      have hneq2 : (a, h) ≠ (pi, j) := fun eq => hh (Prod.mk.inj eq).2
      simp [hh, hneq1, hneq2]; omega
  · refine ⟨Or.inl rfl, fun ⟨a, h⟩ => ?_⟩
    simp only [ThrForm.add_pos, ThrForm.add_neg, remHoleForm_pos, remHoleForm_neg,
      ThrForm.singleLit_neg_pos, ThrForm.singleLit_neg_neg]
    by_cases hh : h = j
    · subst hh
      have h0 := hAdisj a
      split_ifs <;> omega
    · have h1 := hA1 (a, h)
      simp [hh]; omega
  · refine ⟨Or.inl rfl, fun ⟨a, h⟩ => ?_⟩
    simp only [ThrForm.add_pos, ThrForm.add_neg, remHoleForm_pos, remHoleForm_neg]
    by_cases hh : h = j
    · subst hh
      have h0 := hAdisj a
      split_ifs <;> omega
    · have h1 := hA1 (a, h)
      simp [hh]; omega

/-- Concatenation of inductive levels `0, ..., k - 1` of Lemma 1. -/
def holeElimIndExt (n : ℕ) (j : Fin n) (A : ThrForm (PHPVar n)) (s : ℤ) :
    (k : ℕ) → k ≤ n → List (ThrLine (PHPVar n))
  | 0, _ => []
  | k + 1, hk =>
    holeElimIndExt n j A s k (by omega) ++ holeElimStepExt n j A s k (by omega)

lemma holeElimIndExt_length_two_mul (n : ℕ) (j : Fin n) (A : ThrForm (PHPVar n)) (s : ℤ)
    (k : ℕ) (hk : k ≤ n) :
    2 * (holeElimIndExt n j A s k hk).length = 3 * k * (2 * n + 1 - k) := by
  induction k with
  | zero => simp [holeElimIndExt]
  | succ k ih =>
    simp only [holeElimIndExt, List.length_append, holeElimStepExt_length]
    have hih := ih (by omega)
    have hsub1 : 2 * n + 1 - k = (2 * n + 1 - (k + 1)) + 1 := by omega
    have hsub2 : 2 * (3 * (n - k)) = 6 * n - 6 * k := by omega
    zify [hk, show k ≤ 2 * n + 1 by omega, show k + 1 ≤ 2 * n + 1 by omega,
          show k ≤ n by omega] at hih ⊢
    linarith

/-- Full Lemma 1 extension eliminating hole `j` from `A + ∑_i p_{i,j} ≥ s` to `A ≥ s - 1`. -/
def holeElimExt (n : ℕ) (j : Fin n) (A : ThrForm (PHPVar n)) (s : ℤ) :
    List (ThrLine (PHPVar n)) :=
  holeElimBaseExt n j A s ++ holeElimIndExt n j A s n le_rfl

/-- **Lemma 1 (Threshold-Preserving Hole Elimination, `PROOF.md` L24–43):**
From `A + ∑_{i=1}^{n+1} p_{i,j} ≥ s`, `ThrRes` derives `A ≥ s - 1` in `(n + 1)(3n + 4)/2`
additional lines, with every intermediate threshold in `{s - 1, s}` and all literal coefficients
in `{0, 1}` whenever `A` has coefficients in `{0, 1}` and is disjoint from hole `j`. -/
theorem lemma1_hole_elimination (n : ℕ) (j : Fin n) (A : ThrForm (PHPVar n)) (s : ℤ)
    (ctx : List (ThrLine (PHPVar n)))
    (hstart : ⟨A + holePosSum n j, s⟩ ∈ ctx)
    (hA1 : A.CoeffLeOne) (hAdisj : DisjointFromHole n j A) :
    ValidExt (phpCNF n) ctx (holeElimExt n j A s) ∧
    ⟨A, s - 1⟩ ∈ holeElimExt n j A s ∧
    2 * (holeElimExt n j A s).length = (n + 1) * (3 * n + 4) ∧
    (∀ L ∈ holeElimExt n j A s, (L.thresh = s - 1 ∨ L.thresh = s) ∧ L.form.CoeffLeOne) := by
  have hbase_valid := holeElimBaseExt_valid n j A s ctx hstart
  have hind : ∀ (k : ℕ) (hk : k ≤ n),
      ValidExt (phpCNF n) (ctx ++ holeElimBaseExt n j A s) (holeElimIndExt n j A s k hk) ∧
      (∀ i : Fin (n + 1), k ≤ i.val →
        ⟨A + remHoleForm n j k i, s - 1⟩ ∈
          holeElimBaseExt n j A s ++ holeElimIndExt n j A s k hk) ∧
      (∀ L ∈ holeElimIndExt n j A s k hk, (L.thresh = s - 1 ∨ L.thresh = s) ∧ L.form.CoeffLeOne) := by
    intro k
    induction k with
    | zero =>
      intro _
      refine ⟨ValidExt.nil _, ?_, by simp [holeElimIndExt]⟩
      intro i _
      exact List.mem_append_left _ (holeElimBaseExt_mem_Q0 n j A s i)
    | succ k ih =>
      intro hk
      rcases ih (by omega) with ⟨hval_k, hQ_k, hprops_k⟩
      have hstep_val : ValidExt (phpCNF n)
          ((ctx ++ holeElimBaseExt n j A s) ++ holeElimIndExt n j A s k (by omega))
          (holeElimStepExt n j A s k (by omega)) := by
        apply holeElimStepExt_valid
        intro i hi
        have hmem := hQ_k i hi
        rw [List.append_assoc]
        exact List.mem_append_right _ hmem
      refine ⟨ValidExt.append hval_k hstep_val, ?_, ?_⟩
      · intro i hi
        simp only [holeElimIndExt, ← List.append_assoc]
        exact List.mem_append_right _ (holeElimStepExt_mem_Q n j A s k (by omega) i hi)
      · intro L hL
        simp only [holeElimIndExt, List.mem_append] at hL
        rcases hL with h1 | h2
        · exact hprops_k L h1
        · exact holeElimStepExt_props n j k (by omega) hA1 hAdisj L h2
  rcases hind n le_rfl with ⟨hind_val, hind_Q, hind_props⟩
  refine ⟨ValidExt.append hbase_valid hind_val, ?_, ?_, ?_⟩
  · have hlast := hind_Q ⟨n, by omega⟩ le_rfl
    rw [remHoleForm_last, add_zero] at hlast
    exact hlast
  · simp only [holeElimExt, List.length_append, holeElimBaseExt_length]
    have h2 := holeElimIndExt_length_two_mul n j A s n le_rfl
    have hsub : 2 * n + 1 - n = n + 1 := by omega
    rw [hsub] at h2
    linarith
  · intro L hL
    simp only [holeElimExt, List.mem_append] at hL
    rcases hL with h1 | h2
    · exact holeElimBaseExt_props n j hA1 hAdisj L h1
    · exact hind_props L h2

/-- Sum of positive literals for the first `r` pigeons across all `n` holes. -/
def pigeonPrefixForm (n r : ℕ) : ThrForm (PHPVar n) :=
  ∑ i ∈ Finset.univ.filter (fun i : Fin (n + 1) => i.val < r),
    ThrForm.ofClause (pigeonClause n i)

/-- Sum of positive literals for all pigeons across remaining holes `j ≥ h`. -/
def tailForm (n h : ℕ) : ThrForm (PHPVar n) :=
  ∑ j ∈ Finset.univ.filter (fun j : Fin n => h ≤ j.val), holePosSum n j

lemma pigeonPrefixForm_zero (n : ℕ) : pigeonPrefixForm n 0 = 0 := by
  simp [pigeonPrefixForm]

lemma pigeonPrefixForm_succ (n r : ℕ) (hr : r < n + 1) :
    pigeonPrefixForm n (r + 1) =
      pigeonPrefixForm n r + ThrForm.ofClause (pigeonClause n ⟨r, hr⟩) := by
  unfold pigeonPrefixForm
  have hfilt : Finset.univ.filter (fun i : Fin (n + 1) => i.val < r + 1) =
      insert (⟨r, hr⟩ : Fin (n + 1)) (Finset.univ.filter (fun i : Fin (n + 1) => i.val < r)) := by
    ext i; simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_insert]
    constructor
    · intro h
      by_cases heq : i.val = r
      · left; exact Fin.ext heq
      · right; omega
    · rintro (rfl | h)
      · dsimp; omega
      · omega
  rw [hfilt, Finset.sum_insert, add_comm]
  simp

lemma pigeonPrefixForm_full_eq_tailForm_zero (n : ℕ) :
    pigeonPrefixForm n (n + 1) = tailForm n 0 := by
  unfold pigeonPrefixForm tailForm holePosSum
  have h1 : Finset.univ.filter (fun i : Fin (n + 1) => i.val < n + 1) = Finset.univ := by
    ext i; simp only [Finset.mem_filter, Finset.mem_univ, true_and, iff_true]; exact i.isLt
  have h2 : Finset.univ.filter (fun j : Fin n => 0 ≤ j.val) = Finset.univ := by
    ext j; simp
  rw [h1, h2]
  simp only [ofClause_pigeonClause]
  exact Finset.sum_comm

lemma pigeonPrefixForm_coeffLeOne (n r : ℕ) : (pigeonPrefixForm n r).CoeffLeOne := by
  intro ⟨a, h⟩
  unfold pigeonPrefixForm
  rw [ThrForm.sum_pos, ThrForm.sum_neg]
  simp only [ofClause_pigeonClause, ThrForm.sum_pos, ThrForm.sum_neg,
    ThrForm.singleLit_pos_pos, ThrForm.singleLit_pos_neg, Finset.sum_const_zero]
  by_cases ha : a.val < r
  · rw [Finset.sum_eq_single a]
    · rw [Finset.sum_eq_single h]
      · simp
      · intro j _ hj
        have hne : (a, h) ≠ (a, j) := fun eq => hj (Prod.mk.inj eq).2.symm
        simp [hne]
      · intro hh; exact (hh (Finset.mem_univ h)).elim
    · intro i _ hi
      refine Finset.sum_eq_zero fun j _ => ?_
      have hne : (a, h) ≠ (i, j) := fun eq => hi (Prod.mk.inj eq).1.symm
      simp [hne]
    · intro hnot
      exact (hnot (Finset.mem_filter.mpr ⟨Finset.mem_univ a, ha⟩)).elim
  · have hzero : ∑ i ∈ Finset.univ.filter (fun i : Fin (n + 1) => i.val < r),
        ∑ j : Fin n, (if (a, h) = (i, j) then 1 else 0) = 0 := by
      refine Finset.sum_eq_zero fun i hi => Finset.sum_eq_zero fun j _ => ?_
      have hi' : i.val < r := (Finset.mem_filter.mp hi).2
      have hne : (a, h) ≠ (i, j) := fun eq => ha (by rw [(Prod.mk.inj eq).1]; exact hi')
      simp [hne]
    omega

lemma tailForm_pos (n h : ℕ) (v : PHPVar n) :
    (tailForm n h).pos v = if h ≤ v.2.val then 1 else 0 := by
  rcases v with ⟨a, j⟩
  unfold tailForm
  rw [ThrForm.sum_pos]
  by_cases hj : h ≤ j.val
  · simp only [hj, ↓reduceIte]
    rw [Finset.sum_eq_single j]
    · simp [holePosSum_pos]
    · intro j' _ hne
      simp [holePosSum_pos, hne.symm]
    · intro hnot
      exact (hnot (Finset.mem_filter.mpr ⟨Finset.mem_univ j, hj⟩)).elim
  · simp only [hj, ↓reduceIte]
    refine Finset.sum_eq_zero fun j' hj' => ?_
    have hlt : h ≤ j'.val := (Finset.mem_filter.mp hj').2
    have hne : j ≠ j' := fun eq => hj (by rw [eq]; exact hlt)
    simp [holePosSum_pos, hne]

lemma tailForm_neg (n h : ℕ) (v : PHPVar n) : (tailForm n h).neg v = 0 := by
  unfold tailForm
  rw [ThrForm.sum_neg]
  simp [holePosSum_neg]

lemma tailForm_coeffLeOne (n h : ℕ) : (tailForm n h).CoeffLeOne := by
  intro v
  rw [tailForm_pos, tailForm_neg]
  split_ifs <;> omega

lemma tailForm_disjoint (n h : ℕ) (hh : h < n) :
    DisjointFromHole n ⟨h, hh⟩ (tailForm n (h + 1)) := by
  intro i
  rw [tailForm_pos, tailForm_neg]
  have hnot : ¬ (h + 1 ≤ (⟨h, hh⟩ : Fin n).val) := by dsimp; omega
  simp [hnot]

lemma tailForm_split (n h : ℕ) (hh : h < n) :
    tailForm n h = tailForm n (h + 1) + holePosSum n ⟨h, hh⟩ := by
  ext ⟨a, j⟩
  · simp only [ThrForm.add_pos, tailForm_pos, holePosSum_pos]
    by_cases heq : j = ⟨h, hh⟩
    · subst heq; simp
    · have hne : j.val ≠ h := fun e => heq (Fin.ext e)
      have hiff : h ≤ j.val ↔ h + 1 ≤ j.val := by omega
      simp [heq, hiff]
  · simp [tailForm_neg, holePosSum_neg]

lemma tailForm_end (n : ℕ) : tailForm n n = 0 := by
  ext ⟨a, j⟩
  · rw [tailForm_pos, ThrForm.zero_pos]
    have hnot : ¬ n ≤ j.val := not_le.mpr j.isLt
    simp [hnot]
  · simp [tailForm_neg]

/-- Phase 1 extension: introduce the first `r` pigeon clauses (`r` lines). -/
def pigeonIntroExt (n : ℕ) : (r : ℕ) → r ≤ n + 1 → List (ThrLine (PHPVar n))
  | 0, _ => []
  | r + 1, hr =>
    pigeonIntroExt n r (by omega) ++ [⟨pigeonPrefixForm n (r + 1), (r + 1 : ℤ)⟩]

lemma pigeonIntroExt_length (n r : ℕ) (hr : r ≤ n + 1) :
    (pigeonIntroExt n r hr).length = r := by
  induction r with
  | zero => rfl
  | succ r ih => simp [pigeonIntroExt, ih (by omega)]

lemma pigeonIntroExt_spec (n : ℕ) :
    ∀ (r : ℕ) (hr : r ≤ n + 1),
      ValidExt (phpCNF n) [ThrLine.zero] (pigeonIntroExt n r hr) ∧
      ⟨pigeonPrefixForm n r, (r : ℤ)⟩ ∈ ThrLine.zero :: pigeonIntroExt n r hr ∧
      (∀ L ∈ pigeonIntroExt n r hr, 0 ≤ L.thresh ∧ L.thresh ≤ (r : ℤ) ∧ L.form.CoeffLeOne) := by
  intro r
  induction r with
  | zero =>
    intro _
    refine ⟨ValidExt.nil _, ?_, by simp [pigeonIntroExt]⟩
    have h0 : (⟨pigeonPrefixForm n 0, (0 : ℤ)⟩ : ThrLine (PHPVar n)) = ThrLine.zero := by
      ext v <;> simp [pigeonPrefixForm_zero, ThrLine.zero]
    simp only [Nat.cast_zero]
    rw [h0]
    exact List.mem_cons_self ..
  | succ r ih =>
    intro hr
    rcases ih (by omega) with ⟨hval, hmem, hprops⟩
    have hstep : ThrStep (phpCNF n) ([ThrLine.zero] ++ pigeonIntroExt n r (by omega))
        ⟨pigeonPrefixForm n (r + 1), (r + 1 : ℤ)⟩ := by
      have hcl := ThrStep.cl (ctx := [ThrLine.zero] ++ pigeonIntroExt n r (by omega))
        (by simpa using hmem) (pigeonClause_mem_phpCNF n ⟨r, by omega⟩)
      rw [← pigeonPrefixForm_succ n r (by omega)] at hcl
      simpa using hcl
    refine ⟨ValidExt.append hval (ValidExt.single hstep), ?_, ?_⟩
    · simp [pigeonIntroExt]
    · intro L hL
      simp only [pigeonIntroExt, List.mem_append, List.mem_singleton] at hL
      rcases hL with h1 | rfl
      · rcases hprops L h1 with ⟨hge, hle, hc⟩
        exact ⟨hge, by omega, hc⟩
      · exact ⟨by positivity, le_rfl, pigeonPrefixForm_coeffLeOne n (r + 1)⟩

/-- Phase 2 extension: sequentially eliminate holes `0, ..., k - 1` using Lemma 1. -/
def allHolesElimExt (n : ℕ) : (k : ℕ) → k ≤ n → List (ThrLine (PHPVar n))
  | 0, _ => []
  | k + 1, hk =>
    allHolesElimExt n k (by omega) ++
      holeElimExt n ⟨k, by omega⟩ (tailForm n (k + 1)) ((n + 1 - k : ℕ) : ℤ)

lemma allHolesElimExt_length_two_mul (n k : ℕ) (hk : k ≤ n) :
    2 * (allHolesElimExt n k hk).length = k * ((n + 1) * (3 * n + 4)) := by
  induction k with
  | zero => simp [allHolesElimExt]
  | succ k ih =>
    simp only [allHolesElimExt, List.length_append]
    have hih := ih (by omega)
    have hstep := (lemma1_hole_elimination n ⟨k, by omega⟩ (tailForm n (k + 1))
      ((n + 1 - k : ℕ) : ℤ) [⟨tailForm n (k + 1) + holePosSum n ⟨k, by omega⟩, _⟩]
      (List.mem_cons_self ..) (tailForm_coeffLeOne n (k + 1))
      (tailForm_disjoint n k (by omega))).2.2.1
    linarith

/-- Explicit constructive `ThrRes` refutation of `PHP^{n+1}_n` for every `n ≥ 2`
(`PROOF.md` Part 1). -/
def phpUpperRefutation (n : ℕ) : ThrProof (phpCNF n) :=
  let ext1 := pigeonIntroExt n (n + 1) le_rfl
  let ext2 := allHolesElimExt n n le_rfl
  have h1 := pigeonIntroExt_spec n (n + 1) le_rfl
  have htail0 : ⟨tailForm n 0, ((n + 1 : ℕ) : ℤ)⟩ ∈ [ThrLine.zero] ++ ext1 := by
    rw [← pigeonPrefixForm_full_eq_tailForm_zero]
    simpa [ext1] using h1.2.1
  have h2 : ∀ (k : ℕ) (hk : k ≤ n),
      ValidExt (phpCNF n) ([ThrLine.zero] ++ ext1) (allHolesElimExt n k hk) ∧
      ⟨tailForm n k, ((n + 1 - k : ℕ) : ℤ)⟩ ∈ ([ThrLine.zero] ++ ext1) ++ allHolesElimExt n k hk := by
    intro k
    induction k with
    | zero =>
      intro _
      exact ⟨ValidExt.nil _, by simpa [allHolesElimExt] using htail0⟩
    | succ k ih =>
      intro hk
      rcases ih (by omega) with ⟨hval_k, hmem_k⟩
      have hstart : ⟨tailForm n (k + 1) + holePosSum n ⟨k, by omega⟩,
          ((n + 1 - k : ℕ) : ℤ)⟩ ∈ ([ThrLine.zero] ++ ext1) ++ allHolesElimExt n k (by omega) := by
        rwa [← tailForm_split n k (by omega)]
      have hlem := lemma1_hole_elimination n ⟨k, by omega⟩ (tailForm n (k + 1))
        ((n + 1 - k : ℕ) : ℤ) _ hstart (tailForm_coeffLeOne n (k + 1))
        (tailForm_disjoint n k (by omega))
      refine ⟨ValidExt.append hval_k hlem.1, ?_⟩
      have hs_eq : ((n + 1 - k : ℕ) : ℤ) - 1 = ((n + 1 - (k + 1) : ℕ) : ℤ) := by omega
      have hmem_new : ⟨tailForm n (k + 1), ((n + 1 - (k + 1) : ℕ) : ℤ)⟩ ∈
          holeElimExt n ⟨k, by omega⟩ (tailForm n (k + 1)) ((n + 1 - k : ℕ) : ℤ) := by
        rw [← hs_eq]; exact hlem.2.1
      simp only [allHolesElimExt, ← List.append_assoc]
      exact List.mem_append_right _ hmem_new
  (ThrProof.base (phpCNF n)).appendExt (ext1 ++ ext2) (ValidExt.append h1.1 (h2 n le_rfl).1)

/-- **Main Theorem — Part 1 (`PROOF.md` Theorem Part 1; sharpening `arXiv:2611.24548v1`
Proposition 5.4(1) from `2n + 1` to `n + 1`):**
For every `n ≥ 2`, `PHP^{n+1}_n` has an explicit `ThrRes` refutation `π` with:
- exact line count `2 * π.lines.length = 3 * n^3 + 7 * n^2 + 6 * n + 4`
  (equivalently `π.lines.length = (3 * n^3 + 7 * n^2 + 6 * n + 4) / 2`),
- exact degree of falsity `π.df = n + 1`,
- all literal coefficients in `{0, 1}`, and
- polynomial unary size `π.unarySize ≤ π.lines.length * (2 * n^2 + 3 * n + 2)` (`O(n^5)`). -/
theorem hirsch_php_thrres_upper_bound (n : ℕ) (hn : 2 ≤ n) :
    ∃ π : ThrProof (phpCNF n),
      π.IsRefutation ∧
      2 * π.lines.length = 3 * n ^ 3 + 7 * n ^ 2 + 6 * n + 4 ∧
      π.lines.length = (3 * n ^ 3 + 7 * n ^ 2 + 6 * n + 4) / 2 ∧
      π.df = (n + 1 : ℤ) ∧
      π.AllCoeffsZeroOne ∧
      π.unarySize ≤ π.lines.length * (2 * n ^ 2 + 3 * n + 2) := by
  let π := phpUpperRefutation n
  have hlines_eq : π.lines = [ThrLine.zero] ++ (pigeonIntroExt n (n + 1) le_rfl ++
      allHolesElimExt n n le_rfl) := rfl
  have h1 := pigeonIntroExt_spec n (n + 1) le_rfl
  have h2_props : ∀ (k : ℕ) (hk : k ≤ n),
      ∀ L ∈ allHolesElimExt n k hk,
        0 ≤ L.thresh ∧ L.thresh ≤ (n + 1 : ℤ) ∧ L.form.CoeffLeOne := by
    intro k
    induction k with
    | zero => intro _ L hL; simp [allHolesElimExt] at hL
    | succ k ih =>
      intro hk L hL
      simp only [allHolesElimExt, List.mem_append] at hL
      rcases hL with hprev | hcur
      · exact ih (by omega) L hprev
      · have hlem := (lemma1_hole_elimination n ⟨k, by omega⟩ (tailForm n (k + 1))
          ((n + 1 - k : ℕ) : ℤ) [⟨tailForm n (k + 1) + holePosSum n ⟨k, by omega⟩, _⟩]
          (List.mem_cons_self ..) (tailForm_coeffLeOne n (k + 1))
          (tailForm_disjoint n k (by omega))).2.2.2 L hcur
        rcases hlem with ⟨hth, hc⟩
        refine ⟨?_, ?_, hc⟩ <;> rcases hth with h | h <;> omega
  have href : π.IsRefutation := by
    unfold ThrProof.IsRefutation
    rw [hlines_eq, ← List.append_assoc]
    have hlast_step : ⟨tailForm n n, ((n + 1 - n : ℕ) : ℤ)⟩ ∈
        holeElimExt n ⟨n - 1, by omega⟩ (tailForm n n) ((n + 1 - (n - 1) : ℕ) : ℤ) := by
      have hdisj : DisjointFromHole n ⟨n - 1, by omega⟩ (tailForm n n) := by
        simpa [show n - 1 + 1 = n by omega] using tailForm_disjoint n (n - 1) (by omega)
      have hlem := (lemma1_hole_elimination n ⟨n - 1, by omega⟩ (tailForm n n)
        ((n + 1 - (n - 1) : ℕ) : ℤ) [⟨tailForm n n + holePosSum n ⟨n - 1, by omega⟩, _⟩]
        (List.mem_cons_self ..) (tailForm_coeffLeOne n n) hdisj).2.1
      have hs : ((n + 1 - (n - 1) : ℕ) : ℤ) - 1 = ((n + 1 - n : ℕ) : ℤ) := by omega
      rwa [hs] at hlem
    have hbot_eq : (⟨tailForm n n, ((n + 1 - n : ℕ) : ℤ)⟩ : ThrLine (PHPVar n)) = ThrLine.bot := by
      ext v
      · simp [tailForm_end, ThrLine.bot]
      · simp [tailForm_end, ThrLine.bot]
      · simp [ThrLine.bot]
    rw [hbot_eq] at hlast_step
    have hsub : ∀ x ∈ holeElimExt n ⟨n - 1, by omega⟩ (tailForm n n)
        ((n + 1 - (n - 1) : ℕ) : ℤ), x ∈ allHolesElimExt n n le_rfl := by
      intro x hx
      have hn_eq : (n - 1) + 1 = n := by omega
      have hrec : allHolesElimExt n n le_rfl =
          allHolesElimExt n (n - 1) (by omega) ++
            holeElimExt n ⟨n - 1, by omega⟩ (tailForm n n) ((n + 1 - (n - 1) : ℕ) : ℤ) := by
        cases n with
        | zero => omega
        | succ m => rfl
      rw [hrec]
      exact List.mem_append_right _ hx
    exact List.mem_append_right _ (hsub _ hlast_step)
  have h2len : 2 * π.lines.length = 3 * n ^ 3 + 7 * n ^ 2 + 6 * n + 4 := by
    rw [hlines_eq, List.length_append, List.length_append]
    simp only [List.length_singleton, pigeonIntroExt_length]
    have hholes := allHolesElimExt_length_two_mul n n le_rfl
    linarith [hholes]
  have hlen_div : π.lines.length = (3 * n ^ 3 + 7 * n ^ 2 + 6 * n + 4) / 2 := by omega
  have hall_bounds : ∀ L ∈ π.lines, 0 ≤ L.thresh ∧ L.thresh ≤ (n + 1 : ℤ) ∧ L.form.CoeffLeOne := by
    intro L hL
    rw [hlines_eq] at hL
    simp only [List.mem_append, List.mem_singleton] at hL
    rcases hL with rfl | h1L | h2L
    · exact ⟨le_rfl, by dsimp [ThrLine.zero]; omega, ThrForm.coeffLeOne_zero⟩
    · exact h1.2.2 L h1L
    · exact h2_props n le_rfl L h2L
  have hdf : π.df = (n + 1 : ℤ) := by
    apply π.df_eq_of_bounds (by omega) (fun L hL => (hall_bounds L hL).2.1)
    refine ⟨⟨pigeonPrefixForm n (n + 1), ((n + 1 : ℕ) : ℤ)⟩, ?_, by simp⟩
    rw [hlines_eq]
    have hm := h1.2.1
    simp only [List.mem_cons] at hm
    rcases hm with h0 | h1m
    · exact List.mem_append_left _ (List.mem_singleton.mpr h0)
    · exact List.mem_append_right _ (List.mem_append_left _ h1m)
  have hcoeff : π.AllCoeffsZeroOne := fun L hL => (hall_bounds L hL).2.2
  have hunary : π.unarySize ≤ π.lines.length * (2 * n ^ 2 + 3 * n + 2) := by
    unfold ThrProof.unarySize
    have hline_bound : ∀ L ∈ π.lines, L.unarySize ≤ 2 * n ^ 2 + 3 * n + 2 := by
      intro L hL
      rcases hall_bounds L hL with ⟨hge, hle, hc⟩
      have hw : L.form.totalWeight ≤ 2 * Fintype.card (PHPVar n) :=
        ThrForm.totalWeight_le_of_coeffLeOne hc
      have hcard : Fintype.card (PHPVar n) = (n + 1) * n := by
        simp [PHPVar]
      have hnat : L.thresh.natAbs ≤ n + 1 := by omega
      unfold ThrLine.unarySize
      rw [hcard] at hw
      nlinarith
    have hsum_le : ∀ (ls : List (ThrLine (PHPVar n))) (B : ℕ),
        (∀ L ∈ ls, L.unarySize ≤ B) → (ls.map ThrLine.unarySize).sum ≤ ls.length * B := by
      intro ls B hB
      induction ls with
      | nil => simp
      | cons a t ih =>
        simp only [List.map_cons, List.sum_cons, List.length_cons, Nat.succ_mul]
        have ha := hB a (List.mem_cons_self ..)
        have ht := ih (fun L hL => hB L (List.mem_cons_of_mem a hL))
        omega
    exact hsum_le π.lines _ hline_bound
  exact ⟨π, href, h2len, hlen_div, hdf, hcoeff, hunary⟩

/-! ## Section 5: Part 2 Structural Core — Lemma 2 (Restriction under Partial Matchings) -/

/-- Positive literal support `S⁺(L) = { (i, j) : a_{i,j} ≥ 1 }` (`PROOF.md` L60). -/
def posSupport {n : ℕ} (f : ThrForm (PHPVar n)) : Finset (PHPVar n) :=
  Finset.univ.filter (fun v => 1 ≤ f.pos v)

/-- Negated-literal hole set `H⁻(L) = { j : ∃ i, b_{i,j} ≥ 1 }` (`PROOF.md` L60). -/
def negHoles {n : ℕ} (f : ThrForm (PHPVar n)) : Finset (Fin n) :=
  Finset.univ.filter (fun j => ∃ i : Fin (n + 1), 1 ≤ f.neg (i, j))

@[simp] lemma mem_posSupport {n : ℕ} {f : ThrForm (PHPVar n)} {v : PHPVar n} :
    v ∈ posSupport f ↔ 1 ≤ f.pos v := by
  simp [posSupport]

@[simp] lemma mem_negHoles {n : ℕ} {f : ThrForm (PHPVar n)} {j : Fin n} :
    j ∈ negHoles f ↔ ∃ i : Fin (n + 1), 1 ≤ f.neg (i, j) := by
  simp [negHoles]

lemma posSupport_mono {n : ℕ} {f g : ThrForm (PHPVar n)} (h : f.Le g) :
    posSupport f ⊆ posSupport g := by
  intro v hv
  rw [mem_posSupport] at hv ⊢
  exact le_trans hv (h v).1

lemma negHoles_mono {n : ℕ} {f g : ThrForm (PHPVar n)} (h : f.Le g) :
    negHoles f ⊆ negHoles g := by
  intro j hj
  rw [mem_negHoles] at hj ⊢
  rcases hj with ⟨i, hi⟩
  exact ⟨i, le_trans hi (h (i, j)).2⟩

lemma card_posSupport_add_singleLit_le {n : ℕ} (f : ThrForm (PHPVar n)) (l : Literal (PHPVar n)) :
    (posSupport (f + ThrForm.singleLit l)).card ≤ (posSupport f).card + 1 := by
  cases l with
  | pos v =>
    have hsub : posSupport (f + ThrForm.singleLit (Literal.pos v)) ⊆ insert v (posSupport f) := by
      intro u hu
      rw [mem_posSupport] at hu
      simp only [ThrForm.add_pos, ThrForm.singleLit_pos_pos] at hu
      by_cases huv : u = v
      · subst huv; exact Finset.mem_insert_self ..
      · simp only [huv, ↓reduceIte, add_zero] at hu
        exact Finset.mem_insert_of_mem (mem_posSupport.mpr hu)
    exact le_trans (Finset.card_le_card hsub) (Finset.card_insert_le v (posSupport f))
  | neg v =>
    have heq : posSupport (f + ThrForm.singleLit (Literal.neg v)) = posSupport f := by
      ext u; simp
    rw [heq]; omega

lemma card_negHoles_add_singleLit_le {n : ℕ} (f : ThrForm (PHPVar n)) (l : Literal (PHPVar n)) :
    (negHoles (f + ThrForm.singleLit l)).card ≤ (negHoles f).card + 1 := by
  cases l with
  | pos v =>
    have heq : negHoles (f + ThrForm.singleLit (Literal.pos v)) = negHoles f := by
      ext j; simp
    rw [heq]; omega
  | neg v =>
    have hsub : negHoles (f + ThrForm.singleLit (Literal.neg v)) ⊆ insert v.2 (negHoles f) := by
      intro j hj
      rw [mem_negHoles] at hj
      rcases hj with ⟨i, hi⟩
      simp only [ThrForm.add_neg, ThrForm.singleLit_neg_neg] at hi
      by_cases hjv : j = v.2
      · subst hjv; exact Finset.mem_insert_self ..
      · have hne : (i, j) ≠ v := fun eq => hjv (by rw [← eq])
        simp only [hne, ↓reduceIte, add_zero] at hi
        exact Finset.mem_insert_of_mem (mem_negHoles.mpr ⟨i, hi⟩)
    exact le_trans (Finset.card_le_card hsub) (Finset.card_insert_le v.2 (negHoles f))

/-- 3-step threshold-drop gadget (`PROOF.md` L71): from `g ≥ u`, applying `Weak(z)`, `Weak(¬z)`,
and `Sim(z)` derives `g ≥ u - 1` while adding at most `1` to `|S⁺|` and `|H⁻|`. -/
def dropOneExt {V : Type*} [DecidableEq V] (z : V) (L : ThrLine V) : List (ThrLine V) :=
  [ ⟨L.form + ThrForm.singleLit (Literal.pos z), L.thresh⟩,
    ⟨L.form + ThrForm.singleLit (Literal.pos z) + ThrForm.singleLit (Literal.neg z), L.thresh⟩,
    ⟨L.form, L.thresh - 1⟩ ]

lemma dropOneExt_valid {V : Type*} [DecidableEq V] (F : Set (Clause V)) (z : V)
    (ctx : List (ThrLine V)) {L : ThrLine V} (hL : L ∈ ctx) :
    ValidExt F ctx (dropOneExt z L) := by
  unfold dropOneExt
  refine ⟨ThrStep.weak (Literal.pos z) hL, ?_, ?_, trivial⟩
  · exact ThrStep.weak (Literal.neg z) (List.mem_append_right _ (List.mem_cons_self ..))
  · exact ThrStep.sim (Literal.pos z) (List.mem_append_right _ (List.mem_cons_self ..))

lemma dropOneExt_props {n : ℕ} (z : PHPVar n) (L : ThrLine (PHPVar n)) :
    ⟨L.form, L.thresh - 1⟩ ∈ dropOneExt z L ∧
    ∀ M ∈ dropOneExt z L,
      (posSupport M.form).card ≤ (posSupport L.form).card + 1 ∧
      (negHoles M.form).card ≤ (negHoles L.form).card + 1 := by
  refine ⟨by simp [dropOneExt], ?_⟩
  intro M hM
  simp only [dropOneExt, List.mem_cons, List.not_mem_nil, or_false] at hM
  rcases hM with rfl | rfl | rfl
  · exact ⟨card_posSupport_add_singleLit_le _ _,
      by have : negHoles (L.form + ThrForm.singleLit (Literal.pos z)) = negHoles L.form := by
           ext j; simp
         rw [this]; omega⟩
  · have hpos : posSupport (L.form + ThrForm.singleLit (Literal.pos z) +
        ThrForm.singleLit (Literal.neg z)) = posSupport (L.form + ThrForm.singleLit (Literal.pos z)) := by
      ext u; simp
    have hneg : negHoles (L.form + ThrForm.singleLit (Literal.pos z) +
        ThrForm.singleLit (Literal.neg z)) = negHoles (L.form + ThrForm.singleLit (Literal.neg z)) := by
      ext j; simp
    rw [hpos, hneg]
    exact ⟨card_posSupport_add_singleLit_le _ _, card_negHoles_add_singleLit_le _ _⟩
  · exact ⟨Nat.le_succ _, Nat.le_succ _⟩

/-- Iterated `k`-fold threshold-drop gadget deriving `g ≥ u - k` from `g ≥ u`. -/
def dropManyExt {V : Type*} [DecidableEq V] (z : V) (L : ThrLine V) : ℕ → List (ThrLine V)
  | 0 => []
  | k + 1 => dropManyExt z L k ++ dropOneExt z ⟨L.form, L.thresh - k⟩

lemma dropManyExt_spec {n : ℕ} (F : Set (Clause (PHPVar n))) (z : PHPVar n)
    (ctx : List (ThrLine (PHPVar n))) {L : ThrLine (PHPVar n)} (hL : L ∈ ctx) (k : ℕ) :
    ValidExt F ctx (dropManyExt z L k) ∧
    ⟨L.form, L.thresh - k⟩ ∈ ctx ++ dropManyExt z L k ∧
    ∀ M ∈ dropManyExt z L k,
      (posSupport M.form).card ≤ (posSupport L.form).card + 1 ∧
      (negHoles M.form).card ≤ (negHoles L.form).card + 1 := by
  induction k with
  | zero =>
    refine ⟨ValidExt.nil _, ?_, by simp [dropManyExt]⟩
    simpa [dropManyExt] using hL
  | succ k ih =>
    rcases ih with ⟨hval, hmem, hprops⟩
    have hstep := dropOneExt_valid F z (ctx ++ dropManyExt z L k) hmem
    have hp := dropOneExt_props z ⟨L.form, L.thresh - k⟩
    refine ⟨ValidExt.append hval hstep, ?_, ?_⟩
    · have hsub : L.thresh - (k : ℤ) - 1 = L.thresh - ((k + 1 : ℕ) : ℤ) := by omega
      rw [← hsub]
      simp only [dropManyExt, ← List.append_assoc]
      exact List.mem_append_right _ hp.1
    · intro M hM
      simp only [dropManyExt, List.mem_append] at hM
      rcases hM with h1 | h2
      · exact hprops M h1
      · exact hp.2 M h2

/-- Expand a finite threshold form over `PHPVar m` into its explicit list of literals. -/
def formToLitList {m : ℕ} (h : ThrForm (PHPVar m)) : List (Literal (PHPVar m)) :=
  (List.finRange (m + 1)).flatMap fun i =>
    (List.finRange m).flatMap fun j =>
      List.replicate (h.pos (i, j)) (Literal.pos (i, j)) ++
      List.replicate (h.neg (i, j)) (Literal.neg (i, j))

/-- Sum of `singleLit` over a list of literals. -/
def sumLitList {V : Type*} [DecidableEq V] : List (Literal V) → ThrForm V
  | [] => 0
  | l :: ls => ThrForm.singleLit l + sumLitList ls

lemma sumLitList_append {V : Type*} [DecidableEq V] (l₁ l₂ : List (Literal V)) :
    sumLitList (l₁ ++ l₂) = sumLitList l₁ + sumLitList l₂ := by
  induction l₁ with
  | nil => simp [sumLitList]
  | cons a t ih => simp [sumLitList, ih, add_assoc]

lemma sumLitList_replicate_pos {V : Type*} [DecidableEq V] (v : V) (k : ℕ) :
    (sumLitList (List.replicate k (Literal.pos v))).pos v = k ∧
    (∀ u ≠ v, (sumLitList (List.replicate k (Literal.pos v))).pos u = 0) ∧
    (∀ u, (sumLitList (List.replicate k (Literal.pos v))).neg u = 0) := by
  induction k with
  | zero => simp [sumLitList]
  | succ k ih =>
    simp only [List.replicate_succ, sumLitList, ThrForm.add_pos, ThrForm.add_neg,
      ThrForm.singleLit_pos_pos, ThrForm.singleLit_pos_neg, ↓reduceIte]
    refine ⟨by omega, fun u hu => by simp [hu, ih.2.1 u hu], fun u => by simp [ih.2.2 u]⟩

lemma sumLitList_replicate_neg {V : Type*} [DecidableEq V] (v : V) (k : ℕ) :
    (sumLitList (List.replicate k (Literal.neg v))).neg v = k ∧
    (∀ u ≠ v, (sumLitList (List.replicate k (Literal.neg v))).neg u = 0) ∧
    (∀ u, (sumLitList (List.replicate k (Literal.neg v))).pos u = 0) := by
  induction k with
  | zero => simp [sumLitList]
  | succ k ih =>
    simp only [List.replicate_succ, sumLitList, ThrForm.add_pos, ThrForm.add_neg,
      ThrForm.singleLit_neg_pos, ThrForm.singleLit_neg_neg, ↓reduceIte]
    refine ⟨by omega, fun u hu => by simp [hu, ih.2.1 u hu], fun u => by simp [ih.2.2 u]⟩

private lemma sumLitList_flatMap_pos {V α : Type*} [DecidableEq V]
    (ls : List α) (f : α → List (Literal V)) (v : V) :
    (sumLitList (ls.flatMap f)).pos v = (ls.map fun x => (sumLitList (f x)).pos v).sum := by
  induction ls with
  | nil => simp [sumLitList]
  | cons a t ih => simp [List.flatMap_cons, sumLitList_append, ih]

private lemma sumLitList_flatMap_neg {V α : Type*} [DecidableEq V]
    (ls : List α) (f : α → List (Literal V)) (v : V) :
    (sumLitList (ls.flatMap f)).neg v = (ls.map fun x => (sumLitList (f x)).neg v).sum := by
  induction ls with
  | nil => simp [sumLitList]
  | cons a t ih => simp [List.flatMap_cons, sumLitList_append, ih]

private lemma list_sum_map_eq_single {α : Type*} [DecidableEq α] (ls : List α)
    (hnd : ls.Nodup) {a : α} (ha : a ∈ ls) (f : α → ℕ) (h0 : ∀ x ∈ ls, x ≠ a → f x = 0) :
    (ls.map f).sum = f a := by
  induction ls with
  | nil => cases ha
  | cons b t ih =>
    rw [List.nodup_cons] at hnd
    simp only [List.map_cons, List.sum_cons]
    rcases List.mem_cons.mp ha with rfl | ht
    · have hrest : (t.map f).sum = 0 := by
        rw [List.sum_eq_zero_iff]
        intro y hy
        rw [List.mem_map] at hy
        rcases hy with ⟨x, hx, rfl⟩
        exact h0 x (List.mem_cons_of_mem a hx) (fun eq => hnd.1 (eq ▸ hx))
      omega
    · have hb : f b = 0 := h0 b (List.mem_cons_self ..) (fun eq => hnd.1 (eq ▸ ht))
      rw [hb, zero_add]
      exact ih hnd.2 ht (fun x hx => h0 x (List.mem_cons_of_mem b hx))

lemma sumLitList_formToLitList {m : ℕ} (h : ThrForm (PHPVar m)) :
    sumLitList (formToLitList h) = h := by
  ext ⟨a, b⟩
  · unfold formToLitList
    rw [sumLitList_flatMap_pos]
    rw [list_sum_map_eq_single (List.finRange (m + 1)) (List.nodup_finRange _) (List.mem_finRange a)]
    · rw [sumLitList_flatMap_pos]
      rw [list_sum_map_eq_single (List.finRange m) (List.nodup_finRange _) (List.mem_finRange b)]
      · rw [sumLitList_append, ThrForm.add_pos, (sumLitList_replicate_pos (a, b) _).1,
            (sumLitList_replicate_neg (a, b) _).2.2, add_zero]
      · intro j _ hjb
        rw [sumLitList_append, ThrForm.add_pos,
            (sumLitList_replicate_pos (a, j) _).2.1 (a, b) (fun eq => hjb (Prod.mk.inj eq).2.symm),
            (sumLitList_replicate_neg (a, j) _).2.2, add_zero]
    · intro i _ hia
      rw [sumLitList_flatMap_pos, List.sum_eq_zero_iff]
      intro y hy
      rw [List.mem_map] at hy
      rcases hy with ⟨j, _, rfl⟩
      rw [sumLitList_append, ThrForm.add_pos,
          (sumLitList_replicate_pos (i, j) _).2.1 (a, b) (fun eq => hia (Prod.mk.inj eq).1.symm),
          (sumLitList_replicate_neg (i, j) _).2.2, add_zero]
  · unfold formToLitList
    rw [sumLitList_flatMap_neg]
    rw [list_sum_map_eq_single (List.finRange (m + 1)) (List.nodup_finRange _) (List.mem_finRange a)]
    · rw [sumLitList_flatMap_neg]
      rw [list_sum_map_eq_single (List.finRange m) (List.nodup_finRange _) (List.mem_finRange b)]
      · rw [sumLitList_append, ThrForm.add_neg, (sumLitList_replicate_pos (a, b) _).2.2,
            (sumLitList_replicate_neg (a, b) _).1, zero_add]
      · intro j _ hjb
        rw [sumLitList_append, ThrForm.add_neg, (sumLitList_replicate_pos (a, j) _).2.2,
            (sumLitList_replicate_neg (a, j) _).2.1 (a, b) (fun eq => hjb (Prod.mk.inj eq).2.symm),
            zero_add]
    · intro i _ hia
      rw [sumLitList_flatMap_neg, List.sum_eq_zero_iff]
      intro y hy
      rw [List.mem_map] at hy
      rcases hy with ⟨j, _, rfl⟩
      rw [sumLitList_append, ThrForm.add_neg, (sumLitList_replicate_pos (i, j) _).2.2,
          (sumLitList_replicate_neg (i, j) _).2.1 (a, b) (fun eq => hia (Prod.mk.inj eq).1.symm),
          zero_add]

/-- Sequentially add a list of literals to `L` using `Weak`. -/
def weakAddList {V : Type*} [DecidableEq V] :
    ThrLine V → List (Literal V) → List (ThrLine V)
  | _, [] => []
  | L, l :: ls =>
    let L' : ThrLine V := ⟨L.form + ThrForm.singleLit l, L.thresh⟩
    L' :: weakAddList L' ls

lemma weakAddList_spec {V : Type*} [DecidableEq V] (F : Set (Clause V))
    (ctx : List (ThrLine V)) (L : ThrLine V) (hL : L ∈ ctx) (ls : List (Literal V)) :
    ValidExt F ctx (weakAddList L ls) ∧
    ⟨L.form + sumLitList ls, L.thresh⟩ ∈ ctx ++ weakAddList L ls ∧
    ∀ M ∈ weakAddList L ls, M.form.Le (L.form + sumLitList ls) := by
  induction ls generalizing ctx L with
  | nil =>
    refine ⟨ValidExt.nil _, ?_, by simp [weakAddList]⟩
    simpa [weakAddList, sumLitList] using hL
  | cons l rest ih =>
    let L' : ThrLine V := ⟨L.form + ThrForm.singleLit l, L.thresh⟩
    have hstep : ThrStep F ctx L' := ThrStep.weak l hL
    have hmem' : L' ∈ ctx ++ [L'] := List.mem_append_right _ (List.mem_cons_self ..)
    rcases ih (ctx ++ [L']) L' hmem' with ⟨hval, hmem, hle⟩
    have hform_eq : L'.form + sumLitList rest = L.form + sumLitList (l :: rest) := by
      simp [L', sumLitList, add_assoc]
    refine ⟨⟨hstep, hval⟩, ?_, ?_⟩
    · rw [← hform_eq]
      simp only [weakAddList]
      rwa [List.append_assoc] at hmem
    · intro M hM
      simp only [weakAddList, List.mem_cons] at hM
      rcases hM with rfl | hrest
      · rw [← hform_eq]
        exact ThrForm.le_add_right L'.form (sumLitList rest)
      · rw [← hform_eq]
        exact hle M hrest

/-- Add an arbitrary `ThrForm (PHPVar m)` to `L` via `Weak`, keeping every intermediate line
pointwise `≤ L.form + h`. -/
def weakAddForm {m : ℕ} (L : ThrLine (PHPVar m)) (h : ThrForm (PHPVar m)) :
    List (ThrLine (PHPVar m)) :=
  weakAddList L (formToLitList h)

lemma weakAddForm_spec {m : ℕ} (F : Set (Clause (PHPVar m)))
    (ctx : List (ThrLine (PHPVar m))) (L : ThrLine (PHPVar m)) (hL : L ∈ ctx)
    (h : ThrForm (PHPVar m)) :
    ValidExt F ctx (weakAddForm L h) ∧
    ⟨L.form + h, L.thresh⟩ ∈ ctx ++ weakAddForm L h ∧
    ∀ M ∈ weakAddForm L h,
      (posSupport M.form).card ≤ (posSupport (L.form + h)).card ∧
      (negHoles M.form).card ≤ (negHoles (L.form + h)).card := by
  have hspec := weakAddList_spec F ctx L hL (formToLitList h)
  rw [sumLitList_formToLitList] at hspec
  refine ⟨hspec.1, hspec.2.1, fun M hM => ?_⟩
  have hle := hspec.2.2 M hM
  exact ⟨Finset.card_le_card (posSupport_mono hle), Finset.card_le_card (negHoles_mono hle)⟩

/-- A partial matching `ρ` between `Fin (n + 1)` and `Fin n` leaving `m + 1` unset pigeons
`P_ρ = Finset.univ \ dom` and `m` unset holes `H_ρ = Finset.univ \ im`, together with
enumerations `embedP : Fin (m + 1) ↪ Fin (n + 1)` and `embedH : Fin m ↪ Fin n`. -/
structure PartialMatching (n m : ℕ) where
  dom : Finset (Fin (n + 1))
  im : Finset (Fin n)
  matchHole : Fin (n + 1) → Option (Fin n)
  mem_dom_iff : ∀ i, i ∈ dom ↔ (matchHole i).isSome
  matchHole_mem_im : ∀ i j, matchHole i = some j → j ∈ im
  matchHole_inj : ∀ i₁ i₂ j, matchHole i₁ = some j → matchHole i₂ = some j → i₁ = i₂
  im_surj : ∀ j ∈ im, ∃ i, matchHole i = some j
  embedP : Fin (m + 1) ↪ Fin (n + 1)
  embedH : Fin m ↪ Fin n
  range_embedP : Finset.univ.image embedP = Finset.univ \ dom
  range_embedH : Finset.univ.image embedH = Finset.univ \ im

namespace PartialMatching

variable {n m : ℕ} (ρ : PartialMatching n m)

/-- Does `ρ` set `p_{i,j} = 1` (i.e. `(i, j) ∈ ρ`)? -/
def setsPosTrue (v : PHPVar n) : Bool :=
  ρ.matchHole v.1 == some v.2

/-- Does `ρ` set `p_{i,j} = 0` (i.e. `i ∈ dom ∨ j ∈ im`, and `(i, j) ∉ ρ`)? -/
def setsNegTrue (v : PHPVar n) : Bool :=
  (v.1 ∈ ρ.dom || v.2 ∈ ρ.im) && !(ρ.matchHole v.1 == some v.2)

/-- Is variable `v = (i, j)` unset by `ρ` (`i ∉ dom ∧ j ∉ im`)? -/
def isUnset (v : PHPVar n) : Prop :=
  v.1 ∉ ρ.dom ∧ v.2 ∉ ρ.im

lemma embedP_notMem_dom (i' : Fin (m + 1)) : ρ.embedP i' ∉ ρ.dom := by
  have hmem : ρ.embedP i' ∈ Finset.univ \ ρ.dom := by
    rw [← ρ.range_embedP]
    exact Finset.mem_image.mpr ⟨i', Finset.mem_univ _, rfl⟩
  exact (Finset.mem_sdiff.mp hmem).2

lemma embedH_notMem_im (j' : Fin m) : ρ.embedH j' ∉ ρ.im := by
  have hmem : ρ.embedH j' ∈ Finset.univ \ ρ.im := by
    rw [← ρ.range_embedH]
    exact Finset.mem_image.mpr ⟨j', Finset.mem_univ _, rfl⟩
  exact (Finset.mem_sdiff.mp hmem).2

lemma exists_preimage_of_notMem_dom {i : Fin (n + 1)} (hi : i ∉ ρ.dom) :
    ∃ i' : Fin (m + 1), ρ.embedP i' = i := by
  have hmem : i ∈ Finset.univ.image ρ.embedP := by
    rw [ρ.range_embedP]
    exact Finset.mem_sdiff.mpr ⟨Finset.mem_univ i, hi⟩
  rcases Finset.mem_image.mp hmem with ⟨i', _, hEq⟩
  exact ⟨i', hEq⟩

lemma exists_preimage_of_notMem_im {j : Fin n} (hj : j ∉ ρ.im) :
    ∃ j' : Fin m, ρ.embedH j' = j := by
  have hmem : j ∈ Finset.univ.image ρ.embedH := by
    rw [ρ.range_embedH]
    exact Finset.mem_sdiff.mpr ⟨Finset.mem_univ j, hj⟩
  rcases Finset.mem_image.mp hmem with ⟨j', _, hEq⟩
  exact ⟨j', hEq⟩

lemma not_setsPosTrue_and_setsNegTrue (v : PHPVar n) :
    ¬ (ρ.setsPosTrue v = true ∧ ρ.setsNegTrue v = true) := by
  unfold setsPosTrue setsNegTrue
  cases ρ.matchHole v.1 == some v.2 <;> simp

lemma setsPosTrue_iff (v : PHPVar n) :
    ρ.setsPosTrue v = true ↔ ρ.matchHole v.1 = some v.2 := by
  simp [setsPosTrue]

lemma setsNegTrue_iff (v : PHPVar n) :
    ρ.setsNegTrue v = true ↔ (v.1 ∈ ρ.dom ∨ v.2 ∈ ρ.im) ∧ ρ.matchHole v.1 ≠ some v.2 := by
  simp [setsNegTrue]

lemma sets_sum_one_of_not_unset {v : PHPVar n} (h : ¬ ρ.isUnset v) :
    (if ρ.setsPosTrue v then 1 else 0) + (if ρ.setsNegTrue v then 1 else 0) = 1 := by
  by_cases hm : ρ.matchHole v.1 = some v.2
  · have hp : ρ.setsPosTrue v = true := (ρ.setsPosTrue_iff v).mpr hm
    have hn : ρ.setsNegTrue v = false := by
      cases h' : ρ.setsNegTrue v
      · rfl
      · exact ((ρ.not_setsPosTrue_and_setsNegTrue v) ⟨hp, h'⟩).elim
    simp [hp, hn]
  · have hor : v.1 ∈ ρ.dom ∨ v.2 ∈ ρ.im := by
      by_contra hnor; push Not at hnor; exact h hnor
    have hp : ρ.setsPosTrue v = false := by
      cases h' : ρ.setsPosTrue v
      · rfl
      · exact (hm ((ρ.setsPosTrue_iff v).mp h')).elim
    have hn : ρ.setsNegTrue v = true := (ρ.setsNegTrue_iff v).mpr ⟨hor, hm⟩
    simp [hp, hn]

lemma sets_sum_zero_of_unset {v : PHPVar n} (h : ρ.isUnset v) :
    ρ.setsPosTrue v = false ∧ ρ.setsNegTrue v = false := by
  have hm : ρ.matchHole v.1 ≠ some v.2 := fun eq => h.2 (ρ.matchHole_mem_im v.1 v.2 eq)
  constructor
  · cases h' : ρ.setsPosTrue v
    · rfl
    · exact (hm ((ρ.setsPosTrue_iff v).mp h')).elim
  · cases h' : ρ.setsNegTrue v
    · rfl
    · rcases ((ρ.setsNegTrue_iff v).mp h').1 with h1 | h2
      · exact (h.1 h1).elim
      · exact (h.2 h2).elim

/-- Residual threshold form `f|_ρ` on the unset subproblem `PHPVar m`. -/
def restrictForm (f : ThrForm (PHPVar n)) : ThrForm (PHPVar m) where
  pos v := f.pos (ρ.embedP v.1, ρ.embedH v.2)
  neg v := f.neg (ρ.embedP v.1, ρ.embedH v.2)

/-- Total multiplicity of literals in `f` set to `1` by `ρ`. -/
def satLitWeight (f : ThrForm (PHPVar n)) : ℕ :=
  ∑ v : PHPVar n, ((if ρ.setsPosTrue v then f.pos v else 0) +
                   (if ρ.setsNegTrue v then f.neg v else 0))

/-- Residual threshold `s_ρ(L) = s - ∑_{ℓ : ρ(ℓ)=1} a_ℓ`. -/
def restrictThresh (L : ThrLine (PHPVar n)) : ℤ :=
  L.thresh - (ρ.satLitWeight L.form : ℤ)

/-- Residual threshold line `L|_ρ = (f|_ρ ≥ s_ρ(L))`. -/
def restrictLine (L : ThrLine (PHPVar n)) : ThrLine (PHPVar m) :=
  ⟨ρ.restrictForm L.form, ρ.restrictThresh L⟩

@[simp] lemma restrictForm_zero : ρ.restrictForm 0 = 0 := rfl
@[simp] lemma restrictForm_add (f g : ThrForm (PHPVar n)) :
    ρ.restrictForm (f + g) = ρ.restrictForm f + ρ.restrictForm g := rfl

lemma restrictForm_sum {ι : Type*} (s : Finset ι) (F : ι → ThrForm (PHPVar n)) :
    ρ.restrictForm (∑ i ∈ s, F i) = ∑ i ∈ s, ρ.restrictForm (F i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | insert a s ha ih => simp [Finset.sum_insert ha, ih]

@[simp] lemma satLitWeight_zero : ρ.satLitWeight 0 = 0 := by simp [satLitWeight]

lemma satLitWeight_add (f g : ThrForm (PHPVar n)) :
    ρ.satLitWeight (f + g) = ρ.satLitWeight f + ρ.satLitWeight g := by
  unfold satLitWeight
  rw [← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun v _ => ?_
  simp only [ThrForm.add_pos, ThrForm.add_neg]
  cases ρ.setsPosTrue v <;> cases ρ.setsNegTrue v <;> simp
  omega

lemma satLitWeight_sum {ι : Type*} (s : Finset ι) (F : ι → ThrForm (PHPVar n)) :
    ρ.satLitWeight (∑ i ∈ s, F i) = ∑ i ∈ s, ρ.satLitWeight (F i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | insert a s ha ih => rw [Finset.sum_insert ha, Finset.sum_insert ha, satLitWeight_add, ih]

lemma satLitWeight_singleLit_pos (v : PHPVar n) :
    ρ.satLitWeight (ThrForm.singleLit (Literal.pos v)) = if ρ.setsPosTrue v then 1 else 0 := by
  unfold satLitWeight
  rw [Finset.sum_eq_single v]
  · simp
  · intro u _ huv; simp [huv]
  · intro hv; exact (hv (Finset.mem_univ v)).elim

lemma satLitWeight_singleLit_neg (v : PHPVar n) :
    ρ.satLitWeight (ThrForm.singleLit (Literal.neg v)) = if ρ.setsNegTrue v then 1 else 0 := by
  unfold satLitWeight
  rw [Finset.sum_eq_single v]
  · simp
  · intro u _ huv; simp [huv]
  · intro hv; exact (hv (Finset.mem_univ v)).elim

lemma restrictForm_singleLit_pos_unset (i' : Fin (m + 1)) (j' : Fin m) :
    ρ.restrictForm (ThrForm.singleLit (Literal.pos (ρ.embedP i', ρ.embedH j'))) =
      ThrForm.singleLit (Literal.pos (i', j')) := by
  ext ⟨a, b⟩
  · simp only [restrictForm, ThrForm.singleLit_pos_pos]
    have hiff : (ρ.embedP a, ρ.embedH b) = (ρ.embedP i', ρ.embedH j') ↔ (a, b) = (i', j') := by
      constructor
      · intro h; rcases Prod.mk.inj h with ⟨h1, h2⟩
        exact Prod.ext (ρ.embedP.injective h1) (ρ.embedH.injective h2)
      · intro h; rcases Prod.mk.inj h with ⟨rfl, rfl⟩; rfl
    simp [hiff]
  · simp [restrictForm]

lemma restrictForm_singleLit_neg_unset (i' : Fin (m + 1)) (j' : Fin m) :
    ρ.restrictForm (ThrForm.singleLit (Literal.neg (ρ.embedP i', ρ.embedH j'))) =
      ThrForm.singleLit (Literal.neg (i', j')) := by
  ext ⟨a, b⟩
  · simp [restrictForm]
  · simp only [restrictForm, ThrForm.singleLit_neg_neg]
    have hiff : (ρ.embedP a, ρ.embedH b) = (ρ.embedP i', ρ.embedH j') ↔ (a, b) = (i', j') := by
      constructor
      · intro h; rcases Prod.mk.inj h with ⟨h1, h2⟩
        exact Prod.ext (ρ.embedP.injective h1) (ρ.embedH.injective h2)
      · intro h; rcases Prod.mk.inj h with ⟨rfl, rfl⟩; rfl
    simp [hiff]

lemma restrictForm_singleLit_set {l : Literal (PHPVar n)} (hset : ¬ ρ.isUnset l.var) :
    ρ.restrictForm (ThrForm.singleLit l) = 0 := by
  cases l with
  | pos v =>
    ext ⟨a, b⟩
    · simp only [restrictForm, ThrForm.singleLit_pos_pos, ThrForm.zero_pos]
      have hne : (ρ.embedP a, ρ.embedH b) ≠ v := by
        intro eq
        apply hset
        rw [← eq]
        exact ⟨ρ.embedP_notMem_dom a, ρ.embedH_notMem_im b⟩
      simp [hne]
    · simp [restrictForm]
  | neg v =>
    ext ⟨a, b⟩
    · simp [restrictForm]
    · simp only [restrictForm, ThrForm.singleLit_neg_neg, ThrForm.zero_neg]
      have hne : (ρ.embedP a, ρ.embedH b) ≠ v := by
        intro eq
        apply hset
        rw [← eq]
        exact ⟨ρ.embedP_notMem_dom a, ρ.embedH_notMem_im b⟩
      simp [hne]

lemma card_posSupport_restrictForm_le (f : ThrForm (PHPVar n)) :
    (posSupport (ρ.restrictForm f)).card ≤ (posSupport f).card := by
  refine Finset.card_le_card_of_injOn (fun v => (ρ.embedP v.1, ρ.embedH v.2)) ?_ ?_
  · intro v hv
    rw [Finset.mem_coe, mem_posSupport] at hv ⊢
    exact hv
  · intro v₁ _ v₂ _ hEq
    rcases Prod.mk.inj hEq with ⟨h1, h2⟩
    exact Prod.ext (ρ.embedP.injective h1) (ρ.embedH.injective h2)

lemma card_negHoles_restrictForm_le (f : ThrForm (PHPVar n)) :
    (negHoles (ρ.restrictForm f)).card ≤ (negHoles f).card := by
  refine Finset.card_le_card_of_injOn ρ.embedH ?_ ?_
  · intro j' hj'
    rw [Finset.mem_coe, mem_negHoles] at hj' ⊢
    rcases hj' with ⟨i', hi'⟩
    exact ⟨ρ.embedP i', hi'⟩
  · intro j₁ _ j₂ _ hEq
    exact ρ.embedH.injective hEq

/-- If `C ∈ phpCNF n` has zero literals set to `1` by `ρ`, then `C|_ρ` is a valid clause
of `phpCNF m`. -/
lemma restrict_clause_of_satWeight_zero {C : Clause (PHPVar n)} (hC : C ∈ phpCNF n)
    (h0 : ρ.satLitWeight (ThrForm.ofClause C) = 0) :
    ∃ C' ∈ phpCNF m, ρ.restrictForm (ThrForm.ofClause C) = ThrForm.ofClause C' := by
  rcases hC with ⟨i, rfl⟩ | ⟨i₁, i₂, j, hne, rfl⟩
  · have hi_not : i ∉ ρ.dom := by
      intro hi
      have hsome := (ρ.mem_dom_iff i).mp hi
      rcases Option.isSome_iff_exists.mp hsome with ⟨j, hj⟩
      rw [ofClause_pigeonClause, ρ.satLitWeight_sum] at h0
      have hterm := Finset.sum_eq_zero_iff.mp h0 j (Finset.mem_univ j)
      rw [ρ.satLitWeight_singleLit_pos, (ρ.setsPosTrue_iff (i, j)).mpr hj] at hterm
      simp at hterm
    rcases ρ.exists_preimage_of_notMem_dom hi_not with ⟨i', rfl⟩
    refine ⟨pigeonClause m i', pigeonClause_mem_phpCNF m i', ?_⟩
    rw [ofClause_pigeonClause, ofClause_pigeonClause, ρ.restrictForm_sum]
    ext ⟨a, b⟩
    · simp only [ThrForm.sum_pos, restrictForm, ThrForm.singleLit_pos_pos]
      rw [Finset.sum_eq_single (ρ.embedH b), Finset.sum_eq_single b]
      · have hiff : (ρ.embedP a, ρ.embedH b) = (ρ.embedP i', ρ.embedH b) ↔ (a, b) = (i', b) := by
          constructor
          · intro h; exact Prod.ext (ρ.embedP.injective (Prod.mk.inj h).1) rfl
          · intro h; rw [(Prod.mk.inj h).1]
        simp [hiff]
      · intro j' _ hj'
        have hneq : (a, b) ≠ (i', j') := fun eq => hj' (Prod.mk.inj eq).2.symm
        simp [hneq]
      · intro hb; exact (hb (Finset.mem_univ b)).elim
      · intro j _ hj
        have hneq : (ρ.embedP a, ρ.embedH b) ≠ (ρ.embedP i', j) :=
          fun eq => hj (Prod.mk.inj eq).2.symm
        simp [hneq]
      · intro hb; exact (hb (Finset.mem_univ _)).elim
    · simp [ThrForm.sum_neg, restrictForm]
  · rw [ofClause_holeClause n hne j, ρ.satLitWeight_add, ρ.satLitWeight_singleLit_neg,
        ρ.satLitWeight_singleLit_neg] at h0
    have hn1 : ρ.setsNegTrue (i₁, j) = false := by
      cases h : ρ.setsNegTrue (i₁, j)
      · rfl
      · simp [h] at h0
    have hn2 : ρ.setsNegTrue (i₂, j) = false := by
      cases h : ρ.setsNegTrue (i₂, j)
      · rfl
      · simp [h] at h0
    have hj_not : j ∉ ρ.im := by
      intro hj
      by_cases hm1 : ρ.matchHole i₁ = some j
      · have hm2 : ρ.matchHole i₂ ≠ some j := fun eq => hne (ρ.matchHole_inj i₁ i₂ j hm1 eq)
        have ht2 : ρ.setsNegTrue (i₂, j) = true := (ρ.setsNegTrue_iff (i₂, j)).mpr ⟨Or.inr hj, hm2⟩
        rw [hn2] at ht2; cases ht2
      · have ht1 : ρ.setsNegTrue (i₁, j) = true := (ρ.setsNegTrue_iff (i₁, j)).mpr ⟨Or.inr hj, hm1⟩
        rw [hn1] at ht1; cases ht1
    have hi1_not : i₁ ∉ ρ.dom := by
      intro hi1
      have hm1 : ρ.matchHole i₁ ≠ some j := fun eq => hj_not (ρ.matchHole_mem_im i₁ j eq)
      have ht1 : ρ.setsNegTrue (i₁, j) = true := (ρ.setsNegTrue_iff (i₁, j)).mpr ⟨Or.inl hi1, hm1⟩
      rw [hn1] at ht1; cases ht1
    have hi2_not : i₂ ∉ ρ.dom := by
      intro hi2
      have hm2 : ρ.matchHole i₂ ≠ some j := fun eq => hj_not (ρ.matchHole_mem_im i₂ j eq)
      have ht2 : ρ.setsNegTrue (i₂, j) = true := (ρ.setsNegTrue_iff (i₂, j)).mpr ⟨Or.inl hi2, hm2⟩
      rw [hn2] at ht2; cases ht2
    rcases ρ.exists_preimage_of_notMem_dom hi1_not with ⟨i₁', rfl⟩
    rcases ρ.exists_preimage_of_notMem_dom hi2_not with ⟨i₂', rfl⟩
    rcases ρ.exists_preimage_of_notMem_im hj_not with ⟨j', rfl⟩
    have hne' : i₁' ≠ i₂' := fun eq => hne (by rw [eq])
    refine ⟨holeClause m i₁' i₂' j', holeClause_mem_phpCNF m hne' j', ?_⟩
    rw [ofClause_holeClause n hne, ofClause_holeClause m hne', ρ.restrictForm_add,
        ρ.restrictForm_singleLit_neg_unset, ρ.restrictForm_singleLit_neg_unset]

/-- Single-step invariant property for Lemma 2 (`PROOF.md` L67–69): every line `L'` in the
restricted proof is either `0 ≥ 0`, or controlled in `|S⁺|` and `|H⁻|` (up to `+1`) by some
line `L ∈ orig` with `s_ρ(L) ≥ 1`. -/
def LineControlled (orig : List (ThrLine (PHPVar n))) (L' : ThrLine (PHPVar m)) : Prop :=
  L' = ThrLine.zero ∨
  ∃ L ∈ orig, 1 ≤ ρ.restrictThresh L ∧
    (posSupport L'.form).card ≤ (posSupport L.form).card + 1 ∧
    (negHoles L'.form).card ≤ (negHoles L.form).card + 1

lemma lineControlled_restrict {orig : List (ThrLine (PHPVar n))} {L : ThrLine (PHPVar n)}
    (hL : L ∈ orig) (hpos : 1 ≤ ρ.restrictThresh L) :
    ρ.LineControlled orig (ρ.restrictLine L) :=
  Or.inr ⟨L, hL, hpos,
    le_trans (ρ.card_posSupport_restrictForm_le L.form) (Nat.le_succ _),
    le_trans (ρ.card_negHoles_restrictForm_le L.form) (Nat.le_succ _)⟩

lemma lineControlled_mono {orig₁ orig₂ : List (ThrLine (PHPVar n))}
    (hsub : ∀ x ∈ orig₁, x ∈ orig₂) {L' : ThrLine (PHPVar m)}
    (hc : ρ.LineControlled orig₁ L') : ρ.LineControlled orig₂ L' := by
  rcases hc with rfl | ⟨L, hL, hpos, h1, h2⟩
  · exact Or.inl rfl
  · exact Or.inr ⟨L, hsub L hL, hpos, h1, h2⟩

/-- One-step simulation of a `ThrStep (phpCNF n)` rule under partial matching `ρ` (`m ≥ 1`). -/
private lemma simulate_step (hm : 1 ≤ m)
    {orig : List (ThrLine (PHPVar n))} {L : ThrLine (PHPVar n)}
    (hstep : ThrStep (phpCNF n) orig L)
    (rctx : List (ThrLine (PHPVar m)))
    (hzero : ThrLine.zero ∈ rctx)
    (hinv : ∀ M ∈ orig, 1 ≤ ρ.restrictThresh M → ρ.restrictLine M ∈ rctx)
    (hLpos : 1 ≤ ρ.restrictThresh L) :
    ∃ ext : List (ThrLine (PHPVar m)),
      ValidExt (phpCNF m) rctx ext ∧
      ρ.restrictLine L ∈ rctx ++ ext ∧
      ∀ M ∈ ext,
        (posSupport M.form).card ≤ (posSupport L.form).card + 1 ∧
        (negHoles M.form).card ≤ (negHoles L.form).card + 1 := by
  let z : PHPVar m := (⟨0, by omega⟩, ⟨0, by omega⟩)
  cases hstep with
  | weak l hL₁ =>
    rename_i L₁
    have hsw : ρ.satLitWeight (L₁.form + ThrForm.singleLit l) =
        ρ.satLitWeight L₁.form + ρ.satLitWeight (ThrForm.singleLit l) :=
      ρ.satLitWeight_add _ _
    have hL₁_pos : 1 ≤ ρ.restrictThresh L₁ := by
      unfold restrictThresh at hLpos ⊢; rw [hsw] at hLpos; push_cast at hLpos; omega
    have hmem₁ := hinv L₁ hL₁ hL₁_pos
    by_cases hunset : ρ.isUnset l.var
    · rcases ρ.exists_preimage_of_notMem_dom hunset.1 with ⟨i', hi'⟩
      rcases ρ.exists_preimage_of_notMem_im hunset.2 with ⟨j', hj'⟩
      have h0s := ρ.sets_sum_zero_of_unset hunset
      cases l with
      | pos v =>
        rcases v with ⟨i, j⟩
        dsimp [Literal.var] at hi' hj'; subst hi' hj'
        dsimp [Literal.var] at h0s
        have hwt0 : ρ.satLitWeight (ThrForm.singleLit (Literal.pos (ρ.embedP i', ρ.embedH j'))) = 0 := by
          rw [ρ.satLitWeight_singleLit_pos, h0s.1]; rfl
        have hstep_w : ThrStep (phpCNF m) rctx (ρ.restrictLine ⟨L₁.form + ThrForm.singleLit (Literal.pos (ρ.embedP i', ρ.embedH j')), L₁.thresh⟩) := by
          have hw := ThrStep.weak (F := phpCNF m) (Literal.pos (i', j')) hmem₁
          have heq : (⟨(ρ.restrictLine L₁).form + ThrForm.singleLit (Literal.pos (i', j')), (ρ.restrictLine L₁).thresh⟩ : ThrLine (PHPVar m)) =
              ρ.restrictLine ⟨L₁.form + ThrForm.singleLit (Literal.pos (ρ.embedP i', ρ.embedH j')), L₁.thresh⟩ := by
            ext v
            · simp [restrictLine, ρ.restrictForm_singleLit_pos_unset]
            · simp [restrictLine, ρ.restrictForm_singleLit_pos_unset]
            · simp only [restrictLine, restrictThresh, hsw, hwt0, add_zero]
          rwa [heq] at hw
        exact ⟨[_], ValidExt.single hstep_w, List.mem_append_right _ (List.mem_cons_self ..),
          fun M hM => by
            simp only [List.mem_singleton] at hM; subst hM
            exact ⟨le_trans (ρ.card_posSupport_restrictForm_le _) (Nat.le_succ _),
                   le_trans (ρ.card_negHoles_restrictForm_le _) (Nat.le_succ _)⟩⟩
      | neg v =>
        rcases v with ⟨i, j⟩
        dsimp [Literal.var] at hi' hj'; subst hi' hj'
        dsimp [Literal.var] at h0s
        have hwt0 : ρ.satLitWeight (ThrForm.singleLit (Literal.neg (ρ.embedP i', ρ.embedH j'))) = 0 := by
          rw [ρ.satLitWeight_singleLit_neg, h0s.2]; rfl
        have hstep_w : ThrStep (phpCNF m) rctx (ρ.restrictLine ⟨L₁.form + ThrForm.singleLit (Literal.neg (ρ.embedP i', ρ.embedH j')), L₁.thresh⟩) := by
          have hw := ThrStep.weak (F := phpCNF m) (Literal.neg (i', j')) hmem₁
          have heq : (⟨(ρ.restrictLine L₁).form + ThrForm.singleLit (Literal.neg (i', j')), (ρ.restrictLine L₁).thresh⟩ : ThrLine (PHPVar m)) =
              ρ.restrictLine ⟨L₁.form + ThrForm.singleLit (Literal.neg (ρ.embedP i', ρ.embedH j')), L₁.thresh⟩ := by
            ext v
            · simp [restrictLine, ρ.restrictForm_singleLit_neg_unset]
            · simp [restrictLine, ρ.restrictForm_singleLit_neg_unset]
            · simp only [restrictLine, restrictThresh, hsw, hwt0, add_zero]
          rwa [heq] at hw
        exact ⟨[_], ValidExt.single hstep_w, List.mem_append_right _ (List.mem_cons_self ..),
          fun M hM => by
            simp only [List.mem_singleton] at hM; subst hM
            exact ⟨le_trans (ρ.card_posSupport_restrictForm_le _) (Nat.le_succ _),
                   le_trans (ρ.card_negHoles_restrictForm_le _) (Nat.le_succ _)⟩⟩
    · have hrf : ρ.restrictForm (L₁.form + ThrForm.singleLit l) = ρ.restrictForm L₁.form := by
        rw [ρ.restrictForm_add, ρ.restrictForm_singleLit_set hunset, add_zero]
      have hwt_le1 : ρ.satLitWeight (ThrForm.singleLit l) ≤ 1 := by
        cases l with
        | pos v => rw [ρ.satLitWeight_singleLit_pos]; split_ifs <;> omega
        | neg v => rw [ρ.satLitWeight_singleLit_neg]; split_ifs <;> omega
      rcases Nat.le_one_iff_eq_zero_or_eq_one.mp hwt_le1 with hw0 | hw1
      · have heq : ρ.restrictLine ⟨L₁.form + ThrForm.singleLit l, L₁.thresh⟩ = ρ.restrictLine L₁ := by
          ext v
          · exact congrArg (fun f => f.pos v) hrf
          · exact congrArg (fun f => f.neg v) hrf
          · simp [restrictLine, restrictThresh, hsw, hw0]
        rw [heq]
        exact ⟨[], ValidExt.nil _, by simpa using hmem₁, by simp⟩
      · have heq : ρ.restrictLine ⟨L₁.form + ThrForm.singleLit l, L₁.thresh⟩ =
            ⟨(ρ.restrictLine L₁).form, (ρ.restrictLine L₁).thresh - 1⟩ := by
          ext v
          · exact congrArg (fun f => f.pos v) hrf
          · exact congrArg (fun f => f.neg v) hrf
          · simp only [restrictLine, restrictThresh, hsw, hw1]; push_cast; omega
        have hd := dropOneExt_props z (ρ.restrictLine L₁)
        refine ⟨dropOneExt z (ρ.restrictLine L₁), dropOneExt_valid _ z rctx hmem₁, ?_, ?_⟩
        · rw [heq]; exact List.mem_append_right _ hd.1
        · intro M hM
          have hpos_le : (posSupport (ρ.restrictLine L₁).form).card ≤
              (posSupport (L₁.form + ThrForm.singleLit l)).card := by
            rw [show (ρ.restrictLine L₁).form = ρ.restrictForm (L₁.form + ThrForm.singleLit l) by exact hrf.symm]
            exact ρ.card_posSupport_restrictForm_le _
          have hneg_le : (negHoles (ρ.restrictLine L₁).form).card ≤
              (negHoles (L₁.form + ThrForm.singleLit l)).card := by
            rw [show (ρ.restrictLine L₁).form = ρ.restrictForm (L₁.form + ThrForm.singleLit l) by exact hrf.symm]
            exact ρ.card_negHoles_restrictForm_le _
          exact ⟨le_trans (hd.2 M hM).1 (Nat.add_le_add_right hpos_le 1),
                 le_trans (hd.2 M hM).2 (Nat.add_le_add_right hneg_le 1)⟩
  | intro l hL₁ =>
    rename_i L₁
    have hsw : ρ.satLitWeight (L₁.form + ThrForm.singleLit l + ThrForm.singleLit l.negate) =
        ρ.satLitWeight L₁.form +
          (ρ.satLitWeight (ThrForm.singleLit l) + ρ.satLitWeight (ThrForm.singleLit l.negate)) := by
      rw [ρ.satLitWeight_add, ρ.satLitWeight_add, add_assoc]
    have hcomp_wt : ρ.satLitWeight (ThrForm.singleLit l) + ρ.satLitWeight (ThrForm.singleLit l.negate) =
        (if ρ.setsPosTrue l.var then 1 else 0) + (if ρ.setsNegTrue l.var then 1 else 0) := by
      cases l with
      | pos v => rw [ρ.satLitWeight_singleLit_pos, Literal.negate_pos, ρ.satLitWeight_singleLit_neg]; rfl
      | neg v => rw [ρ.satLitWeight_singleLit_neg, Literal.negate_neg, ρ.satLitWeight_singleLit_pos, add_comm]; rfl
    by_cases hunset : ρ.isUnset l.var
    · rcases ρ.exists_preimage_of_notMem_dom hunset.1 with ⟨i', hi'⟩
      rcases ρ.exists_preimage_of_notMem_im hunset.2 with ⟨j', hj'⟩
      have h0s := ρ.sets_sum_zero_of_unset hunset
      have hwt0 : ρ.satLitWeight (ThrForm.singleLit l) + ρ.satLitWeight (ThrForm.singleLit l.negate) = 0 := by
        rw [hcomp_wt, h0s.1, h0s.2]; rfl
      have hrf_pair : ∃ l' : Literal (PHPVar m),
          ρ.restrictForm (L₁.form + ThrForm.singleLit l + ThrForm.singleLit l.negate) =
            ρ.restrictForm L₁.form + ThrForm.singleLit l' + ThrForm.singleLit l'.negate := by
        cases l with
        | pos v =>
          rcases v with ⟨i, j⟩; dsimp [Literal.var] at hi' hj'; subst hi' hj'
          refine ⟨Literal.pos (i', j'), ?_⟩
          simp [ρ.restrictForm_singleLit_pos_unset, ρ.restrictForm_singleLit_neg_unset]
        | neg v =>
          rcases v with ⟨i, j⟩; dsimp [Literal.var] at hi' hj'; subst hi' hj'
          refine ⟨Literal.neg (i', j'), ?_⟩
          simp [ρ.restrictForm_singleLit_pos_unset, ρ.restrictForm_singleLit_neg_unset]
      rcases hrf_pair with ⟨l', hrf_eq⟩
      have hth_eq : ρ.restrictThresh ⟨L₁.form + ThrForm.singleLit l + ThrForm.singleLit l.negate, L₁.thresh + 1⟩ =
          ρ.restrictThresh L₁ + 1 := by
        unfold restrictThresh; rw [hsw, hwt0]; push_cast; omega
      by_cases h1 : 1 ≤ ρ.restrictThresh L₁
      · have hmem₁ := hinv L₁ hL₁ h1
        have hstep_i : ThrStep (phpCNF m) rctx
            (ρ.restrictLine ⟨L₁.form + ThrForm.singleLit l + ThrForm.singleLit l.negate, L₁.thresh + 1⟩) := by
          have hi := ThrStep.intro (F := phpCNF m) l' hmem₁
          have heq : (⟨(ρ.restrictLine L₁).form + ThrForm.singleLit l' + ThrForm.singleLit l'.negate,
              (ρ.restrictLine L₁).thresh + 1⟩ : ThrLine (PHPVar m)) =
              ρ.restrictLine ⟨L₁.form + ThrForm.singleLit l + ThrForm.singleLit l.negate, L₁.thresh + 1⟩ := by
            ext v
            · exact congrArg (fun f => f.pos v) hrf_eq.symm
            · exact congrArg (fun f => f.neg v) hrf_eq.symm
            · exact hth_eq.symm
          rwa [heq] at hi
        exact ⟨[_], ValidExt.single hstep_i, List.mem_append_right _ (List.mem_cons_self ..),
          fun M hM => by
            simp only [List.mem_singleton] at hM; subst hM
            exact ⟨le_trans (ρ.card_posSupport_restrictForm_le _) (Nat.le_succ _),
                   le_trans (ρ.card_negHoles_restrictForm_le _) (Nat.le_succ _)⟩⟩
      · have hth1 : ρ.restrictThresh ⟨L₁.form + ThrForm.singleLit l + ThrForm.singleLit l.negate, L₁.thresh + 1⟩ = 1 := by
          omega
        let Lpair : ThrLine (PHPVar m) :=
          ⟨0 + ThrForm.singleLit l' + ThrForm.singleLit l'.negate, 1⟩
        have hstep_pair : ThrStep (phpCNF m) rctx Lpair := by
          have hi := ThrStep.intro (F := phpCNF m) l' hzero
          simpa [ThrLine.zero, Lpair] using hi
        have hw := weakAddForm_spec (phpCNF m) (rctx ++ [Lpair]) Lpair
          (List.mem_append_right _ (List.mem_cons_self ..)) (ρ.restrictForm L₁.form)
        have hfinal_eq : (⟨Lpair.form + ρ.restrictForm L₁.form, Lpair.thresh⟩ : ThrLine (PHPVar m)) =
            ρ.restrictLine ⟨L₁.form + ThrForm.singleLit l + ThrForm.singleLit l.negate, L₁.thresh + 1⟩ := by
          have hfeq : Lpair.form + ρ.restrictForm L₁.form =
              ρ.restrictForm (L₁.form + ThrForm.singleLit l + ThrForm.singleLit l.negate) := by
            rw [hrf_eq]; dsimp [Lpair]; abel
          ext v
          · exact congrArg (fun f => f.pos v) hfeq
          · exact congrArg (fun f => f.neg v) hfeq
          · exact hth1.symm
        refine ⟨Lpair :: weakAddForm Lpair (ρ.restrictForm L₁.form), ⟨hstep_pair, hw.1⟩, ?_, ?_⟩
        · rw [← hfinal_eq]
          simpa [List.append_assoc] using hw.2.1
        · intro M hM
          have hfeq : Lpair.form + ρ.restrictForm L₁.form =
              ρ.restrictForm (L₁.form + ThrForm.singleLit l + ThrForm.singleLit l.negate) := by
            rw [hrf_eq]; dsimp [Lpair]; abel
          simp only [List.mem_cons] at hM
          rcases hM with rfl | hrest
          · have hle : Lpair.form.Le (ρ.restrictForm (L₁.form + ThrForm.singleLit l + ThrForm.singleLit l.negate)) := by
              rw [← hfeq]; exact ThrForm.le_add_right _ _
            exact ⟨le_trans (Finset.card_le_card (posSupport_mono hle))
                     (le_trans (ρ.card_posSupport_restrictForm_le _) (Nat.le_succ _)),
                   le_trans (Finset.card_le_card (negHoles_mono hle))
                     (le_trans (ρ.card_negHoles_restrictForm_le _) (Nat.le_succ _))⟩
          · have hbd := hw.2.2 M hrest
            rw [hfeq] at hbd
            exact ⟨le_trans hbd.1 (le_trans (ρ.card_posSupport_restrictForm_le _) (Nat.le_succ _)),
                   le_trans hbd.2 (le_trans (ρ.card_negHoles_restrictForm_le _) (Nat.le_succ _))⟩
    · have hwt1 : ρ.satLitWeight (ThrForm.singleLit l) + ρ.satLitWeight (ThrForm.singleLit l.negate) = 1 := by
        rw [hcomp_wt]; exact ρ.sets_sum_one_of_not_unset hunset
      have hneg_var : l.negate.var = l.var := by cases l <;> rfl
      have hrf : ρ.restrictForm (L₁.form + ThrForm.singleLit l + ThrForm.singleLit l.negate) =
          ρ.restrictForm L₁.form := by
        rw [ρ.restrictForm_add, ρ.restrictForm_add, ρ.restrictForm_singleLit_set hunset,
            ρ.restrictForm_singleLit_set (by rw [hneg_var]; exact hunset), add_zero, add_zero]
      have hth_eq : ρ.restrictThresh ⟨L₁.form + ThrForm.singleLit l + ThrForm.singleLit l.negate, L₁.thresh + 1⟩ =
          ρ.restrictThresh L₁ := by
        unfold restrictThresh; rw [hsw, hwt1]; push_cast; omega
      have hL₁_pos : 1 ≤ ρ.restrictThresh L₁ := by omega
      have hmem₁ := hinv L₁ hL₁ hL₁_pos
      have heq : ρ.restrictLine ⟨L₁.form + ThrForm.singleLit l + ThrForm.singleLit l.negate, L₁.thresh + 1⟩ =
          ρ.restrictLine L₁ := by
        ext v
        · exact congrArg (fun f => f.pos v) hrf
        · exact congrArg (fun f => f.neg v) hrf
        · exact hth_eq
      rw [heq]
      exact ⟨[], ValidExt.nil _, by simpa using hmem₁, by simp⟩
  | sim l hL₁ =>
    rename_i f s
    have hsw : ρ.satLitWeight (f + ThrForm.singleLit l + ThrForm.singleLit l.negate) =
        ρ.satLitWeight f +
          (ρ.satLitWeight (ThrForm.singleLit l) + ρ.satLitWeight (ThrForm.singleLit l.negate)) := by
      rw [ρ.satLitWeight_add, ρ.satLitWeight_add, add_assoc]
    have hcomp_wt : ρ.satLitWeight (ThrForm.singleLit l) + ρ.satLitWeight (ThrForm.singleLit l.negate) =
        (if ρ.setsPosTrue l.var then 1 else 0) + (if ρ.setsNegTrue l.var then 1 else 0) := by
      cases l with
      | pos v => rw [ρ.satLitWeight_singleLit_pos, Literal.negate_pos, ρ.satLitWeight_singleLit_neg]; rfl
      | neg v => rw [ρ.satLitWeight_singleLit_neg, Literal.negate_neg, ρ.satLitWeight_singleLit_pos, add_comm]; rfl
    by_cases hunset : ρ.isUnset l.var
    · rcases ρ.exists_preimage_of_notMem_dom hunset.1 with ⟨i', hi'⟩
      rcases ρ.exists_preimage_of_notMem_im hunset.2 with ⟨j', hj'⟩
      have h0s := ρ.sets_sum_zero_of_unset hunset
      have hwt0 : ρ.satLitWeight (ThrForm.singleLit l) + ρ.satLitWeight (ThrForm.singleLit l.negate) = 0 := by
        rw [hcomp_wt, h0s.1, h0s.2]; rfl
      have hL₁_pos : 1 ≤ ρ.restrictThresh ⟨f + ThrForm.singleLit l + ThrForm.singleLit l.negate, s⟩ := by
        unfold restrictThresh at hLpos ⊢; dsimp only at hLpos ⊢; rw [hsw, hwt0]; push_cast; omega
      have hmem₁ := hinv _ hL₁ hL₁_pos
      have hrf_pair : ∃ l' : Literal (PHPVar m),
          ρ.restrictForm (f + ThrForm.singleLit l + ThrForm.singleLit l.negate) =
            ρ.restrictForm f + ThrForm.singleLit l' + ThrForm.singleLit l'.negate := by
        cases l with
        | pos v =>
          rcases v with ⟨i, j⟩; dsimp [Literal.var] at hi' hj'; subst hi' hj'
          refine ⟨Literal.pos (i', j'), ?_⟩
          simp [ρ.restrictForm_singleLit_pos_unset, ρ.restrictForm_singleLit_neg_unset]
        | neg v =>
          rcases v with ⟨i, j⟩; dsimp [Literal.var] at hi' hj'; subst hi' hj'
          refine ⟨Literal.neg (i', j'), ?_⟩
          simp [ρ.restrictForm_singleLit_pos_unset, ρ.restrictForm_singleLit_neg_unset]
      rcases hrf_pair with ⟨l', hrf_eq⟩
      have hth_in : ρ.restrictThresh ⟨f + ThrForm.singleLit l + ThrForm.singleLit l.negate, s⟩ =
          s - (ρ.satLitWeight f : ℤ) := by
        unfold restrictThresh; rw [hsw, hwt0]; push_cast; omega
      have hmem₁' : ⟨ρ.restrictForm f + ThrForm.singleLit l' + ThrForm.singleLit l'.negate,
          s - (ρ.satLitWeight f : ℤ)⟩ ∈ rctx := by
        have heq : ρ.restrictLine ⟨f + ThrForm.singleLit l + ThrForm.singleLit l.negate, s⟩ =
            ⟨ρ.restrictForm f + ThrForm.singleLit l' + ThrForm.singleLit l'.negate,
              s - (ρ.satLitWeight f : ℤ)⟩ := by
          ext v
          · exact congrArg (fun g => g.pos v) hrf_eq
          · exact congrArg (fun g => g.neg v) hrf_eq
          · exact hth_in
        rwa [← heq]
      have hstep_s : ThrStep (phpCNF m) rctx (ρ.restrictLine ⟨f, s - 1⟩) := by
        have hs := ThrStep.sim (F := phpCNF m) l' hmem₁'
        have hth_out : s - (ρ.satLitWeight f : ℤ) - 1 = ρ.restrictThresh ⟨f, s - 1⟩ := by
          unfold restrictThresh; dsimp only; omega
        rwa [hth_out] at hs
      exact ⟨[_], ValidExt.single hstep_s, List.mem_append_right _ (List.mem_cons_self ..),
        fun M hM => by
          simp only [List.mem_singleton] at hM; subst hM
          exact ⟨le_trans (ρ.card_posSupport_restrictForm_le _) (Nat.le_succ _),
                 le_trans (ρ.card_negHoles_restrictForm_le _) (Nat.le_succ _)⟩⟩
    · have hwt1 : ρ.satLitWeight (ThrForm.singleLit l) + ρ.satLitWeight (ThrForm.singleLit l.negate) = 1 := by
        rw [hcomp_wt]; exact ρ.sets_sum_one_of_not_unset hunset
      have hneg_var : l.negate.var = l.var := by cases l <;> rfl
      have hrf : ρ.restrictForm (f + ThrForm.singleLit l + ThrForm.singleLit l.negate) =
          ρ.restrictForm f := by
        rw [ρ.restrictForm_add, ρ.restrictForm_add, ρ.restrictForm_singleLit_set hunset,
            ρ.restrictForm_singleLit_set (by rw [hneg_var]; exact hunset), add_zero, add_zero]
      have hth_eq : ρ.restrictThresh ⟨f + ThrForm.singleLit l + ThrForm.singleLit l.negate, s⟩ =
          ρ.restrictThresh ⟨f, s - 1⟩ := by
        unfold restrictThresh; rw [hsw, hwt1]; push_cast; omega
      have hmem₁ := hinv _ hL₁ (by omega)
      have heq : ρ.restrictLine ⟨f, s - 1⟩ =
          ρ.restrictLine ⟨f + ThrForm.singleLit l + ThrForm.singleLit l.negate, s⟩ := by
        ext v
        · exact congrArg (fun g => g.pos v) hrf.symm
        · exact congrArg (fun g => g.neg v) hrf.symm
        · exact hth_eq.symm
      rw [heq]
      exact ⟨[], ValidExt.nil _, by simpa using hmem₁, by simp⟩
  | res v h1 h2 =>
    rename_i f s
    by_cases hunset : ρ.isUnset v
    · rcases ρ.exists_preimage_of_notMem_dom hunset.1 with ⟨i', hi'⟩
      rcases ρ.exists_preimage_of_notMem_im hunset.2 with ⟨j', hj'⟩
      have h0s := ρ.sets_sum_zero_of_unset hunset
      rcases v with ⟨i, j⟩; dsimp at hi' hj'; subst hi' hj'
      have hwt_p : ρ.satLitWeight (f + ThrForm.singleLit (Literal.pos (ρ.embedP i', ρ.embedH j'))) =
          ρ.satLitWeight f := by
        rw [ρ.satLitWeight_add, ρ.satLitWeight_singleLit_pos, h0s.1]; simp
      have hwt_n : ρ.satLitWeight (f + ThrForm.singleLit (Literal.neg (ρ.embedP i', ρ.embedH j'))) =
          ρ.satLitWeight f := by
        rw [ρ.satLitWeight_add, ρ.satLitWeight_singleLit_neg, h0s.2]; simp
      have hm1 := hinv _ h1 (by unfold restrictThresh at hLpos ⊢; rw [hwt_p]; exact hLpos)
      have hm2 := hinv _ h2 (by unfold restrictThresh at hLpos ⊢; rw [hwt_n]; exact hLpos)
      have hm1' : ⟨ρ.restrictForm f + ThrForm.singleLit (Literal.pos (i', j')),
          ρ.restrictThresh ⟨f, s⟩⟩ ∈ rctx := by
        have heq : ρ.restrictLine ⟨f + ThrForm.singleLit (Literal.pos (ρ.embedP i', ρ.embedH j')), s⟩ =
            ⟨ρ.restrictForm f + ThrForm.singleLit (Literal.pos (i', j')), ρ.restrictThresh ⟨f, s⟩⟩ := by
          ext u
          · simp [restrictLine, ρ.restrictForm_singleLit_pos_unset]
          · simp [restrictLine, ρ.restrictForm_singleLit_pos_unset]
          · simp [restrictLine, restrictThresh, hwt_p]
        rwa [← heq]
      have hm2' : ⟨ρ.restrictForm f + ThrForm.singleLit (Literal.neg (i', j')),
          ρ.restrictThresh ⟨f, s⟩⟩ ∈ rctx := by
        have heq : ρ.restrictLine ⟨f + ThrForm.singleLit (Literal.neg (ρ.embedP i', ρ.embedH j')), s⟩ =
            ⟨ρ.restrictForm f + ThrForm.singleLit (Literal.neg (i', j')), ρ.restrictThresh ⟨f, s⟩⟩ := by
          ext u
          · simp [restrictLine, ρ.restrictForm_singleLit_neg_unset]
          · simp [restrictLine, ρ.restrictForm_singleLit_neg_unset]
          · simp [restrictLine, restrictThresh, hwt_n]
        rwa [← heq]
      have hstep_r : ThrStep (phpCNF m) rctx (ρ.restrictLine ⟨f, s⟩) :=
        ThrStep.res (i', j') hm1' hm2'
      exact ⟨[_], ValidExt.single hstep_r, List.mem_append_right _ (List.mem_cons_self ..),
        fun M hM => by
          simp only [List.mem_singleton] at hM; subst hM
          exact ⟨le_trans (ρ.card_posSupport_restrictForm_le _) (Nat.le_succ _),
                 le_trans (ρ.card_negHoles_restrictForm_le _) (Nat.le_succ _)⟩⟩
    · by_cases hpos_t : ρ.setsPosTrue v = true
      · have hneg_f : ρ.setsNegTrue v = false := by
          cases h' : ρ.setsNegTrue v
          · rfl
          · exact ((ρ.not_setsPosTrue_and_setsNegTrue v) ⟨hpos_t, h'⟩).elim
        have heq : ρ.restrictLine ⟨f, s⟩ =
            ρ.restrictLine ⟨f + ThrForm.singleLit (Literal.neg v), s⟩ := by
          have hrf : ρ.restrictForm (f + ThrForm.singleLit (Literal.neg v)) = ρ.restrictForm f := by
            rw [ρ.restrictForm_add, ρ.restrictForm_singleLit_set (l := Literal.neg v) hunset, add_zero]
          have hwt : ρ.satLitWeight (f + ThrForm.singleLit (Literal.neg v)) = ρ.satLitWeight f := by
            rw [ρ.satLitWeight_add, ρ.satLitWeight_singleLit_neg, hneg_f]; simp
          ext u
          · exact congrArg (fun g => g.pos u) hrf.symm
          · exact congrArg (fun g => g.neg u) hrf.symm
          · simp [restrictLine, restrictThresh, hwt]
        have hm2 := hinv _ h2 (by
          have : ρ.restrictThresh ⟨f + ThrForm.singleLit (Literal.neg v), s⟩ = ρ.restrictThresh ⟨f, s⟩ :=
            congrArg ThrLine.thresh heq.symm
          omega)
        rw [heq]
        exact ⟨[], ValidExt.nil _, by simpa using hm2, by simp⟩
      · have hpos_f : ρ.setsPosTrue v = false := by
          cases h' : ρ.setsPosTrue v <;> [rfl; exact (hpos_t h').elim]
        have heq : ρ.restrictLine ⟨f, s⟩ =
            ρ.restrictLine ⟨f + ThrForm.singleLit (Literal.pos v), s⟩ := by
          have hrf : ρ.restrictForm (f + ThrForm.singleLit (Literal.pos v)) = ρ.restrictForm f := by
            rw [ρ.restrictForm_add, ρ.restrictForm_singleLit_set (l := Literal.pos v) hunset, add_zero]
          have hwt : ρ.satLitWeight (f + ThrForm.singleLit (Literal.pos v)) = ρ.satLitWeight f := by
            rw [ρ.satLitWeight_add, ρ.satLitWeight_singleLit_pos, hpos_f]; simp
          ext u
          · exact congrArg (fun g => g.pos u) hrf.symm
          · exact congrArg (fun g => g.neg u) hrf.symm
          · simp [restrictLine, restrictThresh, hwt]
        have hm1 := hinv _ h1 (by
          have : ρ.restrictThresh ⟨f + ThrForm.singleLit (Literal.pos v), s⟩ = ρ.restrictThresh ⟨f, s⟩ :=
            congrArg ThrLine.thresh heq.symm
          omega)
        rw [heq]
        exact ⟨[], ValidExt.nil _, by simpa using hm1, by simp⟩
  | cl hL₁ hC =>
    rename_i L₁ C
    set c := ρ.satLitWeight (ThrForm.ofClause C)
    have hsw : ρ.satLitWeight (L₁.form + ThrForm.ofClause C) = ρ.satLitWeight L₁.form + c :=
      ρ.satLitWeight_add _ _
    have hth_rel : ρ.restrictThresh ⟨L₁.form + ThrForm.ofClause C, L₁.thresh + 1⟩ =
        ρ.restrictThresh L₁ + 1 - (c : ℤ) := by
      unfold restrictThresh; rw [hsw]; push_cast; omega
    by_cases hc0 : c = 0
    · rcases ρ.restrict_clause_of_satWeight_zero hC hc0 with ⟨C', hC', hrfC⟩
      by_cases h1 : 1 ≤ ρ.restrictThresh L₁
      · have hmem₁ := hinv L₁ hL₁ h1
        have hstep_c : ThrStep (phpCNF m) rctx
            (ρ.restrictLine ⟨L₁.form + ThrForm.ofClause C, L₁.thresh + 1⟩) := by
          have hcl := ThrStep.cl hmem₁ hC'
          have heq : (⟨(ρ.restrictLine L₁).form + ThrForm.ofClause C', (ρ.restrictLine L₁).thresh + 1⟩ :
              ThrLine (PHPVar m)) =
              ρ.restrictLine ⟨L₁.form + ThrForm.ofClause C, L₁.thresh + 1⟩ := by
            ext v
            · simp [restrictLine, hrfC]
            · simp [restrictLine, hrfC]
            · dsimp [restrictLine]; omega
          rwa [heq] at hcl
        exact ⟨[_], ValidExt.single hstep_c, List.mem_append_right _ (List.mem_cons_self ..),
          fun M hM => by
            simp only [List.mem_singleton] at hM; subst hM
            exact ⟨le_trans (ρ.card_posSupport_restrictForm_le _) (Nat.le_succ _),
                   le_trans (ρ.card_negHoles_restrictForm_le _) (Nat.le_succ _)⟩⟩
      · have hth1 : ρ.restrictThresh ⟨L₁.form + ThrForm.ofClause C, L₁.thresh + 1⟩ = 1 := by omega
        let Lcl : ThrLine (PHPVar m) := ⟨0 + ThrForm.ofClause C', 1⟩
        have hstep_cl : ThrStep (phpCNF m) rctx Lcl := by
          have hcl := ThrStep.cl hzero hC'
          simpa [ThrLine.zero, Lcl] using hcl
        have hw := weakAddForm_spec (phpCNF m) (rctx ++ [Lcl]) Lcl
          (List.mem_append_right _ (List.mem_cons_self ..)) (ρ.restrictForm L₁.form)
        have hfeq : Lcl.form + ρ.restrictForm L₁.form =
            ρ.restrictForm (L₁.form + ThrForm.ofClause C) := by
          rw [ρ.restrictForm_add, hrfC]; dsimp [Lcl]; abel
        have hfinal_eq : (⟨Lcl.form + ρ.restrictForm L₁.form, Lcl.thresh⟩ : ThrLine (PHPVar m)) =
            ρ.restrictLine ⟨L₁.form + ThrForm.ofClause C, L₁.thresh + 1⟩ := by
          ext v
          · exact congrArg (fun g => g.pos v) hfeq
          · exact congrArg (fun g => g.neg v) hfeq
          · exact hth1.symm
        refine ⟨Lcl :: weakAddForm Lcl (ρ.restrictForm L₁.form), ⟨hstep_cl, hw.1⟩, ?_, ?_⟩
        · rw [← hfinal_eq]; simpa [List.append_assoc] using hw.2.1
        · intro M hM
          simp only [List.mem_cons] at hM
          rcases hM with rfl | hrest
          · have hle : Lcl.form.Le (ρ.restrictForm (L₁.form + ThrForm.ofClause C)) := by
              rw [← hfeq]; exact ThrForm.le_add_right _ _
            exact ⟨le_trans (Finset.card_le_card (posSupport_mono hle))
                     (le_trans (ρ.card_posSupport_restrictForm_le _) (Nat.le_succ _)),
                   le_trans (Finset.card_le_card (negHoles_mono hle))
                     (le_trans (ρ.card_negHoles_restrictForm_le _) (Nat.le_succ _))⟩
          · have hbd := hw.2.2 M hrest
            rw [hfeq] at hbd
            exact ⟨le_trans hbd.1 (le_trans (ρ.card_posSupport_restrictForm_le _) (Nat.le_succ _)),
                   le_trans hbd.2 (le_trans (ρ.card_negHoles_restrictForm_le _) (Nat.le_succ _))⟩
    · have hc1 : 1 ≤ c := Nat.pos_of_ne_zero hc0
      have hL₁_pos : 1 ≤ ρ.restrictThresh L₁ := by omega
      have hmem₁ := hinv L₁ hL₁ hL₁_pos
      have hw := weakAddForm_spec (phpCNF m) rctx (ρ.restrictLine L₁) hmem₁
        (ρ.restrictForm (ThrForm.ofClause C))
      let Lmid : ThrLine (PHPVar m) :=
        ⟨ρ.restrictForm (L₁.form + ThrForm.ofClause C), ρ.restrictThresh L₁⟩
      have hmid_eq : (⟨(ρ.restrictLine L₁).form + ρ.restrictForm (ThrForm.ofClause C),
          (ρ.restrictLine L₁).thresh⟩ : ThrLine (PHPVar m)) = Lmid := by
        ext v <;> simp [restrictLine, Lmid]
      have hmid_mem : Lmid ∈ rctx ++ weakAddForm (ρ.restrictLine L₁) (ρ.restrictForm (ThrForm.ofClause C)) := by
        rw [← hmid_eq]; exact hw.2.1
      have hd := dropManyExt_spec (phpCNF m) z _ hmid_mem (c - 1)
      have hfinal_eq : (⟨Lmid.form, Lmid.thresh - ((c - 1 : ℕ) : ℤ)⟩ : ThrLine (PHPVar m)) =
          ρ.restrictLine ⟨L₁.form + ThrForm.ofClause C, L₁.thresh + 1⟩ := by
        ext v
        · rfl
        · rfl
        · dsimp [Lmid, restrictLine]; omega
      refine ⟨weakAddForm (ρ.restrictLine L₁) (ρ.restrictForm (ThrForm.ofClause C)) ++
          dropManyExt z Lmid (c - 1),
          ValidExt.append hw.1 hd.1, ?_, ?_⟩
      · rw [← hfinal_eq, ← List.append_assoc]; exact hd.2.1
      · intro M hM
        simp only [List.mem_append] at hM
        rcases hM with h1 | h2
        · have hbd := hw.2.2 M h1
          have hfeq : (ρ.restrictLine L₁).form + ρ.restrictForm (ThrForm.ofClause C) =
              ρ.restrictForm (L₁.form + ThrForm.ofClause C) := rfl
          rw [hfeq] at hbd
          exact ⟨le_trans hbd.1 (le_trans (ρ.card_posSupport_restrictForm_le _) (Nat.le_succ _)),
                 le_trans hbd.2 (le_trans (ρ.card_negHoles_restrictForm_le _) (Nat.le_succ _))⟩
        · have hbd := hd.2.2 M h2
          exact ⟨le_trans hbd.1 (Nat.add_le_add_right (ρ.card_posSupport_restrictForm_le _) 1),
                 le_trans hbd.2 (Nat.add_le_add_right (ρ.card_negHoles_restrictForm_le _) 1)⟩

end PartialMatching

/-- **Lemma 2 (Restriction of `ThrRes` Proofs under Partial Matchings, `PROOF.md` L64–78):**
For any partial matching `ρ` between `Fin (n + 1)` and `Fin n` leaving `m ≥ 1` unset holes,
every `ThrRes` refutation `π` of `PHP^{n+1}_n` restricts to a valid `ThrRes` refutation `π'`
of `PHP^{m+1}_m` such that every line `L' ∈ π'.lines` is either `0 ≥ 0`, or satisfies
`|S⁺(L')| ≤ |S⁺(L)| + 1` and `|H⁻(L')| ≤ |H⁻(L)| + 1` for some line `L ∈ π.lines` with
`s_ρ(L) ≥ 1`. -/
theorem lemma2_restriction {n m : ℕ} (hm : 1 ≤ m) (ρ : PartialMatching n m)
    (π : ThrProof (phpCNF n)) (href : π.IsRefutation) :
    ∃ π' : ThrProof (phpCNF m),
      π'.IsRefutation ∧
      ∀ L' ∈ π'.lines, ρ.LineControlled π.lines L' := by
  have hind : ∀ (k : ℕ), k ≤ π.lines.length →
      ∃ π' : ThrProof (phpCNF m),
        (∀ M ∈ π.lines.take k, 1 ≤ ρ.restrictThresh M → ρ.restrictLine M ∈ π'.lines) ∧
        (∀ L' ∈ π'.lines, ρ.LineControlled (π.lines.take k) L') := by
    intro k
    induction k with
    | zero =>
      intro _
      refine ⟨ThrProof.base (phpCNF m), by simp, ?_⟩
      intro L' hL'
      simp only [ThrProof.base, List.mem_singleton] at hL'
      exact Or.inl hL'
    | succ k ih =>
      intro hk
      rcases ih (by omega) with ⟨πk, hinv_k, hctrl_k⟩
      have hk_lt : k < π.lines.length := by omega
      have htake_succ : π.lines.take (k + 1) = π.lines.take k ++ [π.lines[k]'hk_lt] :=
        List.take_succ_eq_append_getElem hk_lt
      let L := π.lines[k]'hk_lt
      by_cases hLpos : 1 ≤ ρ.restrictThresh L
      · have hkpos : 0 < k := by
          by_contra h0
          have hk0 : k = 0 := by omega
          have hL0 : L = ThrLine.zero := by
            dsimp [L]; subst hk0; exact π.source_zero
          rw [hL0] at hLpos
          simp [PartialMatching.restrictThresh, ThrLine.zero] at hLpos
        have hstep := π.step_valid k hk_lt hkpos
        rcases ρ.simulate_step hm hstep πk.lines πk.zero_mem hinv_k hLpos with
          ⟨ext, hval, hmemL, hbd⟩
        refine ⟨πk.appendExt ext hval, ?_, ?_⟩
        · intro M hM hMpos
          rw [htake_succ, List.mem_append, List.mem_singleton] at hM
          rcases hM with hprev | rfl
          · exact List.mem_append_left _ (hinv_k M hprev hMpos)
          · exact hmemL
        · intro L' hL'
          simp only [ThrProof.appendExt, List.mem_append] at hL'
          rcases hL' with hprev | hnew
          · exact ρ.lineControlled_mono
              (fun x hx => by rw [htake_succ]; exact List.mem_append_left _ hx) (hctrl_k L' hprev)
          · rcases hbd L' hnew with ⟨h1, h2⟩
            exact Or.inr ⟨L, by rw [htake_succ]; exact List.mem_append_right _ (List.mem_cons_self ..),
              hLpos, h1, h2⟩
      · refine ⟨πk, ?_, ?_⟩
        · intro M hM hMpos
          rw [htake_succ, List.mem_append, List.mem_singleton] at hM
          rcases hM with hprev | rfl
          · exact hinv_k M hprev hMpos
          · exact (hLpos hMpos).elim
        · intro L' hL'
          exact ρ.lineControlled_mono
            (fun x hx => by rw [htake_succ]; exact List.mem_append_left _ hx) (hctrl_k L' hL')
  rcases hind π.lines.length le_rfl with ⟨π', hinv, hctrl⟩
  rw [List.take_length] at hinv hctrl
  refine ⟨π', ?_, hctrl⟩
  have hbot_pos : 1 ≤ ρ.restrictThresh ThrLine.bot := by
    simp [PartialMatching.restrictThresh, ThrLine.bot]
  have hbot_eq : ρ.restrictLine ThrLine.bot = ThrLine.bot := by
    ext v <;> simp [PartialMatching.restrictLine, PartialMatching.restrictForm,
      PartialMatching.restrictThresh, ThrLine.bot]
  unfold ThrProof.IsRefutation
  rw [← hbot_eq]
  exact hinv ThrLine.bot href hbot_pos

/-! ## Section 6: Part 2 Structural Core — Lemma 3 (Semantic Complexity) & Heavy-Line Survival -/

/-- Truth assignment `α` satisfies all hole clauses of `PHP^{m+1}_m`. -/
def SatHoles (m : ℕ) (α : PHPVar m → Bool) : Prop :=
  ∀ (i i' : Fin (m + 1)) (j : Fin m), i ≠ i' → (holeClause m i i' j).Sat α

/-- Truth assignment `α` satisfies pigeon clause `C_i` of `PHP^{m+1}_m`. -/
def SatPigeon (m : ℕ) (i : Fin (m + 1)) (α : PHPVar m → Bool) : Prop :=
  (pigeonClause m i).Sat α

lemma satHoles_iff (m : ℕ) (α : PHPVar m → Bool) :
    SatHoles m α ↔ ∀ (i i' : Fin (m + 1)) (j : Fin m), i ≠ i' → α (i, j) = true → α (i', j) = false := by
  constructor
  · intro h i i' j hne h1
    rcases h i i' j hne with ⟨l, hl, hsat⟩
    simp only [holeClause, Finset.mem_insert, Finset.mem_singleton] at hl
    rcases hl with rfl | rfl
    · simp [Literal.eval, h1] at hsat
    · simp only [Literal.eval, Bool.not_eq_true'] at hsat; exact hsat
  · intro h i i' j hne
    by_cases h1 : α (i, j) = true
    · exact ⟨Literal.neg (i', j), by simp [holeClause], by simp [Literal.eval, h i i' j hne h1]⟩
    · have hf : α (i, j) = false := by cases h' : α (i, j) <;> [rfl; exact (h1 h').elim]
      exact ⟨Literal.neg (i, j), by simp [holeClause], by simp [Literal.eval, hf]⟩

lemma satPigeon_iff (m : ℕ) (i : Fin (m + 1)) (α : PHPVar m → Bool) :
    SatPigeon m i α ↔ ∃ j : Fin m, α (i, j) = true := by
  unfold SatPigeon Clause.Sat pigeonClause
  simp only [Finset.mem_image, Finset.mem_univ, true_and]
  constructor
  · rintro ⟨_, ⟨j, rfl⟩, h⟩; exact ⟨j, h⟩
  · rintro ⟨j, h⟩; exact ⟨Literal.pos (i, j), ⟨j, rfl⟩, h⟩

/-- `Holes_m ∧ ⋀_{i ∈ I} C_i ⊨ L` (`PROOF.md` L82). -/
def EntailsFrom (m : ℕ) (I : Finset (Fin (m + 1))) (L : ThrLine (PHPVar m)) : Prop :=
  ∀ α : PHPVar m → Bool, SatHoles m α → (∀ i ∈ I, SatPigeon m i α) → L.Sat α

lemma entailsFrom_univ (m : ℕ) (L : ThrLine (PHPVar m)) : EntailsFrom m Finset.univ L := by
  intro α hH hP
  have hcho : ∀ i : Fin (m + 1), ∃ j : Fin m, α (i, j) = true := fun i =>
    (satPigeon_iff m i α).mp (hP i (Finset.mem_univ i))
  classical
  let f : Fin (m + 1) → Fin m := fun i => Classical.choose (hcho i)
  have hf_inj : Function.Injective f := by
    intro i₁ i₂ hEq
    by_contra hne
    have h1 : α (i₁, f i₁) = true := Classical.choose_spec (hcho i₁)
    have h2 : α (i₂, f i₁) = true := by rw [hEq]; exact Classical.choose_spec (hcho i₂)
    have hfalse := (satHoles_iff m α).mp hH i₁ i₂ (f i₁) hne h1
    rw [h2] at hfalse; cases hfalse
  have hcard := Fintype.card_le_of_injective f hf_inj
  simp at hcard

/-- Semantic complexity `μ_m(L)` (`PROOF.md` L81): minimum size `|I|` of a subset of pigeons
`I ⊆ Fin (m + 1)` such that `Holes_m ∧ ⋀_{i ∈ I} C_i ⊨ L`. -/
noncomputable def semComplexity (m : ℕ) (L : ThrLine (PHPVar m)) : ℕ :=
  sInf { k : ℕ | ∃ I : Finset (Fin (m + 1)), I.card = k ∧ EntailsFrom m I L }

lemma semComplexity_nonempty (m : ℕ) (L : ThrLine (PHPVar m)) :
    { k : ℕ | ∃ I : Finset (Fin (m + 1)), I.card = k ∧ EntailsFrom m I L }.Nonempty :=
  ⟨m + 1, Finset.univ, by simp, entailsFrom_univ m L⟩

lemma semComplexity_le (m : ℕ) {I : Finset (Fin (m + 1))} {L : ThrLine (PHPVar m)}
    (h : EntailsFrom m I L) : semComplexity m L ≤ I.card :=
  Nat.sInf_le ⟨I, rfl, h⟩

lemma exists_min_entails (m : ℕ) (L : ThrLine (PHPVar m)) :
    ∃ I : Finset (Fin (m + 1)), I.card = semComplexity m L ∧ EntailsFrom m I L :=
  Nat.sInf_mem (semComplexity_nonempty m L)

lemma semComplexity_zero (m : ℕ) : semComplexity m ThrLine.zero = 0 := by
  apply Nat.eq_zero_of_le_zero
  exact le_trans (semComplexity_le m (I := ∅) (fun α _ _ => by simp [ThrLine.Sat, ThrLine.zero]))
    (by simp)

lemma semComplexity_of_thresh_le_zero (m : ℕ) {L : ThrLine (PHPVar m)} (h : L.thresh ≤ 0) :
    semComplexity m L = 0 := by
  apply Nat.eq_zero_of_le_zero
  refine le_trans (semComplexity_le m (I := ∅) (fun α _ _ => ?_)) (by simp)
  unfold ThrLine.Sat; omega

lemma semComplexity_bot (m : ℕ) : semComplexity m ThrLine.bot = m + 1 := by
  apply le_antisymm
  · exact le_trans (semComplexity_le m (I := Finset.univ) (entailsFrom_univ m _)) (by simp)
  · rcases exists_min_entails m ThrLine.bot with ⟨I, hcard, hent⟩
    by_contra hlt
    have hle : I.card ≤ m := by omega
    classical
    let eI : I ≃ Fin I.card := Fintype.equivFinOfCardEq (Fintype.card_coe I)
    let f : Fin (m + 1) → Option (Fin m) := fun i =>
      if hi : i ∈ I then some ⟨(eI ⟨i, hi⟩).val, lt_of_lt_of_le (eI ⟨i, hi⟩).isLt hle⟩ else none
    let α : PHPVar m → Bool := fun v => f v.1 == some v.2
    have hH : SatHoles m α := by
      rw [satHoles_iff]
      intro i i' j hne h1
      have hf1 : f i = some j := by simpa [α] using h1
      by_cases hf2 : f i' = some j
      · simp only [f] at hf1 hf2
        split_ifs at hf1 with hi1
        split_ifs at hf2 with hi2
        have hval : (eI ⟨i, hi1⟩).val = (eI ⟨i', hi2⟩).val := by
          have h1' := Option.some.inj hf1
          have h2' := Option.some.inj hf2
          have := congrArg Fin.val (h1'.trans h2'.symm)
          simpa using this
        have heq : (⟨i, hi1⟩ : I) = ⟨i', hi2⟩ := eI.injective (Fin.ext hval)
        exact (hne (congrArg Subtype.val heq)).elim
      · simp [α, hf2]
    have hP : ∀ i ∈ I, SatPigeon m i α := by
      intro i hi
      rw [satPigeon_iff]
      refine ⟨⟨(eI ⟨i, hi⟩).val, lt_of_lt_of_le (eI ⟨i, hi⟩).isLt hle⟩, ?_⟩
      simp [α, f, hi]
    have hbot : ThrLine.bot.Sat α := hent α hH hP
    unfold ThrLine.Sat ThrLine.bot at hbot
    simp at hbot

/-- **Lemma 3(2) (`PROOF.md` L85):** How `semComplexity` changes across every `ThrRes` rule. -/
lemma semComplexity_step {m : ℕ} {ctx : List (ThrLine (PHPVar m))} {L : ThrLine (PHPVar m)}
    (hstep : ThrStep (phpCNF m) ctx L) :
    (∃ L₁ ∈ ctx, semComplexity m L ≤ semComplexity m L₁ + 1) ∨
    (∃ L₁ ∈ ctx, ∃ L₂ ∈ ctx, semComplexity m L ≤ semComplexity m L₁ + semComplexity m L₂) := by
  cases hstep with
  | weak l hL₁ =>
    rename_i L₁
    left; refine ⟨L₁, hL₁, ?_⟩
    rcases exists_min_entails m L₁ with ⟨I, hcard, hent⟩
    have hent' : EntailsFrom m I ⟨L₁.form + ThrForm.singleLit l, L₁.thresh⟩ := by
      intro α hH hP
      have h1 := hent α hH hP
      unfold ThrLine.Sat at h1 ⊢; rw [ThrForm.eval_add]; push_cast; omega
    exact le_trans (semComplexity_le m hent') (by omega)
  | intro l hL₁ =>
    rename_i L₁
    left; refine ⟨L₁, hL₁, ?_⟩
    rcases exists_min_entails m L₁ with ⟨I, hcard, hent⟩
    have hent' : EntailsFrom m I
        ⟨L₁.form + ThrForm.singleLit l + ThrForm.singleLit l.negate, L₁.thresh + 1⟩ := by
      intro α hH hP
      have h1 := hent α hH hP
      unfold ThrLine.Sat at h1 ⊢; rw [add_assoc, ThrForm.eval_add, ThrForm.eval_comp_pair]; push_cast; omega
    exact le_trans (semComplexity_le m hent') (by omega)
  | sim l hL₁ =>
    rename_i f s
    left; refine ⟨_, hL₁, ?_⟩
    rcases exists_min_entails m ⟨f + ThrForm.singleLit l + ThrForm.singleLit l.negate, s⟩ with
      ⟨I, hcard, hent⟩
    have hent' : EntailsFrom m I ⟨f, s - 1⟩ := by
      intro α hH hP
      have h1 := hent α hH hP
      unfold ThrLine.Sat at h1 ⊢
      dsimp only at h1 ⊢
      rw [add_assoc, ThrForm.eval_add, ThrForm.eval_comp_pair] at h1; push_cast at h1; omega
    exact le_trans (semComplexity_le m hent') (by omega)
  | cl hL₁ hC =>
    rename_i L₁ C
    left; refine ⟨L₁, hL₁, ?_⟩
    rcases exists_min_entails m L₁ with ⟨I, hcard, hent⟩
    rcases hC with ⟨i, rfl⟩ | ⟨i₁, i₂, j, hne, rfl⟩
    · have hent' : EntailsFrom m (insert i I) ⟨L₁.form + ThrForm.ofClause (pigeonClause m i), L₁.thresh + 1⟩ := by
        intro α hH hP
        have h1 := hent α hH (fun r hr => hP r (Finset.mem_insert_of_mem hr))
        have h2 : 1 ≤ (ThrForm.ofClause (pigeonClause m i)).eval α :=
          ThrForm.eval_ofClause_pos (hP i (Finset.mem_insert_self ..))
        unfold ThrLine.Sat at h1 ⊢; rw [ThrForm.eval_add]; push_cast; omega
      exact le_trans (semComplexity_le m hent') (by
        have := Finset.card_insert_le i I; omega)
    · have hent' : EntailsFrom m I ⟨L₁.form + ThrForm.ofClause (holeClause m i₁ i₂ j), L₁.thresh + 1⟩ := by
        intro α hH hP
        have h1 := hent α hH hP
        have h2 : 1 ≤ (ThrForm.ofClause (holeClause m i₁ i₂ j)).eval α :=
          ThrForm.eval_ofClause_pos (hH i₁ i₂ j hne)
        unfold ThrLine.Sat at h1 ⊢; rw [ThrForm.eval_add]; push_cast; omega
      exact le_trans (semComplexity_le m hent') (by omega)
  | res v h1 h2 =>
    rename_i f s
    right; refine ⟨_, h1, _, h2, ?_⟩
    rcases exists_min_entails m ⟨f + ThrForm.singleLit (Literal.pos v), s⟩ with ⟨I₁, hc1, he1⟩
    rcases exists_min_entails m ⟨f + ThrForm.singleLit (Literal.neg v), s⟩ with ⟨I₂, hc2, he2⟩
    have hent' : EntailsFrom m (I₁ ∪ I₂) ⟨f, s⟩ := by
      intro α hH hP
      have hs1 := he1 α hH (fun r hr => hP r (Finset.mem_union_left _ hr))
      have hs2 := he2 α hH (fun r hr => hP r (Finset.mem_union_right _ hr))
      unfold ThrLine.Sat at hs1 hs2 ⊢
      rw [ThrForm.eval_add, ThrForm.eval_singleLit] at hs1 hs2
      cases hv : α v
      · simp [Literal.eval, hv] at hs1; exact hs1
      · simp [Literal.eval, hv] at hs2; exact hs2
    exact le_trans (semComplexity_le m hent') (by
      have := Finset.card_union_le I₁ I₂; omega)

/-- **Lemma 3(3) (`PROOF.md` L86):** Every `ThrRes` refutation of `PHP^{m+1}_m` (`m ≥ 10`)
contains a line `L*` with `1 ≤ L*.thresh` and `m / 5 ≤ μ_m(L*) < 2m / 5`. -/
theorem lemma3_exists_medium_line {m : ℕ} (hm : 10 ≤ m)
    (π : ThrProof (phpCNF m)) (href : π.IsRefutation) :
    ∃ L ∈ π.lines, 1 ≤ L.thresh ∧ m ≤ 5 * semComplexity m L ∧ 5 * semComplexity m L < 2 * m := by
  have hex : ∃ k : ℕ, ∃ hk : k < π.lines.length, m ≤ 5 * semComplexity m (π.lines[k]'hk) := by
    unfold ThrProof.IsRefutation at href
    rw [List.mem_iff_getElem] at href
    rcases href with ⟨k, hk, hEq⟩
    refine ⟨k, hk, ?_⟩
    rw [hEq, semComplexity_bot]
    omega
  classical
  let k := Nat.find hex
  have hk_spec : ∃ hk : k < π.lines.length, m ≤ 5 * semComplexity m (π.lines[k]'hk) := Nat.find_spec hex
  rcases hk_spec with ⟨hk, hge⟩
  have hmin : ∀ j < k, ∀ hj : j < π.lines.length, 5 * semComplexity m (π.lines[j]'hj) < m := by
    intro j hj hjlen
    by_contra hnot
    exact Nat.find_min hex hj ⟨hjlen, not_lt.mp hnot⟩
  have hkpos : 0 < k := by
    by_contra h0
    have hk0 : k = 0 := by omega
    have h0' : π.lines[k]'hk = ThrLine.zero := by simpa only [hk0] using π.source_zero
    rw [h0', semComplexity_zero] at hge
    omega
  have hlt : 5 * semComplexity m (π.lines[k]'hk) < 2 * m := by
    rcases semComplexity_step (π.step_valid k hk hkpos) with ⟨L₁, hL₁, hle⟩ | ⟨L₁, hL₁, L₂, hL₂, hle⟩
    · rw [List.mem_iff_getElem] at hL₁
      rcases hL₁ with ⟨j, hj, rfl⟩
      have hj_lt_k : j < k := lt_of_lt_of_le (by rwa [List.length_take] at hj) (Nat.min_le_left _ _)
      have hj_len : j < π.lines.length := lt_trans hj_lt_k hk
      have hget : (π.lines.take k)[j]'hj = π.lines[j]'hj_len := List.getElem_take
      rw [hget] at hle
      have h1 := hmin j hj_lt_k hj_len
      omega
    · rw [List.mem_iff_getElem] at hL₁ hL₂
      rcases hL₁ with ⟨j₁, hj₁, rfl⟩
      rcases hL₂ with ⟨j₂, hj₂, rfl⟩
      have hj1_lt_k : j₁ < k := lt_of_lt_of_le (by rwa [List.length_take] at hj₁) (Nat.min_le_left _ _)
      have hj2_lt_k : j₂ < k := lt_of_lt_of_le (by rwa [List.length_take] at hj₂) (Nat.min_le_left _ _)
      have hj1_len : j₁ < π.lines.length := lt_trans hj1_lt_k hk
      have hj2_len : j₂ < π.lines.length := lt_trans hj2_lt_k hk
      have hget1 : (π.lines.take k)[j₁]'hj₁ = π.lines[j₁]'hj1_len := List.getElem_take
      have hget2 : (π.lines.take k)[j₂]'hj₂ = π.lines[j₂]'hj2_len := List.getElem_take
      rw [hget1, hget2] at hle
      have h1 := hmin j₁ hj1_lt_k hj1_len
      have h2 := hmin j₂ hj2_lt_k hj2_len
      omega
  have hthresh : 1 ≤ (π.lines[k]'hk).thresh := by
    by_contra hle0
    have h0 := semComplexity_of_thresh_le_zero m (by omega : (π.lines[k]'hk).thresh ≤ 0)
    rw [h0] at hge; omega
  exact ⟨π.lines[k]'hk, List.getElem_mem hk, hthresh, hge, hlt⟩

/-- **Lemma 3(4) (Medium-Complexity Structural Lemma, `PROOF.md` L87–98):**
Any line `L` over `PHP^{m+1}_m` with `m / 5 ≤ μ_m(L) < 2m / 5` and `|H⁻(L)| < m / 5`
satisfies `25 * |S⁺(L)| ≥ 2 * m^2` (i.e., `|S⁺(L)| ≥ 2m² / 25`). -/
theorem lemma3_structural {m : ℕ} {L : ThrLine (PHPVar m)}
    (hge : m ≤ 5 * semComplexity m L)
    (hlt : 5 * semComplexity m L < 2 * m)
    (hHneg : 5 * (negHoles L.form).card < m) :
    2 * m ^ 2 ≤ 25 * (posSupport L.form).card := by
  classical
  rcases exists_min_entails m L with ⟨I, hIcard, hIent⟩
  have hper_pigeon : ∀ i₀ ∈ I,
      2 * m ≤ 5 * (Finset.univ.filter (fun j : Fin m => (i₀, j) ∈ posSupport L.form)).card := by
    intro i₀ hi₀
    have hnot_ent : ¬ EntailsFrom m (I.erase i₀) L := by
      intro hent'
      have hle := semComplexity_le m hent'
      have hcard_erase : (I.erase i₀).card = I.card - 1 := Finset.card_erase_of_mem hi₀
      have hIpos : 1 ≤ I.card := Finset.card_pos.mpr ⟨i₀, hi₀⟩
      omega
    unfold EntailsFrom at hnot_ent
    push Not at hnot_ent
    rcases hnot_ent with ⟨α, hHα, hPα, hnotSat⟩
    have hchoose : ∀ i : { i // i ∈ I.erase i₀ }, ∃ j : Fin m, α (i.1, j) = true := fun i =>
      (satPigeon_iff m i.1 α).mp (hPα i.1 i.2)
    let jOf : Fin (m + 1) → Option (Fin m) := fun i =>
      if hi : i ∈ I.erase i₀ then some (Classical.choose (hchoose ⟨i, hi⟩)) else none
    let αStar : PHPVar m → Bool := fun v =>
      if v.2 ∈ negHoles L.form ∨ jOf v.1 = some v.2 then α v else false
    have hαStar_le : ∀ v, αStar v = true → α v = true := by
      intro v hv
      dsimp only [αStar] at hv
      split_ifs at hv
      exact hv
    have hHStar : SatHoles m αStar := by
      rw [satHoles_iff]
      intro i i' j hne h1
      have h1' := hαStar_le (i, j) h1
      have hf := (satHoles_iff m α).mp hHα i i' j hne h1'
      dsimp only [αStar]
      split_ifs <;> [exact hf; rfl]
    have hPStar : ∀ i ∈ I.erase i₀, SatPigeon m i αStar := by
      intro i hi
      rw [satPigeon_iff]
      let j := Classical.choose (hchoose ⟨i, hi⟩)
      have hj_true : α (i, j) = true := Classical.choose_spec (hchoose ⟨i, hi⟩)
      refine ⟨j, ?_⟩
      have hcond : j ∈ negHoles L.form ∨ jOf i = some j :=
        Or.inr (by dsimp only [jOf]; split_ifs; rfl)
      simp only [αStar, hcond, ↓reduceIte, hj_true]
    have heval_le : L.form.eval αStar ≤ L.form.eval α := by
      unfold ThrForm.eval
      refine Finset.sum_le_sum fun v _ => ?_
      cases h1 : αStar v
      · cases h2 : α v
        · simp
        · have hv_not : ¬ (v.2 ∈ negHoles L.form ∨ jOf v.1 = some v.2) := by
            intro hcond
            have : αStar v = α v := by simp only [αStar, hcond, ↓reduceIte]
            rw [h1, h2] at this; cases this
          have hneg0 : L.form.neg v = 0 := by
            by_contra hne0
            have hmem : v.2 ∈ negHoles L.form :=
              mem_negHoles.mpr ⟨v.1, by rcases v with ⟨a, b⟩; dsimp at hne0 ⊢; omega⟩
            exact hv_not (Or.inl hmem)
          simp [hneg0]
      · have h2 := hαStar_le v h1
        simp [h2]
    have hnotSatStar : ¬ L.Sat αStar := by
      unfold ThrLine.Sat at hnotSat ⊢
      omega
    let occ : Finset (Fin m) :=
      negHoles L.form ∪ (I.erase i₀).attach.image (fun i => Classical.choose (hchoose i))
    have hocc_card : occ.card ≤ (negHoles L.form).card + (I.card - 1) := by
      calc occ.card
          ≤ (negHoles L.form).card + ((I.erase i₀).attach.image _).card := Finset.card_union_le _ _
        _ ≤ (negHoles L.form).card + (I.erase i₀).attach.card := Nat.add_le_add_left Finset.card_image_le _
        _ = (negHoles L.form).card + (I.erase i₀).card := by rw [Finset.card_attach]
        _ = (negHoles L.form).card + (I.card - 1) := by rw [Finset.card_erase_of_mem hi₀]
    have hempty_card : 2 * m ≤ 5 * (Finset.univ \ occ).card := by
      have hsdiff : (Finset.univ \ occ).card = m - occ.card := by
        rw [Finset.card_sdiff_of_subset (Finset.subset_univ _), Finset.card_univ, Fintype.card_fin]
      have hIpos : 1 ≤ I.card := Finset.card_pos.mpr ⟨i₀, hi₀⟩
      omega
    have hsub : Finset.univ \ occ ⊆ Finset.univ.filter (fun j : Fin m => (i₀, j) ∈ posSupport L.form) := by
      intro j hj
      have hj_not : j ∉ occ := (Finset.mem_sdiff.mp hj).2
      have hj_empty : ∀ i : Fin (m + 1), αStar (i, j) = false := by
        intro i
        dsimp only [αStar]
        have hnot1 : j ∉ negHoles L.form := fun h => hj_not (Finset.mem_union_left _ h)
        have hnot2 : jOf i ≠ some j := by
          intro hEq
          simp only [jOf] at hEq
          split_ifs at hEq with hi
          have hj_eq := Option.some.inj hEq
          apply hj_not
          apply Finset.mem_union_right
          exact Finset.mem_image.mpr ⟨⟨i, hi⟩, Finset.mem_attach _ _, hj_eq⟩
        simp [hnot1, hnot2]
      let αj : PHPVar m → Bool := Function.update αStar (i₀, j) true
      have hHj : SatHoles m αj := by
        rw [satHoles_iff]
        intro a b h hne h1
        by_cases ha : (a, h) = (i₀, j)
        · rcases Prod.mk.inj ha with ⟨rfl, rfl⟩
          have hne_pair : (b, h) ≠ (a, h) := fun eq => hne (Prod.mk.inj eq).1.symm
          simp [αj, Function.update_of_ne hne_pair, hj_empty b]
        · have h1' : αStar (a, h) = true := by simpa [αj, Function.update_of_ne ha] using h1
          have hbh : (b, h) ≠ (i₀, j) := by
            intro eq; rcases Prod.mk.inj eq with ⟨rfl, rfl⟩
            have := hj_empty a; rw [h1'] at this; cases this
          simp [αj, Function.update_of_ne hbh, (satHoles_iff m αStar).mp hHStar a b h hne h1']
      have hPj : ∀ i ∈ I, SatPigeon m i αj := by
        intro i hi
        by_cases heq : i = i₀
        · subst heq
          rw [satPigeon_iff]
          exact ⟨j, by simp [αj]⟩
        · rcases (satPigeon_iff m i αStar).mp (hPStar i (Finset.mem_erase.mpr ⟨heq, hi⟩)) with ⟨h, hh⟩
          rw [satPigeon_iff]
          refine ⟨h, ?_⟩
          have hne_pair : (i, h) ≠ (i₀, j) := fun eq => heq (Prod.mk.inj eq).1
          simp [αj, Function.update_of_ne hne_pair, hh]
      have hSatj : L.Sat αj := hIent αj hHj hPj
      have heval_diff : L.form.eval αj + L.form.neg (i₀, j) = L.form.eval αStar + L.form.pos (i₀, j) := by
        unfold ThrForm.eval
        rw [← Finset.add_sum_erase _ _ (Finset.mem_univ (i₀, j)),
            ← Finset.add_sum_erase _ _ (Finset.mem_univ (i₀, j))]
        have hrest : ∑ v ∈ Finset.univ.erase (i₀, j), (if αj v then L.form.pos v else L.form.neg v) =
            ∑ v ∈ Finset.univ.erase (i₀, j), (if αStar v then L.form.pos v else L.form.neg v) := by
          refine Finset.sum_congr rfl fun v hv => ?_
          have hne_v : v ≠ (i₀, j) := (Finset.mem_erase.mp hv).1
          simp [αj, Function.update_of_ne hne_v]
        rw [hrest]
        simp only [αj, Function.update_self, ↓reduceIte, hj_empty i₀, Bool.false_eq_true]
        omega
      have hpos1 : 1 ≤ L.form.pos (i₀, j) := by
        unfold ThrLine.Sat at hSatj hnotSatStar
        omega
      exact Finset.mem_filter.mpr ⟨Finset.mem_univ j, Finset.mem_filter.mpr ⟨Finset.mem_univ _, hpos1⟩⟩
    have hle_card := Finset.card_le_card hsub
    omega
  have hsum_bound : I.card * (2 * m) ≤
      5 * ∑ i ∈ I, (Finset.univ.filter (fun j : Fin m => (i, j) ∈ posSupport L.form)).card := by
    rw [Finset.mul_sum]
    calc I.card * (2 * m)
        = ∑ _i ∈ I, (2 * m) := by simp
      _ ≤ ∑ i ∈ I, 5 * (Finset.univ.filter (fun j : Fin m => (i, j) ∈ posSupport L.form)).card :=
          Finset.sum_le_sum hper_pigeon
  have hsum_le_pos : ∑ i ∈ I, (Finset.univ.filter (fun j : Fin m => (i, j) ∈ posSupport L.form)).card ≤
      (posSupport L.form).card := by
    have hdisj : (I.biUnion fun i => (Finset.univ.filter (fun j : Fin m => (i, j) ∈ posSupport L.form)).image
        (fun j => (i, j))).card =
        ∑ i ∈ I, (Finset.univ.filter (fun j : Fin m => (i, j) ∈ posSupport L.form)).card := by
      rw [Finset.card_biUnion]
      · refine Finset.sum_congr rfl fun i _ => ?_
        exact Finset.card_image_of_injective _ (fun j₁ j₂ h => (Prod.mk.inj h).2)
      · intro i₁ _ i₂ _ hne
        dsimp only [Function.onFun]
        rw [Finset.disjoint_left]
        intro v hv1 hv2
        rcases Finset.mem_image.mp hv1 with ⟨j₁, _, rfl⟩
        rcases Finset.mem_image.mp hv2 with ⟨j₂, _, hEq⟩
        exact hne (Prod.mk.inj hEq).1.symm
    rw [← hdisj]
    refine Finset.card_le_card fun v hv => ?_
    rcases Finset.mem_biUnion.mp hv with ⟨i, _, hv'⟩
    rcases Finset.mem_image.mp hv' with ⟨j, hj, rfl⟩
    exact (Finset.mem_filter.mp hj).2
  have hstep1 : 2 * m ^ 2 ≤ (5 * I.card) * (2 * m) := by
    have h1 : m * (2 * m) ≤ (5 * I.card) * (2 * m) :=
      Nat.mul_le_mul_right (2 * m) (by omega)
    nlinarith
  calc 2 * m ^ 2
      ≤ (5 * I.card) * (2 * m) := hstep1
    _ = 5 * (I.card * (2 * m)) := by ring
    _ ≤ 5 * (5 * ∑ i ∈ I, (Finset.univ.filter (fun j : Fin m => (i, j) ∈ posSupport L.form)).card) :=
        Nat.mul_le_mul_left 5 hsum_bound
    _ = 25 * ∑ i ∈ I, (Finset.univ.filter (fun j : Fin m => (i, j) ∈ posSupport L.form)).card := by ring
    _ ≤ 25 * (posSupport L.form).card := Nat.mul_le_mul_left 25 hsum_le_pos

/-- A line `L` over `PHP^{n+1}_n` is **heavy** (`PROOF.md` L62) if
`|H⁻(L)| ≥ n / 11` or `|S⁺(L)| ≥ n² / 80`. -/
def IsHeavy {n : ℕ} (L : ThrLine (PHPVar n)) : Prop :=
  n ≤ 11 * (negHoles L.form).card ∨ n ^ 2 ≤ 80 * (posSupport L.form).card

/-- **Deterministic Core of Part 2 (`PROOF.md` L117–123, combining Lemmas 2 & 3):**
For every `n ≥ 400`, every `ThrRes` refutation `π` of `PHP^{n+1}_n`, and every partial matching
`ρ : PartialMatching n ((n + 1) / 2)` (size `⌊n/2⌋`, leaving `m = ⌈n/2⌉ = (n + 1) / 2` unset holes),
there exists a **heavy** line `L ∈ π.lines` that survives `ρ` (`1 ≤ ρ.restrictThresh L`). -/
theorem part2_deterministic_heavy_line_survival {n : ℕ} (hn : 400 ≤ n)
    (ρ : PartialMatching n ((n + 1) / 2))
    (π : ThrProof (phpCNF n)) (href : π.IsRefutation) :
    ∃ L ∈ π.lines, IsHeavy L ∧ 1 ≤ ρ.restrictThresh L := by
  let m := (n + 1) / 2
  have hm10 : 10 ≤ m := by dsimp [m]; omega
  rcases lemma2_restriction (by omega : 1 ≤ m) ρ π href with ⟨π', href', hctrl⟩
  rcases lemma3_exists_medium_line hm10 π' href' with ⟨L', hL'mem, hL'th, hμ_ge, hμ_lt⟩
  rcases hctrl L' hL'mem with hzero | ⟨L, hLmem, hLpos, hpos_bd, hneg_bd⟩
  · rw [hzero] at hL'th; simp [ThrLine.zero] at hL'th
  · refine ⟨L, hLmem, ?_, hLpos⟩
    by_contra hnotHeavy
    unfold IsHeavy at hnotHeavy
    push Not at hnotHeavy
    rcases hnotHeavy with ⟨hH_lt, hS_lt⟩
    have hH'_lt : 5 * (negHoles L'.form).card < m := by
      have hm2 : n ≤ 2 * m := by dsimp [m]; omega
      omega
    have hS'_ge : 2 * m ^ 2 ≤ 25 * (posSupport L'.form).card :=
      lemma3_structural hμ_ge hμ_lt hH'_lt
    have hn2_le : n ^ 2 ≤ 4 * m ^ 2 := by
      have hm2 : n ≤ 2 * m := by dsimp [m]; omega
      nlinarith
    have hS_ge : n ^ 2 ≤ 50 * ((posSupport L.form).card + 1) := by nlinarith
    nlinarith

end OpenMath.Hirsch261124548PhpThrRes

#print axioms OpenMath.Hirsch261124548PhpThrRes.ThrProof.sound
#print axioms OpenMath.Hirsch261124548PhpThrRes.lemma1_hole_elimination
#print axioms OpenMath.Hirsch261124548PhpThrRes.hirsch_php_thrres_upper_bound
#print axioms OpenMath.Hirsch261124548PhpThrRes.lemma2_restriction
#print axioms OpenMath.Hirsch261124548PhpThrRes.lemma3_exists_medium_line
#print axioms OpenMath.Hirsch261124548PhpThrRes.lemma3_structural
#print axioms OpenMath.Hirsch261124548PhpThrRes.part2_deterministic_heavy_line_survival
