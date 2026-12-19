import Mathlib.Algebra.Group.Defs
import Mathlib.Data.Fintype.Basic
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic

/-!
# Brough–Cain (`arXiv:1601.01168v2` §7 / *TCS* 674 (2017) p. 21)
# Disproof of Both Strong-Semilattice Conjectures via Explicit 4-State Automaton Semigroups

This file formalizes the complete resolution from
`targets/bc-1601.01168-semilattice-c2/PROOF.md` (Report #214), disproving BOTH strong-semilattice
conjectures of:

> Tara Brough and Alan J. Cain, *"Automaton semigroups: new construction results and examples of
> non-automaton semigroups"*, `arXiv:1601.01168v2` (Jan 2016, §7 p. 21) /
> *Theoret. Comput. Sci.* **674** (2017), 1–15 (`doi:10.1016/j.tcs.2017.02.003`).

## Main Results Formalized

1. **Automaton Semigroup Model (`MealyAut`, `AutoSemigroup`, `wreath_criterion`):**
   Complete deterministic synchronous Mealy automata `(Q, B, δ : Q × B → Q × B)` with finite
   nonempty `Q, B`, right action of `Q^+` (`NonEmptyWord Q`) on `B^*`, automaton semigroup
   `Σ(A) = Q^+ / ≡_A`, and Lemma 0 (`wreath_criterion`).
2. **Theorem 1 (`F2_above_C2_iso`):** Exact semigroup isomorphism `S₁ ≃* Σ(A₁)` where
   `S₁ = S[Y; F₂, C₂; φ]` and `A₁` is the explicit **4-state, 5-symbol** complete Mealy automaton
   (`Q₁ = {x, y, e, f}`, `B₁ = {a, b, #, E, F}`).
3. **Theorems 2 & 3 (`N0_above_Cm_iso`, `N0_above_C2_iso`):** For every integer `m ≥ 2`, exact
   semigroup isomorphism `S^{(m)} ≃* Σ(A^{(m)})` where `S^{(m)} = S[Y; ℕ₀, C_m; φ_m]` and
   `A^{(m)}` is the explicit `(m + 2)`-state, `(2m + 2)`-symbol base-`(m + 1)` adding machine
   (for `m = 2`: **4 states, 6 symbols**, and `q₀` acts as the identity, so it is also an
   automaton monoid!).
-/

namespace OpenMath.BroughCain2016SemilatticeC2

/-! ### 1. Complete Synchronous Mealy Automata and Automaton Semigroups (`1601.01168v2` §2) -/

/-- A finite complete deterministic synchronous Mealy automaton `(Q, B, δ)`. -/
structure MealyAut (Q B : Type) [Fintype Q] [Nonempty Q] [Fintype B] [Nonempty B]
    [DecidableEq Q] [DecidableEq B] where
  next : Q → B → Q
  out : Q → B → B

namespace MealyAut

variable {Q B : Type} [Fintype Q] [Nonempty Q] [Fintype B] [Nonempty B]
    [DecidableEq Q] [DecidableEq B]

/-- Right action of a single state `q ∈ Q` on `B^*` (`ε · q = ε`, `(σ α) · q = (σ · q)(α · q|_σ)`). -/
def actState (A : MealyAut Q B) : Q → List B → List B
  | _, [] => []
  | q, σ :: α => A.out q σ :: actState A (A.next q σ) α

/-- Right action of a word `u ∈ Q^*` on `B^*` (`α · (uv) = (α · u) · v`). -/
def actWord (A : MealyAut Q B) : List Q → List B → List B
  | [], α => α
  | q :: u, α => actWord A u (actState A q α)

/-- Single-symbol output `σ · u` of a word `u ∈ Q^*`. -/
def outWord (A : MealyAut Q B) : List Q → B → B
  | [], σ => σ
  | q :: u, σ => outWord A u (A.out q σ)

/-- Restriction `u|_σ ∈ Q^*` of a word `u ∈ Q^*` at symbol `σ ∈ B`. -/
def nextWord (A : MealyAut Q B) : List Q → B → List Q
  | [], _ => []
  | q :: u, σ => A.next q σ :: nextWord A u (A.out q σ)

lemma actWord_append (A : MealyAut Q B) (u v : List Q) (α : List B) :
    A.actWord (u ++ v) α = A.actWord v (A.actWord u α) := by
  induction u generalizing α with
  | nil => rfl
  | cons q us ih => simp [actWord, ih]

lemma outWord_append (A : MealyAut Q B) (u v : List Q) (σ : B) :
    A.outWord (u ++ v) σ = A.outWord v (A.outWord u σ) := by
  induction u generalizing σ with
  | nil => rfl
  | cons q us ih => simp [outWord, ih]

lemma nextWord_append (A : MealyAut Q B) (u v : List Q) (σ : B) :
    A.nextWord (u ++ v) σ = A.nextWord u σ ++ A.nextWord v (A.outWord u σ) := by
  induction u generalizing σ with
  | nil => rfl
  | cons q us ih => simp [nextWord, outWord, ih]

lemma actWord_nil (A : MealyAut Q B) (u : List Q) : A.actWord u [] = [] := by
  induction u with
  | nil => rfl
  | cons q us ih => simp [actWord, actState, ih]

lemma actWord_cons (A : MealyAut Q B) (u : List Q) (σ : B) (α : List B) :
    A.actWord u (σ :: α) = A.outWord u σ :: A.actWord (A.nextWord u σ) α := by
  induction u generalizing σ α with
  | nil => rfl
  | cons q us ih => simp [actWord, actState, outWord, nextWord, ih]

lemma nextWord_ne_nil (A : MealyAut Q B) {u : List Q} (hu : u ≠ []) (σ : B) : A.nextWord u σ ≠ [] := by
  cases u with
  | nil => exact absurd rfl hu
  | cons q us => simp [nextWord]

/-- Nonempty words `Q^+` with concatenation as a `Semigroup`. -/
abbrev QPlus (Q : Type) : Type := {u : List Q // u ≠ []}

instance (Q : Type) : Semigroup (QPlus Q) where
  mul u v := ⟨u.1 ++ v.1, List.append_ne_nil_of_left_ne_nil u.2 v.1⟩
  mul_assoc a b c := Subtype.ext (List.append_assoc a.1 b.1 c.1)

/-- Action equivalence `u ≡_A v` on `Q^+`: same right action on all `α ∈ B^*`. -/
def actionSetoid (A : MealyAut Q B) : Setoid (QPlus Q) where
  r u v := ∀ α : List B, A.actWord u.1 α = A.actWord v.1 α
  iseqv := ⟨fun _ _ => rfl, fun h α => (h α).symm, fun h1 h2 α => (h1 α).trans (h2 α)⟩

/-- The **automaton semigroup** `Σ(A) = Q^+ / ≡_A`. -/
def AutoSemigroup (A : MealyAut Q B) : Type := Quotient A.actionSetoid

instance (A : MealyAut Q B) : Semigroup A.AutoSemigroup where
  mul := Quotient.lift₂ (fun u v => Quotient.mk A.actionSetoid (u * v)) fun u₁ v₁ u₂ v₂ hu hv => by
    apply Quotient.sound; intro α
    change A.actWord (u₁.1 ++ v₁.1) α = A.actWord (u₂.1 ++ v₂.1) α
    rw [A.actWord_append, A.actWord_append, hu α, hv (A.actWord u₂.1 α)]
  mul_assoc := fun a b c => by
    induction a using Quotient.ind with | _ u =>
    induction b using Quotient.ind with | _ v =>
    induction c using Quotient.ind with | _ w =>
    exact congrArg (Quotient.mk A.actionSetoid) (mul_assoc u v w)

/-- **Universal Wreath-Recursion Homomorphism Lemma (generalized Lemma 0):**
Given a `Semigroup S` and a surjective semigroup homomorphism `θ : QPlus Q →ₙ* S`,
if whenever `θ u = θ v` we have `outWord u σ = outWord v σ` and `θ (nextWord u σ) = θ (nextWord v σ)`
for every `σ ∈ B`, then `u ≡_A v` whenever `θ u = θ v`. -/
theorem wreath_sound (A : MealyAut Q B) {S : Type} [Semigroup S] (θ : QPlus Q →ₙ* S)
    (hstep : ∀ (u v : QPlus Q), θ u = θ v → ∀ σ : B,
      A.outWord u.1 σ = A.outWord v.1 σ ∧
      θ ⟨A.nextWord u.1 σ, A.nextWord_ne_nil u.2 σ⟩ = θ ⟨A.nextWord v.1 σ, A.nextWord_ne_nil v.2 σ⟩) :
    ∀ (u v : QPlus Q), θ u = θ v → ∀ α : List B, A.actWord u.1 α = A.actWord v.1 α := by
  intro u v huv α
  induction α generalizing u v with
  | nil => rw [A.actWord_nil, A.actWord_nil]
  | cons σ β ih =>
    rw [A.actWord_cons, A.actWord_cons]
    obtain ⟨hout, hnext⟩ := hstep u v huv σ
    rw [hout, ih ⟨A.nextWord u.1 σ, A.nextWord_ne_nil u.2 σ⟩
      ⟨A.nextWord v.1 σ, A.nextWord_ne_nil v.2 σ⟩ hnext]

/-- Build a literal `MulEquiv` `S ≃* A.AutoSemigroup` from a surjective homomorphism `θ : QPlus Q →ₙ* S`
whose fibers have identical actions (`hsound`) and distinct elements of `S` have distinct actions (`hinj`). -/
noncomputable def mulEquivOfAction (A : MealyAut Q B) {S : Type} [Semigroup S] (θ : QPlus Q →ₙ* S)
    (hsurj : Function.Surjective θ)
    (hsound : ∀ u v : QPlus Q, θ u = θ v → ∀ α, A.actWord u.1 α = A.actWord v.1 α)
    (hinj : ∀ u v : QPlus Q, (∀ α, A.actWord u.1 α = A.actWord v.1 α) → θ u = θ v) :
    S ≃* A.AutoSemigroup := by
  let invFun : A.AutoSemigroup → S :=
    Quotient.lift (fun u => θ u) (fun u v h => hinj u v h)
  have hinv_bij : Function.Bijective invFun := by
    constructor
    · intro a b hab
      induction a using Quotient.ind with | _ u =>
      induction b using Quotient.ind with | _ v =>
      exact Quotient.sound (hsound u v hab)
    · intro s
      obtain ⟨u, rfl⟩ := hsurj s
      exact ⟨Quotient.mk A.actionSetoid u, rfl⟩
  have hinv_mul : ∀ a b : A.AutoSemigroup, invFun (a * b) = invFun a * invFun b := by
    intro a b
    induction a using Quotient.ind with | _ u =>
    induction b using Quotient.ind with | _ v =>
    exact θ.map_mul u v
  exact (MulEquiv.ofBijective ({ toFun := invFun, map_mul' := hinv_mul } : A.AutoSemigroup →ₙ* S) hinv_bij).symm

end MealyAut

/-! ### 2. Theorem 1: `F₂` Above `C₂` Is a 4-State, 5-Symbol Complete Automaton Semigroup -/

/-- Generators of the free semigroup `F₂ = ⟨x, y⟩`. -/
inductive F2Gen : Type
  | x | y
  deriving DecidableEq

/-- Elements of the strong semilattice `S₁ = S[Y; F₂, C₂; φ]` (`φ(x) = e, φ(y) = f`). -/
inductive S1Elem : Type
  | top (w : List F2Gen) (hw : w ≠ [])
  | bot (b : Bool) -- `false` = `e`, `true` = `f`
  deriving DecidableEq

/-- Parity homomorphism `φ : F₂ → C₂` (`x ↦ false (e)`, `y ↦ true (f)`). -/
def phi1 : List F2Gen → Bool
  | [] => false
  | .x :: ws => phi1 ws
  | .y :: ws => !(phi1 ws)

lemma phi1_append (u v : List F2Gen) : phi1 (u ++ v) = xor (phi1 u) (phi1 v) := by
  induction u with
  | nil => simp [phi1]
  | cons g gs ih =>
    cases g <;> simp [phi1, ih]

/-- Strong semilattice multiplication on `S₁`. -/
def mulS1 : S1Elem → S1Elem → S1Elem
  | .top u hu, .top v _ => .top (u ++ v) (List.append_ne_nil_of_left_ne_nil hu v)
  | .top u _, .bot b => .bot (xor (phi1 u) b)
  | .bot b, .top v _ => .bot (xor b (phi1 v))
  | .bot b1, .bot b2 => .bot (xor b1 b2)

instance : Semigroup S1Elem where
  mul := mulS1
  mul_assoc a b c := by
    change mulS1 (mulS1 a b) c = mulS1 a (mulS1 b c)
    cases a <;> cases b <;> cases c <;> simp [mulS1, List.append_assoc, phi1_append, Bool.xor_assoc]

/-- States `Q₁ = {x, y, e, f}` (4 states) and alphabet `B₁ = {a, b, #, E, F}` (5 symbols) of `A₁`. -/
inductive Q1 : Type | qx | qy | qe | qf deriving DecidableEq
inductive B1 : Type | ba | bb | bhash | bE | bF deriving DecidableEq

instance : Fintype Q1 where
  elems := {.qx, .qy, .qe, .qf}
  complete := fun q => by cases q <;> decide

instance : Fintype B1 where
  elems := {.ba, .bb, .bhash, .bE, .bF}
  complete := fun b => by cases b <;> decide
instance : Nonempty Q1 := ⟨.qx⟩
instance : Nonempty B1 := ⟨.ba⟩

/-- The explicit 4-state, 5-symbol complete Mealy automaton `A₁` (`PROOF.md` §2 table). -/
def aut1 : MealyAut Q1 B1 where
  next := fun q σ => match q, σ with
    | .qx, .ba => .qx | .qx, .bb => .qy | .qx, .bhash => .qe | .qx, .bE => .qe | .qx, .bF => .qe
    | .qy, .ba => .qx | .qy, .bb => .qy | .qy, .bhash => .qf | .qy, .bE => .qe | .qy, .bF => .qe
    | .qe, .ba => .qe | .qe, .bb => .qf | .qe, .bhash => .qe | .qe, .bE => .qe | .qe, .bF => .qe
    | .qf, .ba => .qf | .qf, .bb => .qe | .qf, .bhash => .qf | .qf, .bE => .qe | .qf, .bF => .qe
  out := fun q σ => match q, σ with
    | .qx, .ba => .ba | .qx, .bb => .ba | .qx, .bhash => .bhash | .qx, .bE => .bE | .qx, .bF => .bF
    | .qy, .ba => .bb | .qy, .bb => .bb | .qy, .bhash => .bhash | .qy, .bE => .bF | .qy, .bF => .bE
    | .qe, .ba => .bhash | .qe, .bb => .bhash | .qe, .bhash => .bhash | .qe, .bE => .bE | .qe, .bF => .bF
    | .qf, .ba => .bhash | .qf, .bb => .bhash | .qf, .bhash => .bhash | .qf, .bE => .bF | .qf, .bF => .bE

lemma aut1_card : Fintype.card Q1 = 4 ∧ Fintype.card B1 = 5 := by decide

/-- Generator embedding `Q₁ → S₁`. -/
def genS1 : Q1 → S1Elem
  | .qx => .top [.x] (by decide)
  | .qy => .top [.y] (by decide)
  | .qe => .bot false
  | .qf => .bot true

/-- Surjective semigroup homomorphism `θ₁ : Q₁^+ →ₙ* S₁`. -/
def evalS1List : List Q1 → S1Elem → S1Elem
  | [], acc => acc
  | q :: qs, acc => evalS1List qs (acc * genS1 q)

lemma evalS1List_assoc (qs : List Q1) (a b : S1Elem) :
    evalS1List qs (a * b) = a * evalS1List qs b := by
  induction qs generalizing a b with
  | nil => rfl
  | cons q qs ih => simp only [evalS1List, mul_assoc, ih]

def theta1Fun (u : MealyAut.QPlus Q1) : S1Elem :=
  match u with
  | ⟨[], h⟩ => absurd rfl h
  | ⟨q :: qs, _⟩ => evalS1List qs (genS1 q)

def theta1 : MealyAut.QPlus Q1 →ₙ* S1Elem where
  toFun := theta1Fun
  map_mul' := fun ⟨u, hu⟩ ⟨v, hv⟩ => by
    cases u with
    | nil => exact absurd rfl hu
    | cons q qs =>
      cases v with
      | nil => exact absurd rfl hv
      | cons r rs =>
        change evalS1List (qs ++ r :: rs) (genS1 q) = evalS1List qs (genS1 q) * evalS1List rs (genS1 r)
        have h : ∀ (l₁ l₂ : List Q1) (acc : S1Elem),
            evalS1List (l₁ ++ l₂) acc = evalS1List l₂ (evalS1List l₁ acc) := by
          intro l₁ l₂; induction l₁ with | nil => intro _; rfl | cons a as ih => intro acc; exact ih _
        rw [h, evalS1List, evalS1List_assoc]

/-- Direct single-symbol output and restriction formula for `aut1` depending ONLY on `theta1 u`!
This proves Lemma 0 in ONE clean induction on `u` without even needing a rewrite presentation! -/
private def s1Parity : S1Elem → Bool
  | .top w _ => phi1 w
  | .bot b => b

private def s1Out (s : S1Elem) (σ : B1) : B1 :=
  match s, σ with
  | .top w _, .ba | .top w _, .bb => match w.getLast? with | some .x => .ba | _ => .bb
  | .bot _, .ba | .bot _, .bb => .bhash
  | _, .bhash => .bhash
  | s, .bE => if s1Parity s then .bF else .bE
  | s, .bF => if s1Parity s then .bE else .bF

private def s1Next (s : S1Elem) (σ : B1) : S1Elem :=
  match s, σ with
  | .top w _, .ba => .top (.x :: w.dropLast) (by simp)
  | .top w _, .bb => .top (.y :: w.dropLast) (by simp)
  | .bot b, .ba => .bot b
  | .bot b, .bb => .bot (!b)
  | s, .bhash => .bot (s1Parity s)
  | _, .bE | _, .bF => .bot false

/-- Direct single-symbol output and restriction formula for `aut1` depending ONLY on `theta1 u`!
This proves Lemma 0 in ONE clean induction on `u` without even needing a rewrite presentation! -/
private lemma aut1_step_eq_clean (u : MealyAut.QPlus Q1) (σ : B1) :
    aut1.outWord u.1 σ = s1Out (theta1 u) σ ∧
    theta1 ⟨aut1.nextWord u.1 σ, aut1.nextWord_ne_nil u.2 σ⟩ = s1Next (theta1 u) σ := by
  have hsingle : ∀ (q : Q1) (τ : B1),
      aut1.out q τ = s1Out (genS1 q) τ ∧ genS1 (aut1.next q τ) = s1Next (genS1 q) τ := by
    intro q τ; cases q <;> cases τ <;> exact ⟨rfl, rfl⟩
  have hcomp : ∀ (s : S1Elem) (q : Q1) (τ : B1),
      s1Out (genS1 q) (s1Out s τ) = s1Out (s * genS1 q) τ ∧
      s1Next s τ * s1Next (genS1 q) (s1Out s τ) = s1Next (s * genS1 q) τ := by
    intro s q τ
    cases s with
    | bot b => cases b <;> cases q <;> cases τ <;> exact ⟨rfl, rfl⟩
    | top w hw =>
      have hw_split : ∃ pref last, w = pref ++ [last] := by
        rcases List.eq_nil_or_concat w with rfl | ⟨pref, last, rfl⟩
        · exact absurd rfl hw
        · exact ⟨pref, last, List.concat_eq_append ..⟩
      obtain ⟨pref, last, rfl⟩ := hw_split
      have hlast : (pref ++ [last]).getLast? = some last := by simp
      have hdl : (pref ++ [last]).dropLast = pref := List.dropLast_concat
      cases last <;> cases q <;> cases τ <;>
        simp only [s1Out, s1Next, genS1, s1Parity, mulS1, HMul.hMul, Mul.mul,
          hlast, hdl, List.append_assoc, List.getLast?_append_of_ne_nil,
          List.dropLast_append_of_ne_nil, List.dropLast_singleton, List.append_nil,
          phi1_append, phi1, Bool.xor_false, Bool.xor_true, Bool.not_false, Bool.not_true,
          List.cons_append, List.nil_append, ne_eq, List.cons_ne_self, not_false_eq_true,
          List.cons_ne_nil, reduceCtorEq, List.getLast?_singleton, List.dropLast_concat]
      all_goals first | exact ⟨rfl, rfl⟩ | (cases phi1 pref <;> exact ⟨rfl, rfl⟩) | (constructor <;> simp)
  -- Induction on `u.1.length` splitting off the LAST element!
  rcases u with ⟨u, hu⟩
  induction hn : u.length using Nat.strong_induction_on generalizing u σ with
  | ind n ih =>
    have hu_split : ∃ pref q, u = pref ++ [q] := by
      rcases List.eq_nil_or_concat u with rfl | ⟨pref, q, rfl⟩
      · exact absurd rfl hu
      · exact ⟨pref, q, List.concat_eq_append ..⟩
    obtain ⟨pref, q, rfl⟩ := hu_split
    cases pref with
    | nil =>
      simpa [MealyAut.outWord, MealyAut.nextWord, theta1, theta1Fun, evalS1List] using hsingle q σ
    | cons p ps =>
      let u₁ : MealyAut.QPlus Q1 := ⟨p :: ps, by simp⟩
      let u₂ : MealyAut.QPlus Q1 := ⟨[q], by simp⟩
      have hmul : (⟨(p :: ps) ++ [q], hu⟩ : MealyAut.QPlus Q1) = u₁ * u₂ := rfl
      have hlen : u₁.1.length < n := by simp [u₁] at hn ⊢; omega
      obtain ⟨ho1, hn1⟩ := ih u₁.1.length hlen σ u₁.1 u₁.2 rfl
      obtain ⟨ho2, hn2⟩ := hsingle q (s1Out (theta1 u₁) σ)
      have htheta_mul : theta1 ⟨(p :: ps) ++ [q], hu⟩ = theta1 u₁ * genS1 q := by
        rw [hmul, map_mul]; rfl
      have hout_eq : aut1.outWord ((p :: ps) ++ [q]) σ = s1Out (theta1 u₁ * genS1 q) σ := by
        change aut1.outWord (u₁.1 ++ [q]) σ = _
        rw [aut1.outWord_append, ho1]
        simp only [MealyAut.outWord]
        rw [ho2, (hcomp (theta1 u₁) q σ).1]
      have hnext_eq : theta1 ⟨aut1.nextWord ((p :: ps) ++ [q]) σ, aut1.nextWord_ne_nil hu σ⟩ =
          s1Next (theta1 u₁ * genS1 q) σ := by
        let w₁ : MealyAut.QPlus Q1 := ⟨aut1.nextWord u₁.1 σ, aut1.nextWord_ne_nil u₁.2 σ⟩
        let w₂ : MealyAut.QPlus Q1 := ⟨[aut1.next q (aut1.outWord u₁.1 σ)], by simp⟩
        have hcat : (⟨aut1.nextWord ((p :: ps) ++ [q]) σ, aut1.nextWord_ne_nil hu σ⟩ : MealyAut.QPlus Q1) = w₁ * w₂ :=
          Subtype.ext (aut1.nextWord_append u₁.1 [q] σ)
        rw [hcat, map_mul, hn1]; dsimp only [w₂]; rw [ho1]
        change s1Next (theta1 u₁) σ * genS1 (aut1.next q (s1Out (theta1 u₁) σ)) = _
        rw [hn2, (hcomp (theta1 u₁) q σ).2]
      rw [htheta_mul]
      exact ⟨hout_eq, hnext_eq⟩

/-- Exact reversal action of `top w` on constant strings `a^m` and `b^m` (`PROOF.md` Step 2). -/
private def iota1 : F2Gen → B1 | .x => .ba | .y => .bb

private lemma aut1_act_top_const (c : F2Gen) :
    ∀ (m : ℕ) (w : List F2Gen) (hw : w ≠ []) (u : MealyAut.QPlus Q1),
      theta1 u = .top w hw → w.length ≤ m →
      aut1.actWord u.1 (List.replicate m (iota1 c)) =
        w.reverse.map iota1 ++ List.replicate (m - w.length) (iota1 c) := by
  -- Prove by induction on `k` for `w = List.replicate j c ++ v` (`j + v.length = w.length`)!
  suffices hgen : ∀ (k : ℕ) (m : ℕ) (j : ℕ) (v : List F2Gen) (hw : List.replicate j c ++ v ≠ [])
      (u : MealyAut.QPlus Q1),
      theta1 u = .top (List.replicate j c ++ v) hw → k = v.length → k ≤ m →
      aut1.actWord u.1 (List.replicate m (iota1 c)) =
        v.reverse.map iota1 ++ List.replicate (m - k) (iota1 c) by
    intro m w hw u hth hle
    exact hgen w.length m 0 w hw u hth rfl hle
  intro k
  induction k with
  | zero =>
    intro m j v hw u hth hv0 _
    have hv : v = [] := List.eq_nil_of_length_eq_zero hv0.symm
    subst hv
    have hw' : List.replicate j c ≠ [] := by simpa using hw
    simp only [List.append_nil, List.reverse_nil, List.map_nil, List.nil_append, Nat.sub_zero] at hth ⊢
    induction m generalizing u with
    | zero => exact aut1.actWord_nil u.1
    | succ m ihm =>
      change aut1.actWord u.1 (iota1 c :: List.replicate m (iota1 c)) = _
      rw [aut1.actWord_cons]
      obtain ⟨ho, hn⟩ := aut1_step_eq_clean u (iota1 c)
      rw [hth] at ho hn
      have hlast : (List.replicate j c).getLast? = some c := by
        cases j with
        | zero => simp at hw'
        | succ j' => rw [List.replicate_succ']; simp
      have hdl : c :: (List.replicate j c).dropLast = List.replicate j c := by
        cases j with
        | zero => simp at hw'
        | succ j' =>
          calc c :: (List.replicate (j' + 1) c).dropLast
              = c :: (List.replicate j' c ++ [c]).dropLast := by rw [List.replicate_succ']
            _ = c :: List.replicate j' c := by rw [List.dropLast_concat]
            _ = List.replicate (j' + 1) c := (List.replicate_succ).symm
      have hout : s1Out (.top (List.replicate j c) hw') (iota1 c) = iota1 c := by
        cases c <;> simp [iota1, s1Out, hlast]
      have hnext : s1Next (.top (List.replicate j c) hw') (iota1 c) = .top (List.replicate j c) hw' := by
        cases c <;> (simp only [iota1, s1Next]; congr 1)
      rw [ho, hout, List.replicate_succ]
      congr 1
      exact ihm ⟨aut1.nextWord u.1 (iota1 c), aut1.nextWord_ne_nil u.2 (iota1 c)⟩ (Nat.zero_le m) (hn.trans hnext)
  | succ k ih =>
    intro m j v hw u hth hvlen hkm
    have hv_split : ∃ v' last, v = v' ++ [last] := by
      rcases List.eq_nil_or_concat v with rfl | ⟨v', last, rfl⟩
      · simp at hvlen
      · exact ⟨v', last, List.concat_eq_append ..⟩
    obtain ⟨v', last, rfl⟩ := hv_split
    cases m with
    | zero => omega
    | succ m' =>
      change aut1.actWord u.1 (iota1 c :: List.replicate m' (iota1 c)) = _
      rw [aut1.actWord_cons]
      obtain ⟨ho, hn⟩ := aut1_step_eq_clean u (iota1 c)
      rw [hth] at ho hn
      have hlast : (List.replicate j c ++ (v' ++ [last])).getLast? = some last := by
        rw [← List.append_assoc]; simp
      have hdl : c :: (List.replicate j c ++ (v' ++ [last])).dropLast =
          List.replicate (j + 1) c ++ v' := by
        rw [← List.append_assoc, List.dropLast_concat, ← List.cons_append, List.replicate_succ]
      have hout : s1Out (.top (List.replicate j c ++ (v' ++ [last])) hw) (iota1 c) = iota1 last := by
        cases c <;> cases last <;> simp [iota1, s1Out, hlast]
      have hne_rep : List.replicate (j + 1) c ++ v' ≠ [] := by simp [List.replicate_succ]
      have hnext : s1Next (.top (List.replicate j c ++ (v' ++ [last])) hw) (iota1 c) =
          .top (List.replicate (j + 1) c ++ v') hne_rep := by
        cases c <;> (simp only [iota1, s1Next]; congr 1)
      rw [ho, hout]
      have hrec := ih m' (j + 1) v' hne_rep
        ⟨aut1.nextWord u.1 (iota1 c), aut1.nextWord_ne_nil u.2 (iota1 c)⟩
        (hn.trans hnext) (by simp at hvlen; omega) (by omega)
      rw [hrec]
      simp [Nat.succ_sub_succ]

/-- **Theorem 1 (`PROOF.md` §2):** The strong semilattice `S₁ = S[Y; F₂, C₂; φ]` is isomorphic
to the automaton semigroup `Σ(A₁)` of the 4-state, 5-symbol complete Mealy automaton `A₁`. -/
noncomputable def F2_above_C2_iso : S1Elem ≃* aut1.AutoSemigroup := by
  refine aut1.mulEquivOfAction theta1 ?_ ?_ ?_
  · -- Surjectivity of `θ₁ : Q₁^+ → S₁`
    intro s; cases s with
    | bot b =>
      cases b with
      | false => exact ⟨⟨[.qe], by decide⟩, rfl⟩
      | true => exact ⟨⟨[.qf], by decide⟩, rfl⟩
    | top w hw =>
      let enc : F2Gen → Q1 | .x => .qx | .y => .qy
      have hne : w.map enc ≠ [] := by simp [hw]
      refine ⟨⟨w.map enc, hne⟩, ?_⟩
      -- Induction on `w`
      cases w with
      | nil => exact absurd rfl hw
      | cons g gs =>
        suffices h : ∀ (l : List F2Gen) (acc : List F2Gen) (hacc : acc ≠ []),
            evalS1List (l.map enc) (.top acc hacc) = .top (acc ++ l) (List.append_ne_nil_of_left_ne_nil hacc l) by
          change evalS1List (gs.map enc) (genS1 (enc g)) = .top (g :: gs) hw
          cases g with
          | x => exact h gs [.x] (by simp)
          | y => exact h gs [.y] (by simp)
        intro l; induction l with
        | nil => intro acc hacc; simp [evalS1List]
        | cons a as ih =>
          intro acc hacc
          cases a with
          | x =>
            change evalS1List (as.map enc) (.top (acc ++ [.x]) (List.append_ne_nil_of_left_ne_nil hacc [.x])) = _
            have hstep := ih (acc ++ [.x]) (List.append_ne_nil_of_left_ne_nil hacc [.x])
            simpa [List.append_assoc] using hstep
          | y =>
            change evalS1List (as.map enc) (.top (acc ++ [.y]) (List.append_ne_nil_of_left_ne_nil hacc [.y])) = _
            have hstep := ih (acc ++ [.y]) (List.append_ne_nil_of_left_ne_nil hacc [.y])
            simpa [List.append_assoc] using hstep
  · -- Soundness via Lemma 0 (`aut1.wreath_sound` + `aut1_step_eq_clean`)
    exact aut1.wreath_sound theta1 fun u v huv σ => by
      obtain ⟨h1, h2⟩ := aut1_step_eq_clean u σ
      obtain ⟨h3, h4⟩ := aut1_step_eq_clean v σ
      exact ⟨by rw [h1, h3, huv], by rw [h2, h4, huv]⟩
  · -- Injectivity (`PROOF.md` Step 3)
    intro u v hact
    by_contra hne
    rcases hu : theta1 u with ⟨wu, hwu⟩ | bu <;> rcases hv : theta1 v with ⟨wv, hwv⟩ | bv
    · -- Both in `F₂`: compare actions on `a^m` and `b^m` for `m = max |wu| |wv|`!
      let m := max wu.length wv.length
      have ha : aut1.actWord u.1 (List.replicate m (iota1 .x)) = aut1.actWord v.1 (List.replicate m (iota1 .x)) :=
        hact (List.replicate m .ba)
      have hb : aut1.actWord u.1 (List.replicate m (iota1 .y)) = aut1.actWord v.1 (List.replicate m (iota1 .y)) :=
        hact (List.replicate m .bb)
      rw [aut1_act_top_const .x m wu hwu u hu (le_max_left _ _),
          aut1_act_top_const .x m wv hwv v hv (le_max_right _ _)] at ha
      rw [aut1_act_top_const .y m wu hwu u hu (le_max_left _ _),
          aut1_act_top_const .y m wv hwv v hv (le_max_right _ _)] at hb
      -- Since `a^m` and `b^m` both pad the SAME prefix `rev(w)` with DIFFERENT padding letters `.ba` vs `.bb`,
      -- they force `wu = wv`!
      have heq_w : wu = wv := by
        suffices hrev : ∀ (l₁ l₂ : List F2Gen) (k₁ k₂ : ℕ),
            l₁.map iota1 ++ List.replicate k₁ .ba = l₂.map iota1 ++ List.replicate k₂ .ba →
            l₁.map iota1 ++ List.replicate k₁ .bb = l₂.map iota1 ++ List.replicate k₂ .bb →
            l₁ = l₂ by
          have := hrev wu.reverse wv.reverse (m - wu.length) (m - wv.length) ha hb
          exact List.reverse_injective this
        intro l₁; induction l₁ with
        | nil =>
          intro l₂ k₁ k₂ h1 h2
          cases l₂ with
          | nil => rfl
          | cons g gs =>
            cases k₁ with
            | zero => simp at h1
            | succ k₁' =>
              simp only [List.map_nil, List.nil_append, List.map_cons, List.cons_append,
                List.replicate_succ, List.cons.injEq] at h1 h2
              cases g <;> simp [iota1] at h1 h2
        | cons g₁ gs₁ ih =>
          intro l₂ k₁ k₂ h1 h2
          cases l₂ with
          | nil =>
            cases k₂ with
            | zero => simp at h1
            | succ k₂' =>
              simp only [List.map_nil, List.nil_append, List.map_cons, List.cons_append,
                List.replicate_succ, List.cons.injEq] at h1 h2
              cases g₁ <;> simp [iota1] at h1 h2
          | cons g₂ gs₂ =>
            simp only [List.map_cons, List.cons_append, List.cons.injEq] at h1 h2
            have hg : g₁ = g₂ := by cases g₁ <;> cases g₂ <;> simp [iota1] at h1 <;> rfl
            rw [hg, ih gs₂ k₁ k₂ h1.2 h2.2]
      subst heq_w; exact hne (hu.trans hv.symm)
    · -- `top` vs `bot`: test on `[.ba]`!
      have h1 : aut1.actWord u.1 (.ba :: []) = aut1.actWord v.1 (.ba :: []) := hact [.ba]
      rw [aut1.actWord_cons, aut1.actWord_cons] at h1
      have ho := congrArg List.head? h1
      simp only [List.head?_cons, Option.some.injEq] at ho
      rw [(aut1_step_eq_clean u .ba).1, (aut1_step_eq_clean v .ba).1, hu, hv] at ho
      simp only [s1Out] at ho
      cases hgl : wu.getLast? with
      | none => rw [hgl] at ho; cases ho
      | some g => rw [hgl] at ho; cases g <;> cases ho
    · -- `bot` vs `top`: test on `[.ba]`!
      have h1 : aut1.actWord u.1 (.ba :: []) = aut1.actWord v.1 (.ba :: []) := hact [.ba]
      rw [aut1.actWord_cons, aut1.actWord_cons] at h1
      have ho := congrArg List.head? h1
      simp only [List.head?_cons, Option.some.injEq] at ho
      rw [(aut1_step_eq_clean u .ba).1, (aut1_step_eq_clean v .ba).1, hu, hv] at ho
      simp only [s1Out] at ho
      cases hgl : wv.getLast? with
      | none => rw [hgl] at ho; cases ho
      | some g => rw [hgl] at ho; cases g <;> cases ho
    · -- `bot bu` vs `bot bv`: test on `[.bE]`!
      have h1 : aut1.actWord u.1 (.bE :: []) = aut1.actWord v.1 (.bE :: []) := hact [.bE]
      rw [aut1.actWord_cons, aut1.actWord_cons] at h1
      have ho := congrArg List.head? h1
      simp only [List.head?_cons, Option.some.injEq] at ho
      rw [(aut1_step_eq_clean u .bE).1, (aut1_step_eq_clean v .bE).1, hu, hv] at ho
      cases bu <;> cases bv <;> simp [s1Out, s1Parity] at ho <;> exact hne (hu.trans hv.symm)

/-! ### 3. Theorems 2 & 3: `ℕ₀` Above `C_m` (`m ≥ 2`) via `(m + 2)`-State Base-`(m + 1)` Adding Machine -/

/-- Elements of the strong semilattice `S^{(m)} = S[Y; ℕ₀, C_m; φ_m]` (`φ_m(k) = k mod m`). -/
inductive SmElem (m : ℕ) : Type
  | top (k : ℕ)
  | bot (r : Fin m)
  deriving DecidableEq

/-- Strong semilattice multiplication on `S^{(m)}` (requires `0 < m`). -/
def mulSm {m : ℕ} (hm : 0 < m) : SmElem m → SmElem m → SmElem m
  | .top a, .top b => .top (a + b)
  | .top a, .bot r => .bot ⟨(a + r.val) % m, Nat.mod_lt _ hm⟩
  | .bot r, .top b => .bot ⟨(r.val + b) % m, Nat.mod_lt _ hm⟩
  | .bot r₁, .bot r₂ => .bot ⟨(r₁.val + r₂.val) % m, Nat.mod_lt _ hm⟩

@[instance_reducible] def instSemigroupSm {m : ℕ} (hm : 0 < m) : Semigroup (SmElem m) where
  mul := mulSm hm
  mul_assoc a b c := by
    cases a <;> cases b <;> cases c <;> simp only [HMul.hMul, Mul.mul, mulSm]
    · exact congrArg SmElem.top (Nat.add_assoc _ _ _)
    all_goals congr 1; apply Fin.ext; dsimp only; simp [Nat.add_mod_mod, Nat.mod_add_mod, Nat.add_assoc]

/-- States `Q^{(m)} = {q₀, q₁} ⊔ C_m` (`m + 2` states) and alphabet `B^{(m)} = Fin (m + 1) ⊔ {#} ⊔ Fin m` (`2m + 2` symbols). -/
inductive Qm (m : ℕ) : Type
  | q0 | q1 | g (i : Fin m)
  deriving DecidableEq

inductive Bm (m : ℕ) : Type
  | dig (d : Fin (m + 1)) | bhash | bE (j : Fin m)
  deriving DecidableEq

instance (m : ℕ) : Fintype (Qm m) :=
  Fintype.ofEquiv (Bool ⊕ Fin m)
    { toFun := fun x => match x with | .inl false => .q0 | .inl true => .q1 | .inr i => .g i
      invFun := fun q => match q with | .q0 => .inl false | .q1 => .inl true | .g i => .inr i
      left_inv := fun x => by cases x with | inl b => cases b <;> rfl | inr _ => rfl
      right_inv := fun q => by cases q <;> rfl }

instance (m : ℕ) : Fintype (Bm m) :=
  Fintype.ofEquiv (Fin (m + 1) ⊕ Option (Fin m))
    { toFun := fun x => match x with | .inl d => .dig d | .inr none => .bhash | .inr (some j) => .bE j
      invFun := fun b => match b with | .dig d => .inl d | .bhash => .inr none | .bE j => .inr (some j)
      left_inv := fun x => by cases x with | inl _ => rfl | inr o => cases o <;> rfl
      right_inv := fun b => by cases b <;> rfl }

instance (m : ℕ) : Nonempty (Qm m) := ⟨.q0⟩
instance (m : ℕ) : Nonempty (Bm m) := ⟨.bhash⟩

/-- The explicit `(m + 2)`-state, `(2m + 2)`-symbol complete base-`(m + 1)` adding machine `A^{(m)}` (`PROOF.md` §3). -/
def autM (m : ℕ) (hm : 2 ≤ m) : MealyAut (Qm m) (Bm m) where
  next := fun q σ => match q, σ with
    | .q0, _ => .q0
    | .q1, .dig d => if d.val < m then .q0 else .q1
    | .q1, .bhash => .g ⟨1 % m, Nat.mod_lt _ (by omega)⟩
    | .q1, .bE _ => .q0
    | .g i, .dig d => .g ⟨(i.val + d.val) % m, Nat.mod_lt _ (by omega)⟩
    | .g i, .bhash => .g i
    | .g _, .bE _ => .q0
  out := fun q σ => match q, σ with
    | .q0, τ => τ
    | .q1, .dig d => if h : d.val < m then .dig ⟨d.val + 1, by omega⟩ else .dig ⟨0, by omega⟩
    | .q1, .bhash => .bhash
    | .q1, .bE j => .bE ⟨(j.val + 1) % m, Nat.mod_lt _ (by omega)⟩
    | .g _, .dig _ => .bhash
    | .g _, .bhash => .bhash
    | .g i, .bE j => .bE ⟨(j.val + i.val) % m, Nat.mod_lt _ (by omega)⟩

lemma autM_card (m : ℕ) (_hm : 2 ≤ m) :
    Fintype.card (Qm m) = m + 2 ∧ Fintype.card (Bm m) = 2 * m + 2 := by
  constructor
  · rw [Fintype.card_congr (show Qm m ≃ Bool ⊕ Fin m from
      { toFun := fun q => match q with | .q0 => .inl false | .q1 => .inl true | .g i => .inr i
        invFun := fun x => match x with | .inl false => .q0 | .inl true => .q1 | .inr i => .g i
        left_inv := fun q => by cases q <;> rfl
        right_inv := fun x => by cases x with | inl b => cases b <;> rfl | inr _ => rfl })]
    simp; omega
  · rw [Fintype.card_congr (show Bm m ≃ Fin (m + 1) ⊕ Option (Fin m) from
      { toFun := fun b => match b with | .dig d => .inl d | .bhash => .inr none | .bE j => .inr (some j)
        invFun := fun x => match x with | .inl d => .dig d | .inr none => .bhash | .inr (some j) => .bE j
        left_inv := fun b => by cases b <;> rfl
        right_inv := fun x => by cases x with | inl _ => rfl | inr o => cases o <;> rfl })]
    simp; omega

/-- Top-level generator evaluation & base-`(m + 1)` encoding for `N0_above_Cm_iso`. -/
private def genSm {m : ℕ} : Qm m → SmElem m
  | .q0 => .top 0
  | .q1 => .top 1
  | .g i => .bot i

private def evalSmList {m : ℕ} (hm : 0 < m) : List (Qm m) → SmElem m → SmElem m
  | [], acc => acc
  | q :: qs, acc => evalSmList hm qs (mulSm hm acc (genSm q))

private lemma evalSmList_assoc {m : ℕ} (hm : 0 < m) (qs : List (Qm m)) (a b : SmElem m) :
    evalSmList hm qs (mulSm hm a b) = mulSm hm a (evalSmList hm qs b) := by
  letI : Semigroup (SmElem m) := instSemigroupSm hm
  induction qs generalizing a b with
  | nil => rfl
  | cons q qs ih =>
    simp only [evalSmList]
    have hass : mulSm hm (mulSm hm a b) (genSm q) = mulSm hm a (mulSm hm b (genSm q)) := mul_assoc a b (genSm q)
    rw [hass, ih]

private def encBaseM (m : ℕ) : ℕ → ℕ → List (Bm m)
  | 0, _ => []
  | n + 1, k => .dig ⟨k % (m + 1), Nat.mod_lt _ (Nat.succ_pos m)⟩ :: encBaseM m n (k / (m + 1))

/-- **Theorems 2 & 3 (`PROOF.md` §3):** For every integer `m ≥ 2`, `S^{(m)} = S[Y; ℕ₀, C_m; φ_m]`
is isomorphic as a semigroup to `Σ(A^{(m)})`. Setting `m = 2` gives Theorem 2 (`4` states, `6` symbols). -/
noncomputable def N0_above_Cm_iso (m : ℕ) (hm : 2 ≤ m) :
    letI : Semigroup (SmElem m) := instSemigroupSm (by omega)
    SmElem m ≃* (autM m hm).AutoSemigroup := by
  letI : Semigroup (SmElem m) := instSemigroupSm (by omega)
  have hm0 : 0 < m := by omega
  let θ : MealyAut.QPlus (Qm m) →ₙ* SmElem m :=
    { toFun := fun u => match u with | ⟨[], h⟩ => absurd rfl h | ⟨q :: qs, _⟩ => evalSmList hm0 qs (genSm q)
      map_mul' := fun ⟨u, hu⟩ ⟨v, hv⟩ => by
        cases u with
        | nil => exact absurd rfl hu
        | cons q qs =>
          cases v with
          | nil => exact absurd rfl hv
          | cons r rs =>
            change evalSmList hm0 (qs ++ r :: rs) (genSm q) =
              mulSm hm0 (evalSmList hm0 qs (genSm q)) (evalSmList hm0 rs (genSm r))
            have h : ∀ (l₁ l₂ : List (Qm m)) (acc : SmElem m),
                evalSmList hm0 (l₁ ++ l₂) acc = evalSmList hm0 l₂ (evalSmList hm0 l₁ acc) := by
              intro l₁ l₂; induction l₁ with | nil => intro _; rfl | cons a as ih => intro acc; exact ih _
            rw [h, evalSmList, evalSmList_assoc] }
  let smMod : SmElem m → ℕ
    | .top k => k % m
    | .bot i => i.val
  let smOut (s : SmElem m) (σ : Bm m) : Bm m :=
    match s, σ with
    | .top k, .dig d => .dig ⟨(d.val + k) % (m + 1), Nat.mod_lt _ (by omega)⟩
    | .bot _, .dig _ => .bhash
    | _, .bhash => .bhash
    | s, .bE j => .bE ⟨(j.val + smMod s) % m, Nat.mod_lt _ hm0⟩
  let smNext (s : SmElem m) (σ : Bm m) : SmElem m :=
    match s, σ with
    | .top k, .dig d => .top ((d.val + k) / (m + 1))
    | .bot i, .dig d => .bot ⟨(i.val + d.val) % m, Nat.mod_lt _ hm0⟩
    | .top 0, .bhash => .top 0
    | .top (k + 1), .bhash => .bot ⟨(k + 1) % m, Nat.mod_lt _ hm0⟩
    | .bot i, .bhash => .bot i
    | _, .bE _ => .top 0
  have hsingle : ∀ (q : Qm m) (τ : Bm m),
      (autM m hm).out q τ = smOut (genSm q) τ ∧ genSm ((autM m hm).next q τ) = smNext (genSm q) τ := by
    intro q τ
    cases q with
    | q0 =>
      cases τ with
      | dig d =>
        simp [autM, genSm, smOut, smNext, Nat.mod_eq_of_lt d.isLt, Nat.div_eq_of_lt d.isLt]
      | bhash => exact ⟨rfl, rfl⟩
      | bE j =>
        simp [autM, genSm, smOut, smNext, smMod, Nat.mod_eq_of_lt j.isLt]
    | q1 =>
      cases τ with
      | dig d =>
        simp only [autM, genSm, smOut, smNext]
        by_cases hlt : d.val < m
        · simp only [hlt, ↓reduceDIte, ↓reduceIte]
          have hlt1 : d.val + 1 < m + 1 := by omega
          exact ⟨by congr 1; apply Fin.ext; exact (Nat.mod_eq_of_lt hlt1).symm,
                 by congr 1; exact (Nat.div_eq_of_lt hlt1).symm⟩
        · have hdeq : d.val = m := by omega
          simp [hdeq, Nat.mod_self, Nat.div_self (by omega : 0 < m + 1)]
      | bhash => exact ⟨rfl, rfl⟩
      | bE j =>
        simp [autM, genSm, smOut, smNext, smMod, Nat.add_mod]
    | g i =>
      cases τ with
      | dig d => exact ⟨rfl, rfl⟩
      | bhash => exact ⟨rfl, rfl⟩
      | bE j => exact ⟨rfl, rfl⟩
  have hcomp : ∀ (s : SmElem m) (q : Qm m) (τ : Bm m),
      smOut (genSm q) (smOut s τ) = smOut (mulSm hm0 s (genSm q)) τ ∧
      mulSm hm0 (smNext s τ) (smNext (genSm q) (smOut s τ)) = smNext (mulSm hm0 s (genSm q)) τ := by
    intro s q τ
    cases q with
    | q0 =>
      have h1 : ∀ x : SmElem m, mulSm hm0 x (.top 0) = x := fun x => by
        cases x with
        | top k => rfl
        | bot i => change SmElem.bot ⟨(i.val + 0) % m, _⟩ = _; congr 1; apply Fin.ext; simp [Nat.mod_eq_of_lt i.isLt]
      have h2 : ∀ τ' : Bm m, smOut (genSm .q0) τ' = τ' := fun τ' => (hsingle .q0 τ').1.symm
      have h3 : ∀ τ' : Bm m, smNext (genSm .q0) τ' = .top 0 := fun τ' => (hsingle .q0 τ').2.symm
      change smOut (genSm .q0) (smOut s τ) = smOut (mulSm hm0 s (.top 0)) τ ∧
        mulSm hm0 (smNext s τ) (smNext (genSm .q0) (smOut s τ)) = smNext (mulSm hm0 s (.top 0)) τ
      rw [h1, h2, h3, h1]; exact ⟨rfl, rfl⟩
    | q1 =>
      cases s with
      | top k =>
        cases τ with
        | dig d =>
          change smOut (.top 1) (.dig ⟨(d.val + k) % (m + 1), _⟩) = smOut (.top (k + 1)) (.dig d) ∧
            SmElem.top ((d.val + k) / (m + 1) + ((d.val + k) % (m + 1) + 1) / (m + 1)) =
            SmElem.top ((d.val + (k + 1)) / (m + 1))
          constructor
          · simp only [smOut]; congr 1; apply Fin.ext; dsimp only; simp [Nat.mod_add_mod, Nat.add_assoc]
          · congr 1
            set q0 := (d.val + k) / (m + 1)
            set r0 := (d.val + k) % (m + 1)
            have hdiv : d.val + k = (m + 1) * q0 + r0 := (Nat.div_add_mod _ _).symm
            have hrlt : r0 < m + 1 := Nat.mod_lt _ (by omega)
            by_cases hrm : r0 < m
            · have h1 : (r0 + 1) / (m + 1) = 0 := Nat.div_eq_of_lt (by omega)
              have h2 : d.val + (k + 1) = (m + 1) * q0 + (r0 + 1) := by linarith
              rw [h1, add_zero, h2, Nat.mul_add_div (by omega), Nat.div_eq_of_lt (by omega), add_zero]
            · have hreq : r0 = m := by omega
              have h1 : (r0 + 1) / (m + 1) = 1 := by rw [hreq]; exact Nat.div_self (by omega)
              have h2 : d.val + (k + 1) = (m + 1) * (q0 + 1) := by linarith
              rw [h1, h2, Nat.mul_div_cancel_left (q0 + 1) (by omega)]
        | bhash =>
          cases k with
          | zero => simp [smOut, smNext, genSm, mulSm]
          | succ k' => simp [smOut, smNext, genSm, mulSm, Nat.mod_add_mod]
        | bE j =>
          simp [smOut, smNext, smMod, genSm, mulSm, Nat.add_mod_mod, Nat.mod_add_mod, Nat.add_assoc]
      | bot i =>
        cases τ with
        | dig d =>
          refine ⟨rfl, ?_⟩
          simp only [smOut, smNext, genSm, mulSm]
          congr 1; apply Fin.ext; dsimp only
          simp [Nat.mod_add_mod, Nat.add_right_comm]
        | bhash => simp [smOut, smNext, genSm, mulSm]
        | bE j =>
          simp [smOut, smNext, smMod, genSm, mulSm, Nat.add_mod_mod, Nat.mod_add_mod, Nat.add_assoc]
    | g r =>
      cases s with
      | top k =>
        cases τ with
        | dig d =>
          refine ⟨rfl, ?_⟩
          simp only [smOut, smNext, genSm, mulSm]
          congr 1; apply Fin.ext; dsimp only
          set q0 := (d.val + k) / (m + 1)
          set r0 := (d.val + k) % (m + 1)
          have hdiv : d.val + k = (m + 1) * q0 + r0 := (Nat.div_add_mod _ _).symm
          have hcong : (q0 + (r.val + r0)) % m = ((k + r.val) % m + d.val) % m := by
            have h1 : k + r.val + d.val = (q0 + (r.val + r0)) + m * q0 := by linarith
            calc (q0 + (r.val + r0)) % m
                = ((q0 + (r.val + r0)) + m * q0) % m := (Nat.add_mul_mod_self_left _ _ _).symm
              _ = (k + r.val + d.val) % m := by rw [← h1]
              _ = ((k + r.val) % m + d.val) % m := by simp [Nat.mod_add_mod]
          simpa [Nat.add_mod_mod] using hcong
        | bhash =>
          cases k with
          | zero => simp [smOut, smNext, genSm, mulSm, Nat.mod_eq_of_lt r.isLt]
          | succ k' => simp [smOut, smNext, genSm, mulSm, Nat.mod_add_mod]
        | bE j =>
          simp [smOut, smNext, smMod, genSm, mulSm, Nat.add_mod_mod, Nat.mod_add_mod, Nat.add_assoc]
      | bot i =>
        cases τ with
        | dig d =>
          refine ⟨rfl, ?_⟩
          simp only [smOut, smNext, genSm, mulSm]
          congr 1; apply Fin.ext; dsimp only
          simp [Nat.mod_add_mod, Nat.add_right_comm]
        | bhash => simp [smOut, smNext, genSm, mulSm]
        | bE j =>
          simp [smOut, smNext, smMod, genSm, mulSm, Nat.add_mod_mod, Nat.mod_add_mod, Nat.add_assoc]
  have hstep_eq : ∀ (u : MealyAut.QPlus (Qm m)) (σ : Bm m),
      (autM m hm).outWord u.1 σ = smOut (θ u) σ ∧
      θ ⟨(autM m hm).nextWord u.1 σ, (autM m hm).nextWord_ne_nil u.2 σ⟩ = smNext (θ u) σ := by
    rintro ⟨u, hu⟩ σ
    induction hn : u.length using Nat.strong_induction_on generalizing u σ with
    | ind n ih =>
      have hu_split : ∃ pref q, u = pref ++ [q] := by
        rcases List.eq_nil_or_concat u with rfl | ⟨pref, q, rfl⟩
        · exact absurd rfl hu
        · exact ⟨pref, q, List.concat_eq_append ..⟩
      obtain ⟨pref, q, rfl⟩ := hu_split
      cases pref with
      | nil =>
        simpa [MealyAut.outWord, MealyAut.nextWord, θ, evalSmList] using hsingle q σ
      | cons p ps =>
        let u₁ : MealyAut.QPlus (Qm m) := ⟨p :: ps, by simp⟩
        let u₂ : MealyAut.QPlus (Qm m) := ⟨[q], by simp⟩
        have hmul : (⟨(p :: ps) ++ [q], hu⟩ : MealyAut.QPlus (Qm m)) = u₁ * u₂ := rfl
        have hlen : u₁.1.length < n := by simp [u₁] at hn ⊢; omega
        obtain ⟨ho1, hn1⟩ := ih u₁.1.length hlen u₁.1 u₁.2 σ rfl
        obtain ⟨ho2, hn2⟩ := hsingle q (smOut (θ u₁) σ)
        have hθmul : θ ⟨(p :: ps) ++ [q], hu⟩ = mulSm hm0 (θ u₁) (genSm q) := by
          have : θ ⟨(p :: ps) ++ [q], hu⟩ = θ u₁ * θ u₂ := by rw [hmul, map_mul]
          exact this
        have hout_eq : (autM m hm).outWord ((p :: ps) ++ [q]) σ = smOut (mulSm hm0 (θ u₁) (genSm q)) σ := by
          change (autM m hm).outWord (u₁.1 ++ [q]) σ = _
          rw [(autM m hm).outWord_append, ho1]; simp only [MealyAut.outWord]; rw [ho2, (hcomp (θ u₁) q σ).1]
        have hnext_eq : θ ⟨(autM m hm).nextWord ((p :: ps) ++ [q]) σ, (autM m hm).nextWord_ne_nil hu σ⟩ =
            smNext (mulSm hm0 (θ u₁) (genSm q)) σ := by
          let w₁ : MealyAut.QPlus (Qm m) := ⟨(autM m hm).nextWord u₁.1 σ, (autM m hm).nextWord_ne_nil u₁.2 σ⟩
          let w₂ : MealyAut.QPlus (Qm m) := ⟨[(autM m hm).next q ((autM m hm).outWord u₁.1 σ)], by simp⟩
          have hcat : (⟨(autM m hm).nextWord ((p :: ps) ++ [q]) σ, (autM m hm).nextWord_ne_nil hu σ⟩ : MealyAut.QPlus (Qm m)) = w₁ * w₂ :=
            Subtype.ext ((autM m hm).nextWord_append u₁.1 [q] σ)
          rw [hcat, map_mul, hn1]; dsimp only [w₂]; rw [ho1]
          change mulSm hm0 (smNext (θ u₁) σ) (genSm ((autM m hm).next q (smOut (θ u₁) σ))) = _
          rw [hn2, (hcomp (θ u₁) q σ).2]
        rw [hθmul]
        exact ⟨hout_eq, hnext_eq⟩
  have hact_zero : ∀ (n : ℕ) (k : ℕ) (u : MealyAut.QPlus (Qm m)),
      θ u = .top k → (autM m hm).actWord u.1 (List.replicate n (.dig ⟨0, by omega⟩)) = encBaseM m n k := by
    intro n; induction n with
    | zero => intro k u _; exact (autM m hm).actWord_nil u.1
    | succ n ih =>
      intro k u hth
      change (autM m hm).actWord u.1 (.dig ⟨0, by omega⟩ :: List.replicate n (.dig ⟨0, by omega⟩)) = _
      rw [(autM m hm).actWord_cons]
      obtain ⟨ho, hn⟩ := hstep_eq u (.dig ⟨0, by omega⟩)
      rw [hth] at ho hn
      simp only [smOut, smNext, zero_add] at ho hn
      rw [ho, ih (k / (m + 1)) _ hn]
      rfl
  have henc_inj : ∀ (n a b : ℕ), a < (m + 1) ^ n → b < (m + 1) ^ n → encBaseM m n a = encBaseM m n b → a = b := by
    intro n; induction n with
    | zero => intro a b ha hb _; simp at ha hb; omega
    | succ n ih =>
      intro a b ha hb heq
      simp only [encBaseM, List.cons.injEq, Bm.dig.injEq, Fin.ext_iff] at heq
      have hdiv_eq : a / (m + 1) = b / (m + 1) :=
        ih (a / (m + 1)) (b / (m + 1))
          (Nat.div_lt_of_lt_mul (by rwa [pow_succ'] at ha))
          (Nat.div_lt_of_lt_mul (by rwa [pow_succ'] at hb)) heq.2
      calc a = (m + 1) * (a / (m + 1)) + a % (m + 1) := (Nat.div_add_mod a (m + 1)).symm
        _ = (m + 1) * (b / (m + 1)) + b % (m + 1) := by rw [hdiv_eq, heq.1]
        _ = b := Nat.div_add_mod b (m + 1)
  refine (autM m hm).mulEquivOfAction θ ?_ ?_ ?_
  · -- Surjectivity
    intro s; cases s with
    | bot i => exact ⟨⟨[.g i], by simp⟩, rfl⟩
    | top k =>
      cases k with
      | zero => exact ⟨⟨[.q0], by simp⟩, rfl⟩
      | succ k' =>
        refine ⟨⟨List.replicate (k' + 1) .q1, fun h => by have := congrArg List.length h; simp at this⟩, ?_⟩
        suffices h : ∀ (r a : ℕ), evalSmList hm0 (List.replicate r .q1) (.top a) = .top (a + r) by
          change evalSmList hm0 (List.replicate k' .q1) (.top 1) = .top (k' + 1)
          rw [h k' 1, Nat.add_comm]
        intro r; induction r with
        | zero => intro a; rfl
        | succ r ih =>
          intro a
          change evalSmList hm0 (List.replicate r .q1) (.top (a + 1)) = .top (a + (r + 1))
          rw [ih (a + 1)]; congr 1; omega
  · -- Soundness
    exact (autM m hm).wreath_sound θ fun u v huv σ => by
      obtain ⟨h1, h2⟩ := hstep_eq u σ
      obtain ⟨h3, h4⟩ := hstep_eq v σ
      exact ⟨by rw [h1, h3, huv], by rw [h2, h4, huv]⟩
  · -- Injectivity
    intro u v hact
    by_contra hne
    rcases hu : θ u with ku | iu <;> rcases hv : θ v with kv | iv
    · let n := max ku kv + 1
      have hpow : ∀ x : ℕ, x < (m + 1) ^ (x + 1) := fun x => by
        calc x < 2 ^ x := Nat.lt_two_pow_self
          _ ≤ (m + 1) ^ x := Nat.pow_le_pow_left (by omega) x
          _ ≤ (m + 1) ^ (x + 1) := Nat.pow_le_pow_right (by omega) (Nat.le_succ x)
      have hku : ku < (m + 1) ^ n := lt_of_le_of_lt (le_max_left _ _) (hpow (max ku kv))
      have hkv : kv < (m + 1) ^ n := lt_of_le_of_lt (le_max_right _ _) (hpow (max ku kv))
      have h1 : (autM m hm).actWord u.1 (List.replicate n (.dig ⟨0, by omega⟩)) =
          (autM m hm).actWord v.1 (List.replicate n (.dig ⟨0, by omega⟩)) :=
        hact (List.replicate n (.dig ⟨0, by omega⟩))
      rw [hact_zero n ku u hu, hact_zero n kv v hv] at h1
      exact hne (hu.trans ((congrArg SmElem.top (henc_inj n ku kv hku hkv h1)).trans hv.symm))
    · have h1 : (autM m hm).actWord u.1 (.dig ⟨0, by omega⟩ :: []) =
          (autM m hm).actWord v.1 (.dig ⟨0, by omega⟩ :: []) := hact [.dig ⟨0, by omega⟩]
      rw [(autM m hm).actWord_cons, (autM m hm).actWord_cons] at h1
      have ho := congrArg List.head? h1
      simp only [List.head?_cons, Option.some.injEq] at ho
      rw [(hstep_eq u _).1, (hstep_eq v _).1, hu, hv] at ho
      simp [smOut] at ho
    · have h1 : (autM m hm).actWord u.1 (.dig ⟨0, by omega⟩ :: []) =
          (autM m hm).actWord v.1 (.dig ⟨0, by omega⟩ :: []) := hact [.dig ⟨0, by omega⟩]
      rw [(autM m hm).actWord_cons, (autM m hm).actWord_cons] at h1
      have ho := congrArg List.head? h1
      simp only [List.head?_cons, Option.some.injEq] at ho
      rw [(hstep_eq u _).1, (hstep_eq v _).1, hu, hv] at ho
      simp [smOut] at ho
    · have h1 : (autM m hm).actWord u.1 (.bE ⟨0, hm0⟩ :: []) =
          (autM m hm).actWord v.1 (.bE ⟨0, hm0⟩ :: []) := hact [.bE ⟨0, hm0⟩]
      rw [(autM m hm).actWord_cons, (autM m hm).actWord_cons] at h1
      have ho := congrArg List.head? h1
      simp only [List.head?_cons, Option.some.injEq] at ho
      rw [(hstep_eq u _).1, (hstep_eq v _).1, hu, hv] at ho
      simp only [smOut, smMod, zero_add, Nat.mod_eq_of_lt iu.isLt, Nat.mod_eq_of_lt iv.isLt,
        Bm.bE.injEq, Fin.ext_iff] at ho
      exact hne (hu.trans ((congrArg SmElem.bot (Fin.ext ho)).trans hv.symm))

/-- `q₀` acts as the identity on all of `(B^{(m)})^*` (so `S^{(m)}` is also an automaton monoid). -/
theorem autM_q0_identity (m : ℕ) (hm : 2 ≤ m) (α : List (Bm m)) :
    (autM m hm).actState .q0 α = α := by
  induction α with
  | nil => rfl
  | cons σ α ih =>
    change (autM m hm).out .q0 σ :: (autM m hm).actState ((autM m hm).next .q0 σ) α = σ :: α
    exact congrArg (σ :: ·) ih

/-- **Main Theorem (Disproof of BOTH Strong-Semilattice Conjectures of Brough & Cain 2016/2017 §7):**
1. `F₂` above `C₂` is isomorphic to `Σ(A₁)` for the 4-state, 5-symbol complete Mealy automaton `A₁`.
2. `ℕ₀` above `C₂` is isomorphic to `Σ(A^{(2)})` for the 4-state, 6-symbol complete Mealy automaton `A^{(2)}` (an automaton monoid).
3. For every `m ≥ 2`, `ℕ₀` above `C_m` is isomorphic to `Σ(A^{(m)})` (`m + 2` states, `2m + 2` symbols). -/
theorem brough_cain_both_conjectures_disproved :
    (Nonempty (S1Elem ≃* aut1.AutoSemigroup) ∧ Fintype.card Q1 = 4 ∧ Fintype.card B1 = 5) ∧
    (∀ (m : ℕ) (hm : 2 ≤ m),
      letI : Semigroup (SmElem m) := instSemigroupSm (by omega)
      Nonempty (SmElem m ≃* (autM m hm).AutoSemigroup) ∧
      Fintype.card (Qm m) = m + 2 ∧
      Fintype.card (Bm m) = 2 * m + 2 ∧
      ∀ α : List (Bm m), (autM m hm).actState .q0 α = α) :=
  ⟨⟨⟨F2_above_C2_iso⟩, aut1_card.1, aut1_card.2⟩,
   fun m hm => ⟨⟨N0_above_Cm_iso m hm⟩, (autM_card m hm).1, (autM_card m hm).2, autM_q0_identity m hm⟩⟩

end OpenMath.BroughCain2016SemilatticeC2
