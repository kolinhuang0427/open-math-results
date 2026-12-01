import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Group.Submonoid.Basic
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.SplitIfs
import Mathlib.Tactic.Tauto

/-!
# Tesson–Thérien (2001/2002): Refutation of the Polynomial Length Property for `BA_2`, Conjecture 4, and Division Closure of PLP

100% unconditional Lean 4 formalization of the refutation in
`targets/tesson-2001-plp-ba2/COUNTEREXAMPLE.md`, together with an unconditional Lean 4 proof of
Tesson–Thérien Theorem 14 (`U_1 ∘ C_2` has the PLP over every finite alphabet), resolving the
25-year-old open problems from:

> Pascal Tesson and Denis Thérien,
> *"The Computing Power of Programs over Finite Monoids"*,
> `ECCC TR01-005` (2001) / *Journal of Automata, Languages and Combinatorics* **7**(2):247–258 (2002),
> Conjecture 4 (p. 5), Section 4 (p. 9), Theorem 14 (p. 10), and Section 5 (p. 12).

## Structure of this formalization
- **Section 1:** Exact finite monoids `BA2` (6-element aperiodic Brandt inverse monoid), `U1`, `C2`,
  and wreath product `WreathU1C2` (`U_1 ∘ C_2`, 8 elements), exact `TR01-005` `MProgram`,
  `Recognizes`, `IsUniversal`, `HasPLP` (including equivalence between `≤ N^k` and exact `= N^k`
  for `N ≥ 1`), monoid division `Divides`, and **Lemma 7** (`BA_2 ≺ U_1 ∘ C_2` via an explicit
  7-element submonoid `S` and surjective homomorphism `θ : S →* BA2`).
- **Section 2 (Lemma 1):** Pure-literal normal form (`T ≤ 4L`) and exact 6-case prefix-sum
  characterization of `BA2`-programs over `{0, 1}^d`.
- **Section 3 (Lemma 2):** Explicit witness set `X_m` (`2m + 6` points), excluded point `y*`,
  recursive pure-literal walk `W_m` (`|W_m| = 2^{m+2}`), and `BA2`-program `Φ_m` (`|Φ_m| = 2^{m+4}`)
  recognizing `M_m = L_m × L_m` with accepting set `{1, ab}`.
- **Section 4 (Lemma 3):** Exact mod-2 counting upper bound `|L_m| ≤ 2^{m+4} < 2^{n-3}` (`m ≥ 4`).
- **Section 5 (Lemma 4):** Exponential weight-forcing lemma (`‖w‖₁ ≥ 2^{m+2}`).
- **Section 6 (Lemma 5, Theorem 1 & Corollary 1):** Subcube obstruction (Case 2) + affine
  weight-forcing (Case 1) proving `|ψ| ≥ 2^m` for `M_m` (`N = 4m + 8`), dummy-bit extension to
  all `N ≥ 24` (`|ψ| ≥ 2^{(N-8)/4}`), and `¬ HasPLP BA2 A` for every finite alphabet `|A| ≥ 2`.
- **Section 7 (Lemma 6):** Self-contained proof of `TR01-005` Lemma 13 (`BA2` cannot recognize
  `PARITY_n` for `n ≥ 5`, hence `¬ IsUniversal BA2 A` for every `|A| ≥ 2`).
- **Section 8 (Unconditional `TR01-005` Theorem 14 & Corollaries 2–3):** Elementary GF(2) Gaussian
  elimination proving `HasPLP WreathU1C2 A` unconditionally for **every** finite alphabet `A`
  (with explicit exact-output cubic length bound `≤ 8N^3 + 12N^2 + 7N + 1 ≤ N^7` on `Bool`),
  yielding unconditional refutations of Conjecture 4, the variety conjecture
  `PLP = (DA * G) ∩ M_nil`, and closure of PLP under division (plus explicit polynomial-length
  `U_1 ∘ C_2`-programs vs. exponential `2^m` `BA_2` lower bound on the exact same languages `M_m`).
- **Section 9:** Anti-vacuity concrete witnesses and `#print axioms` on every main theorem.
-/

namespace OpenMath.Tesson2001PlpBa2

/-! ## Section 1: Monoids `BA_2`, `U_1`, `C_2`, `U_1 ∘ C_2`, Programs, PLP, and Lemma 7 -/

section MonoidsAndPrograms

/-- The 6-element aperiodic Brandt inverse monoid `BA_2 = {1, a, b, ab, ba, 0}` (`TR01-005`, p. 3). -/
inductive BA2 : Type
  | one
  | a
  | b
  | ab
  | ba
  | zero
  deriving DecidableEq, Repr

def BA2.mul : BA2 → BA2 → BA2
  | .one, y => y
  | x, .one => x
  | .a, .b => .ab
  | .a, .ba => .a
  | .b, .a => .ba
  | .b, .ab => .b
  | .ab, .a => .a
  | .ab, .ab => .ab
  | .ba, .b => .b
  | .ba, .ba => .ba
  | _, _ => .zero

instance : Fintype BA2 where
  elems := {.one, .a, .b, .ab, .ba, .zero}
  complete := fun x => by cases x <;> decide

instance : Monoid BA2 where
  mul := BA2.mul
  one := .one
  mul_assoc x y z := by cases x <;> cases y <;> cases z <;> rfl
  one_mul x := by cases x <;> rfl
  mul_one x := by cases x <;> rfl

lemma ba2_card : Fintype.card BA2 = 6 := by decide

lemma ba2_zero_mul (x : BA2) : BA2.zero * x = BA2.zero := by cases x <;> rfl
lemma ba2_mul_zero (x : BA2) : x * BA2.zero = BA2.zero := by cases x <;> rfl

/-- `BA_2` is aperiodic: `x^3 = x^2` for every `x ∈ BA_2` (`TR01-005`, p. 3). -/
theorem ba2_aperiodic : ∀ x : BA2, x ^ 3 = x ^ 2 := by
  intro x; cases x <;> rfl

private lemma ba2_unit_inv_eq :
    ∀ e x y : BA2, x * e = x → e * x = x → x * y = e → y * x = e → x = e := by
  decide

/-- Every semigroup-theoretic subgroup inside `BA_2` (with arbitrary idempotent identity `e`) is trivial. -/
theorem ba2_all_subgroups_trivial :
    ∀ (e : BA2) (H : Finset BA2),
      e ∈ H → e * e = e →
      (∀ x ∈ H, ∀ y ∈ H, x * y ∈ H) →
      (∀ x ∈ H, x * e = x ∧ e * x = x) →
      (∀ x ∈ H, ∃ y ∈ H, x * y = e ∧ y * x = e) →
      H.card = 1 := by
  intro e H he _ _ hunit hinv
  have hsub : H = {e} := by
    ext x
    simp only [Finset.mem_singleton]
    constructor
    · intro hx
      rcases hunit x hx with ⟨hxe, hex⟩
      rcases hinv x hx with ⟨y, _, hxy, hyx⟩
      exact ba2_unit_inv_eq e x y hxe hex hxy hyx
    · rintro rfl; exact he
  rw [hsub, Finset.card_singleton]

private lemma ba2_inv_unique :
    ∀ x y z : BA2, x * y * x = x → y * x * y = y → x * z * x = x → z * x * z = z → y = z := by
  decide

/-- `BA_2` is an inverse monoid: every element has a unique Moore–Penrose inverse `y`. -/
theorem ba2_inverse_monoid :
    ∀ x : BA2, ∃! y : BA2, x * y * x = x ∧ y * x * y = y := by
  intro x
  cases x
  · exact ⟨.one, ⟨rfl, rfl⟩, fun y hy => ba2_inv_unique .one y .one hy.1 hy.2 rfl rfl⟩
  · exact ⟨.b, ⟨rfl, rfl⟩, fun y hy => ba2_inv_unique .a y .b hy.1 hy.2 rfl rfl⟩
  · exact ⟨.a, ⟨rfl, rfl⟩, fun y hy => ba2_inv_unique .b y .a hy.1 hy.2 rfl rfl⟩
  · exact ⟨.ab, ⟨rfl, rfl⟩, fun y hy => ba2_inv_unique .ab y .ab hy.1 hy.2 rfl rfl⟩
  · exact ⟨.ba, ⟨rfl, rfl⟩, fun y hy => ba2_inv_unique .ba y .ba hy.1 hy.2 rfl rfl⟩
  · exact ⟨.zero, ⟨rfl, rfl⟩, fun y hy => ba2_inv_unique .zero y .zero hy.1 hy.2 rfl rfl⟩

/-- Involution automorphism of `BA_2` swapping `a ↔ b` and `ab ↔ ba`. -/
def BA2.swap : BA2 →* BA2 where
  toFun
    | .one => .one
    | .a => .b
    | .b => .a
    | .ab => .ba
    | .ba => .ab
    | .zero => .zero
  map_one' := rfl
  map_mul' x y := by cases x <;> cases y <;> rfl

lemma BA2.swap_invol (x : BA2) : BA2.swap (BA2.swap x) = x := by cases x <;> rfl

/-- Two-element semilattice `U_1 = ({0, 1}, ·)` (`true = 1`, `false = 0`), generator of `J_1 ⊆ DA`. -/
structure U1 where
  val : Bool
  deriving DecidableEq, Repr

instance : Fintype U1 :=
  Fintype.ofEquiv Bool ⟨U1.mk, U1.val, fun _ => rfl, fun _ => rfl⟩

instance : CommMonoid U1 where
  mul x y := ⟨x.val && y.val⟩
  one := ⟨true⟩
  mul_assoc x y z := by cases x; cases y; cases z; exact congrArg U1.mk (Bool.and_assoc _ _ _)
  one_mul x := by cases x; exact congrArg U1.mk (Bool.true_and _)
  mul_one x := by cases x; exact congrArg U1.mk (Bool.and_true _)
  mul_comm x y := by cases x; cases y; exact congrArg U1.mk (Bool.and_comm _ _)

lemma u1_idempotent (x : U1) : x * x = x := by cases x; exact congrArg U1.mk (Bool.and_self _)
lemma u1_card : Fintype.card U1 = 2 := by decide

/-- Cyclic group `C_2 = ({0, 1}, + mod 2)` (`false = 0`, `true = 1`), generator of `G_2 ⊆ G`. -/
structure C2 where
  val : Bool
  deriving DecidableEq, Repr

instance : Fintype C2 :=
  Fintype.ofEquiv Bool ⟨C2.mk, C2.val, fun _ => rfl, fun _ => rfl⟩

instance : CommGroup C2 where
  mul x y := ⟨xor x.val y.val⟩
  one := ⟨false⟩
  inv x := x
  mul_assoc x y z := by cases x; cases y; cases z; exact congrArg C2.mk (Bool.xor_assoc _ _ _)
  one_mul x := by cases x; exact congrArg C2.mk (Bool.false_xor _)
  mul_one x := by cases x; exact congrArg C2.mk (Bool.xor_false _)
  mul_comm x y := by cases x; cases y; exact congrArg C2.mk (Bool.xor_comm _ _)
  inv_mul_cancel x := by cases x; exact congrArg C2.mk (Bool.xor_self _)

lemma c2_card : Fintype.card C2 = 2 := by decide

/-- The 8-element wreath product `U_1 ∘ C_2 = U_1^{C_2} × C_2` (`TR01-005`, §2.1, p. 2):
`((f0, f1), g1) * ((h0, h1), g2) = ((f0 && h_{g1}, f1 && h_{!g1}), g1 ^^ g2)`. -/
structure WreathU1C2 where
  f0 : Bool
  f1 : Bool
  g : Bool
  deriving DecidableEq, Repr

instance : Fintype WreathU1C2 :=
  Fintype.ofEquiv (Bool × Bool × Bool)
    ⟨fun ⟨a, b, c⟩ => ⟨a, b, c⟩, fun w => (w.f0, w.f1, w.g), fun _ => rfl, fun _ => rfl⟩

def WreathU1C2.mul (x y : WreathU1C2) : WreathU1C2 :=
  ⟨x.f0 && (if x.g then y.f1 else y.f0),
   x.f1 && (if x.g then y.f0 else y.f1),
   xor x.g y.g⟩

def WreathU1C2.one : WreathU1C2 := ⟨true, true, false⟩

instance : Monoid WreathU1C2 where
  mul := WreathU1C2.mul
  one := WreathU1C2.one
  mul_assoc x y z := by
    change WreathU1C2.mul (WreathU1C2.mul x y) z = WreathU1C2.mul x (WreathU1C2.mul y z)
    cases x with | mk x0 x1 xg =>
    cases y with | mk y0 y1 yg =>
    cases z with | mk z0 z1 zg =>
    cases xg <;> cases yg <;> simp [WreathU1C2.mul, Bool.and_assoc]
  one_mul x := by
    change WreathU1C2.mul WreathU1C2.one x = x
    cases x; simp [WreathU1C2.mul, WreathU1C2.one]
  mul_one x := by
    change WreathU1C2.mul x WreathU1C2.one = x
    cases x with | mk x0 x1 xg => cases xg <;> simp [WreathU1C2.mul, WreathU1C2.one]

lemma wreathU1C2_card : Fintype.card WreathU1C2 = 8 := by decide

/-- Monoid division `M₁ ≺ M₂`: `M₁` is a homomorphic image of a submonoid `S ≤ M₂`. -/
def Divides (M₁ M₂ : Type) [Monoid M₁] [Monoid M₂] : Prop :=
  ∃ (S : Submonoid M₂) (θ : S →* M₁), Function.Surjective θ

private lemma wreath_mul_ne_ttt :
    ∀ x y : WreathU1C2, x ≠ ⟨true, true, true⟩ → y ≠ ⟨true, true, true⟩ →
      x * y ≠ ⟨true, true, true⟩ := by
  decide

/-- **Lemma 7 (`COUNTEREXAMPLE.md`):** Explicit division `BA_2 ≺ U_1 ∘ C_2` via the 7-element
submonoid `S = (U_1 ∘ C_2) \ {((1, 1), 1)}` and explicit surjective homomorphism `θ : S →* BA2`. -/
def submonoidS : Submonoid WreathU1C2 where
  carrier := {w | w ≠ ⟨true, true, true⟩}
  one_mem' := by decide
  mul_mem' {a b} ha hb := wreath_mul_ne_ttt a b ha hb

def thetaMap : WreathU1C2 → BA2
  | ⟨true, true, false⟩ => .one
  | ⟨true, false, true⟩ => .a
  | ⟨false, true, true⟩ => .b
  | ⟨true, false, false⟩ => .ab
  | ⟨false, true, false⟩ => .ba
  | _ => .zero

private lemma thetaMap_mul :
    ∀ x y : WreathU1C2, x ≠ ⟨true, true, true⟩ → y ≠ ⟨true, true, true⟩ →
      thetaMap (x * y) = thetaMap x * thetaMap y := by
  decide

def thetaHom : submonoidS →* BA2 where
  toFun w := thetaMap w.1
  map_one' := rfl
  map_mul' x y := thetaMap_mul x.1 y.1 x.2 y.2

/-- Explicit section `BA2 → submonoidS` satisfying `thetaHom (ba2Section x) = x`. -/
def ba2Section : BA2 → submonoidS
  | .one => ⟨⟨true, true, false⟩, show (⟨true, true, false⟩ : WreathU1C2) ≠ ⟨true, true, true⟩ by decide⟩
  | .a => ⟨⟨true, false, true⟩, show (⟨true, false, true⟩ : WreathU1C2) ≠ ⟨true, true, true⟩ by decide⟩
  | .b => ⟨⟨false, true, true⟩, show (⟨false, true, true⟩ : WreathU1C2) ≠ ⟨true, true, true⟩ by decide⟩
  | .ab => ⟨⟨true, false, false⟩, show (⟨true, false, false⟩ : WreathU1C2) ≠ ⟨true, true, true⟩ by decide⟩
  | .ba => ⟨⟨false, true, false⟩, show (⟨false, true, false⟩ : WreathU1C2) ≠ ⟨true, true, true⟩ by decide⟩
  | .zero => ⟨⟨false, false, false⟩, show (⟨false, false, false⟩ : WreathU1C2) ≠ ⟨true, true, true⟩ by decide⟩

lemma thetaHom_ba2Section (x : BA2) : thetaHom (ba2Section x) = x := by
  cases x <;> rfl

theorem lemma7_ba2_divides_u1_wreath_c2 : Divides BA2 WreathU1C2 :=
  ⟨submonoidS, thetaHom, fun x => ⟨ba2Section x, thetaHom_ba2Section x⟩⟩

/-- Exact `TR01-005` (§2.2, p. 4) `N`-input `M`-program over alphabet `A`:
a list of instructions `(i_j, f_j)` with `i_j : Fin N` and `f_j : A → M`. -/
abbrev MProgram (M : Type) (A : Type) (N : ℕ) := List (Fin N × (A → M))

/-- Evaluation `φ(z) = f_1(z_{i_1}) · … · f_s(z_{i_s}) ∈ M` (`TR01-005`, p. 4). -/
def MProgram.eval {M A : Type} [Monoid M] {N : ℕ}
    (φ : MProgram M A N) (z : Fin N → A) : M :=
  (φ.map (fun ins => ins.2 (z ins.1))).prod

@[simp] lemma MProgram.eval_nil {M A : Type} [Monoid M] {N : ℕ} (z : Fin N → A) :
    MProgram.eval ([] : MProgram M A N) z = 1 := rfl

@[simp] lemma MProgram.eval_cons {M A : Type} [Monoid M] {N : ℕ}
    (ins : Fin N × (A → M)) (φ : MProgram M A N) (z : Fin N → A) :
    MProgram.eval (ins :: φ) z = ins.2 (z ins.1) * MProgram.eval φ z := by
  simp [MProgram.eval]

lemma MProgram.eval_append {M A : Type} [Monoid M] {N : ℕ}
    (φ₁ φ₂ : MProgram M A N) (z : Fin N → A) :
    MProgram.eval (φ₁ ++ φ₂) z = MProgram.eval φ₁ z * MProgram.eval φ₂ z := by
  simp [MProgram.eval, List.map_append, List.prod_append]

/-- Language recognition by `(φ, F)`: `L = {z ∈ A^N | φ(z) ∈ F}` (`TR01-005`, p. 4). -/
def Recognizes {M A : Type} [Monoid M] {N : ℕ}
    (φ : MProgram M A N) (F : Set M) (L : Set (Fin N → A)) : Prop :=
  ∀ z : Fin N → A, φ.eval z ∈ F ↔ z ∈ L

/-- Universality (`TR01-005`, p. 4): every `N`-input language over `A` is recognized by some `M`-program. -/
def IsUniversal (M A : Type) [Monoid M] : Prop :=
  ∀ (N : ℕ) (L : Set (Fin N → A)), ∃ (φ : MProgram M A N) (F : Set M), Recognizes φ F L

/-- Polynomial Length Property (`TR01-005`, §2.2, p. 5):
there exists a constant `k` such that every `N`-input `M`-program has an equivalent `N`-input
`M`-program of length `≤ N^k`. -/
def HasPLP (M A : Type) [Monoid M] : Prop :=
  ∃ k : ℕ, ∀ (N : ℕ) (φ : MProgram M A N) (F : Set M),
    ∃ (ψ : MProgram M A N) (F' : Set M),
      ψ.length ≤ N ^ k ∧ ∀ z : Fin N → A, (ψ.eval z ∈ F') ↔ (φ.eval z ∈ F)

/-- Exact-length equivalence (`TR01-005`, p. 5): for `N ≥ 1`, any `M`-program of length `≤ B`
pads with identity instructions `(0, _ ↦ 1)` to exact length `B` without changing its output. -/
lemma MProgram.pad_to_exact_length {M A : Type} [Monoid M] {N B : ℕ} (hN : 1 ≤ N)
    (ψ : MProgram M A N) (hlen : ψ.length ≤ B) :
    ∃ ψ' : MProgram M A N, ψ'.length = B ∧ ∀ z, ψ'.eval z = ψ.eval z := by
  let pad : MProgram M A N := List.replicate (B - ψ.length) (⟨0, hN⟩, fun _ => 1)
  refine ⟨ψ ++ pad, by simp [pad]; omega, fun z => ?_⟩
  rw [MProgram.eval_append]
  have hpad : pad.eval z = 1 := by
    simp [pad, MProgram.eval, List.map_replicate, List.prod_replicate]
  rw [hpad, mul_one]

/-- Lifting any `BA2`-program to a same-length `WreathU1C2`-program via the division `BA2 ≺ U_1 ∘ C_2`. -/
def liftBA2ToWreath {A : Type} {N : ℕ} (φ : MProgram BA2 A N) : MProgram WreathU1C2 A N :=
  φ.map (fun ins => (ins.1, fun a => (ba2Section (ins.2 a)).1))

lemma liftBA2ToWreath_length {A : Type} {N : ℕ} (φ : MProgram BA2 A N) :
    (liftBA2ToWreath φ).length = φ.length := by
  simp [liftBA2ToWreath]

lemma liftBA2ToWreath_mem_and_eval {A : Type} {N : ℕ} (φ : MProgram BA2 A N) (z : Fin N → A) :
    ∃ h : (liftBA2ToWreath φ).eval z ∈ submonoidS,
      thetaHom ⟨(liftBA2ToWreath φ).eval z, h⟩ = φ.eval z := by
  induction φ with
  | nil =>
    exact ⟨submonoidS.one_mem, rfl⟩
  | cons ins rest ih =>
    rcases ih with ⟨hrest, heval⟩
    have h1 : (ba2Section (ins.2 (z ins.1))).1 ∈ submonoidS := (ba2Section (ins.2 (z ins.1))).2
    have hmul : (ba2Section (ins.2 (z ins.1))).1 * (liftBA2ToWreath rest).eval z ∈ submonoidS :=
      submonoidS.mul_mem h1 hrest
    refine ⟨by simpa [liftBA2ToWreath, MProgram.eval_cons] using hmul, ?_⟩
    have hstep := thetaHom.map_mul (ba2Section (ins.2 (z ins.1))) ⟨(liftBA2ToWreath rest).eval z, hrest⟩
    rw [thetaHom_ba2Section, heval] at hstep
    exact hstep

lemma liftBA2ToWreath_recognizes {A : Type} {N : ℕ}
    (φ : MProgram BA2 A N) (F : Set BA2) (L : Set (Fin N → A)) (hrec : Recognizes φ F L) :
    Recognizes (liftBA2ToWreath φ) {w | ∃ h : w ∈ submonoidS, thetaHom ⟨w, h⟩ ∈ F} L := by
  intro z
  rcases liftBA2ToWreath_mem_and_eval φ z with ⟨hmem, hev⟩
  constructor
  · rintro ⟨_, hF⟩
    exact (hrec z).mp (by rwa [← hev])
  · intro hz
    exact ⟨hmem, by rw [hev]; exact (hrec z).mpr hz⟩

end MonoidsAndPrograms

/-! ## Section 2: Lemma 1 — Pure-Literal Normal Form and Prefix-Sum Characterization of `BA_2` -/

section Lemma1

/-- The four pure-literal instruction types over `Bool` (`COUNTEREXAMPLE.md`, Lemma 1):
- `posVar`: `0 ↦ 1, 1 ↦ a` (step `+z_r`)
- `negVar`: `0 ↦ 1, 1 ↦ b` (step `-z_r`)
- `posNot`: `0 ↦ a, 1 ↦ 1` (step `+(1 - z_r) = -z_r + 1`)
- `negNot`: `0 ↦ b, 1 ↦ 1` (step `-(1 - z_r) = +z_r - 1`). -/
inductive LitKind : Type
  | posVar
  | negVar
  | posNot
  | negNot
  deriving DecidableEq, Repr

def LitKind.evalBA2 : LitKind → Bool → BA2
  | .posVar, false => .one
  | .posVar, true  => .a
  | .negVar, false => .one
  | .negVar, true  => .b
  | .posNot, false => .a
  | .posNot, true  => .one
  | .negNot, false => .b
  | .negNot, true  => .one

def LitKind.neg : LitKind → LitKind
  | .posVar => .negVar
  | .negVar => .posVar
  | .posNot => .negNot
  | .negNot => .posNot

lemma LitKind.evalBA2_neg (k : LitKind) (b : Bool) :
    k.neg.evalBA2 b = BA2.swap (k.evalBA2 b) := by
  cases k <;> cases b <;> rfl

/-- `σ : {1, a, b} → {0, +1, -1}` (`COUNTEREXAMPLE.md`, Lemma 1). -/
def ba2Sigma : BA2 → ℤ
  | .a => 1
  | .b => -1
  | _  => 0

/-- Integer conversion of a Boolean bit (`false ↦ 0, true ↦ 1`). -/
def bitInt (b : Bool) : ℤ := if b then 1 else 0

def LitKind.coeff : LitKind → ℤ
  | .posVar => 1
  | .negVar => -1
  | .posNot => -1
  | .negNot => 1

def LitKind.constTerm : LitKind → ℤ
  | .posVar => 0
  | .negVar => 0
  | .posNot => 1
  | .negNot => -1

lemma LitKind.sigma_evalBA2 (k : LitKind) (b : Bool) :
    ba2Sigma (k.evalBA2 b) = k.coeff * bitInt b + k.constTerm := by
  cases k <;> cases b <;> rfl

lemma LitKind.sigma_neg (k : LitKind) (b : Bool) :
    ba2Sigma (k.neg.evalBA2 b) = - ba2Sigma (k.evalBA2 b) := by
  cases k <;> cases b <;> rfl

lemma LitKind.coeff_natAbs (k : LitKind) : k.coeff.natAbs = 1 := by
  cases k <;> rfl

structure PureStep (d : ℕ) where
  idx : Fin d
  kind : LitKind
  deriving DecidableEq, Repr

abbrev PureProg (d : ℕ) := List (PureStep d)

def PureStep.toInstr {d : ℕ} (s : PureStep d) : Fin d × (Bool → BA2) :=
  (s.idx, s.kind.evalBA2)

def pureToProg {d : ℕ} (W : PureProg d) : MProgram BA2 Bool d :=
  W.map PureStep.toInstr

@[simp] lemma pureToProg_length {d : ℕ} (W : PureProg d) :
    (pureToProg W).length = W.length := List.length_map _

@[simp] lemma pureToProg_nil {d : ℕ} :
    pureToProg ([] : PureProg d) = [] := rfl

@[simp] lemma pureToProg_cons {d : ℕ} (s : PureStep d) (W : PureProg d) :
    pureToProg (s :: W) = s.toInstr :: pureToProg W := rfl

@[simp] lemma pureToProg_append {d : ℕ} (W₁ W₂ : PureProg d) :
    pureToProg (W₁ ++ W₂) = pureToProg W₁ ++ pureToProg W₂ := List.map_append

/-- Evaluate the integer step of a pure-literal instruction on `z : Fin d → Bool`. -/
def PureStep.delta {d : ℕ} (s : PureStep d) (z : Fin d → Bool) : ℤ :=
  ba2Sigma (s.kind.evalBA2 (z s.idx))

/-- Reverse a pure-literal walk with every step negated (`W_m^rev` in Lemma 2). -/
def pureRevNeg {d : ℕ} (W : PureProg d) : PureProg d :=
  (W.reverse).map (fun s => ⟨s.idx, s.kind.neg⟩)

lemma pureRevNeg_length {d : ℕ} (W : PureProg d) :
    (pureRevNeg W).length = W.length := by
  simp [pureRevNeg]

/-- Running prefix sum `P_t(z) = ∑_{s < t} σ(g_s(z_{j_s}))`. -/
def prefixSum {d : ℕ} (W : PureProg d) (t : ℕ) (z : Fin d → Bool) : ℤ :=
  ((W.take t).map (fun s => s.delta z)).sum

@[simp] lemma prefixSum_zero {d : ℕ} (W : PureProg d) (z : Fin d → Bool) :
    prefixSum W 0 z = 0 := rfl

lemma prefixSum_total {d : ℕ} (W : PureProg d) (z : Fin d → Bool) :
    prefixSum W W.length z = (W.map (fun s => s.delta z)).sum := by
  simp [prefixSum]

lemma prefixSum_append_left {d : ℕ} (W₁ W₂ : PureProg d) (t : ℕ) (ht : t ≤ W₁.length)
    (z : Fin d → Bool) :
    prefixSum (W₁ ++ W₂) t z = prefixSum W₁ t z := by
  simp [prefixSum, List.take_append_of_le_length ht]

lemma prefixSum_append_right {d : ℕ} (W₁ W₂ : PureProg d) (t : ℕ) (z : Fin d → Bool) :
    prefixSum (W₁ ++ W₂) (W₁.length + t) z = prefixSum W₁ W₁.length z + prefixSum W₂ t z := by
  have htake : (W₁ ++ W₂).take (W₁.length + t) = W₁ ++ W₂.take t := by
    simp [List.take_append]
  rw [prefixSum, htake, List.map_append, List.sum_append, prefixSum_total]
  rfl

lemma prefixSum_snoc {d : ℕ} (W : PureProg d) (s : PureStep d) (z : Fin d → Bool) :
    prefixSum (W ++ [s]) (W.length + 1) z = prefixSum W W.length z + s.delta z := by
  rw [prefixSum_append_right]; simp [prefixSum]

/-- Linear weight vector `w_t ∈ ℤ^d` of `P_t(z) = w_t · z + c_t`. -/
def prefixWeight {d : ℕ} (W : PureProg d) (t : ℕ) : Fin d → ℤ :=
  fun i => ((W.take t).map (fun s => if s.idx = i then s.kind.coeff else 0)).sum

/-- Constant offset `c_t ∈ ℤ` of `P_t(z) = w_t · z + c_t`. -/
def prefixConst {d : ℕ} (W : PureProg d) (t : ℕ) : ℤ :=
  ((W.take t).map (fun s => s.kind.constTerm)).sum

/-- `ℓ₁`-norm `‖w‖₁ = ∑_i |w_i|` on `ℤ^d`. -/
def l1Norm {d : ℕ} (w : Fin d → ℤ) : ℕ :=
  ∑ i : Fin d, (w i).natAbs

/-- Affine evaluation `w · z + c` on `{0, 1}^d`. -/
def affEval {d : ℕ} (w : Fin d → ℤ) (c : ℤ) (z : Fin d → Bool) : ℤ :=
  (∑ i : Fin d, w i * bitInt (z i)) + c

lemma prefixSum_eq_affEval {d : ℕ} (W : PureProg d) (t : ℕ) (z : Fin d → Bool) :
    prefixSum W t z = affEval (prefixWeight W t) (prefixConst W t) z := by
  unfold prefixSum affEval prefixWeight prefixConst
  generalize W.take t = L
  induction L with
  | nil => simp
  | cons s rest ih =>
    simp only [List.map_cons, List.sum_cons, ih]
    have hsplit : (∑ i : Fin d,
        (if s.idx = i then s.kind.coeff else 0) * bitInt (z i)) =
        s.kind.coeff * bitInt (z s.idx) := by
      have hite : ∀ i : Fin d,
          (if s.idx = i then s.kind.coeff else 0) * bitInt (z i) =
            if i = s.idx then s.kind.coeff * bitInt (z s.idx) else 0 := by
        intro i; by_cases h : i = s.idx <;> simp [h, eq_comm]
      simp [hite]
    have hsum_add : (∑ i : Fin d,
        ((if s.idx = i then s.kind.coeff else 0) +
          (List.map (fun s : PureStep d => if s.idx = i then s.kind.coeff else 0) rest).sum) *
          bitInt (z i)) =
        (∑ i : Fin d, (if s.idx = i then s.kind.coeff else 0) * bitInt (z i)) +
        (∑ i : Fin d,
          (List.map (fun s : PureStep d => if s.idx = i then s.kind.coeff else 0) rest).sum *
          bitInt (z i)) := by
      rw [← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun i _ => add_mul _ _ _
    rw [hsum_add, hsplit]
    have hs : s.delta z = s.kind.coeff * bitInt (z s.idx) + s.kind.constTerm :=
      s.kind.sigma_evalBA2 (z s.idx)
    linarith

lemma l1Norm_prefixWeight_le {d : ℕ} (W : PureProg d) (t : ℕ) :
    l1Norm (prefixWeight W t) ≤ t := by
  have hle : (W.take t).length ≤ t := List.length_take_le t W
  suffices h : ∀ L : List (PureStep d),
      (∑ i : Fin d,
        ((List.map (fun s : PureStep d => if s.idx = i then s.kind.coeff else 0) L).sum).natAbs) ≤
      L.length by
    exact (h (W.take t)).trans hle
  intro L
  induction L with
  | nil => simp
  | cons s rest ih =>
    simp only [List.map_cons, List.sum_cons, List.length_cons]
    calc ∑ i : Fin d, ((if s.idx = i then s.kind.coeff else 0) +
            (List.map (fun s : PureStep d => if s.idx = i then s.kind.coeff else 0) rest).sum).natAbs
        ≤ ∑ i : Fin d, ((if s.idx = i then s.kind.coeff else 0).natAbs +
            ((List.map (fun s : PureStep d => if s.idx = i then s.kind.coeff else 0) rest).sum).natAbs) := by
          refine Finset.sum_le_sum fun i _ => Int.natAbs_add_le _ _
      _ = (∑ i : Fin d, (if s.idx = i then s.kind.coeff else 0).natAbs) +
          (∑ i : Fin d,
            ((List.map (fun s : PureStep d => if s.idx = i then s.kind.coeff else 0) rest).sum).natAbs) :=
          Finset.sum_add_distrib
      _ = 1 + (∑ i : Fin d,
            ((List.map (fun s : PureStep d => if s.idx = i then s.kind.coeff else 0) rest).sum).natAbs) := by
          congr 1
          have hite : ∀ i : Fin d,
              (if s.idx = i then s.kind.coeff else 0).natAbs = if i = s.idx then 1 else 0 := by
            intro i
            by_cases h : i = s.idx
            · subst h; simp [s.kind.coeff_natAbs]
            · have h' : s.idx ≠ i := Ne.symm h
              simp [h, h']
          simp [hite]
      _ ≤ rest.length + 1 := by omega

/-- Factor every `BA2` element into a pair in `{1, a, b}` (`COUNTEREXAMPLE.md`, Lemma 1). -/
def ba2Factor : BA2 → BA2 × BA2
  | .one  => (.one, .one)
  | .a    => (.a, .one)
  | .b    => (.b, .one)
  | .ab   => (.a, .b)
  | .ba   => (.b, .a)
  | .zero => (.a, .a)

lemma ba2Factor_mul (m : BA2) : (ba2Factor m).1 * (ba2Factor m).2 = m := by
  cases m <;> rfl

/-- Compile a single `{1, a, b}`-valued instruction `(r, 0 ↦ p, 1 ↦ q)` into `≤ 2` pure-literal steps. -/
def compileGenPair {d : ℕ} (r : Fin d) (p q : BA2) : PureProg d :=
  let step0 : PureProg d := match p with
    | .a => [⟨r, .posNot⟩]
    | .b => [⟨r, .negNot⟩]
    | _  => []
  let step1 : PureProg d := match q with
    | .a => [⟨r, .posVar⟩]
    | .b => [⟨r, .negVar⟩]
    | _  => []
  step0 ++ step1

lemma compileGenPair_length {d : ℕ} (r : Fin d) (p q : BA2) :
    (compileGenPair r p q).length ≤ 2 := by
  cases p <;> cases q <;> simp [compileGenPair]

lemma compileGenPair_eval {d : ℕ} (r : Fin d) (p q : BA2)
    (hp : p = .one ∨ p = .a ∨ p = .b) (hq : q = .one ∨ q = .a ∨ q = .b) (z : Fin d → Bool) :
    (pureToProg (compileGenPair r p q)).eval z = if z r then q else p := by
  rcases hp with rfl | rfl | rfl <;> rcases hq with rfl | rfl | rfl <;>
  cases hz : z r <;>
  simp [compileGenPair, pureToProg, PureStep.toInstr, LitKind.evalBA2, MProgram.eval, hz] <;> rfl

/-- Compile an arbitrary `BA2`-instruction `(r, f)` into `≤ 4` pure-literal steps. -/
def compileInstr {d : ℕ} (ins : Fin d × (Bool → BA2)) : PureProg d :=
  let p := ba2Factor (ins.2 false)
  let q := ba2Factor (ins.2 true)
  compileGenPair ins.1 p.1 q.1 ++ compileGenPair ins.1 p.2 q.2

lemma compileInstr_length {d : ℕ} (ins : Fin d × (Bool → BA2)) :
    (compileInstr ins).length ≤ 4 := by
  simp only [compileInstr, List.length_append]
  have h1 := compileGenPair_length ins.1 (ba2Factor (ins.2 false)).1 (ba2Factor (ins.2 true)).1
  have h2 := compileGenPair_length ins.1 (ba2Factor (ins.2 false)).2 (ba2Factor (ins.2 true)).2
  omega

lemma ba2Factor_in_gen (m : BA2) :
    ((ba2Factor m).1 = .one ∨ (ba2Factor m).1 = .a ∨ (ba2Factor m).1 = .b) ∧
    ((ba2Factor m).2 = .one ∨ (ba2Factor m).2 = .a ∨ (ba2Factor m).2 = .b) := by
  cases m <;> simp [ba2Factor]

lemma compileInstr_eval {d : ℕ} (ins : Fin d × (Bool → BA2)) (z : Fin d → Bool) :
    (pureToProg (compileInstr ins)).eval z = ins.2 (z ins.1) := by
  simp only [compileInstr, pureToProg_append, MProgram.eval_append]
  rw [compileGenPair_eval _ _ _ (ba2Factor_in_gen _).1 (ba2Factor_in_gen _).1,
      compileGenPair_eval _ _ _ (ba2Factor_in_gen _).2 (ba2Factor_in_gen _).2]
  cases hz : z ins.1 <;> simp [ba2Factor_mul]

/-- Compile any `BA2`-program `ψ` into an equivalent pure-literal program `W` of length `≤ 4 * ψ.length`. -/
def toPureProg {d : ℕ} (ψ : MProgram BA2 Bool d) : PureProg d :=
  ψ.flatMap compileInstr

@[simp] lemma toPureProg_nil {d : ℕ} : toPureProg ([] : MProgram BA2 Bool d) = [] := rfl

@[simp] lemma toPureProg_cons {d : ℕ} (ins : Fin d × (Bool → BA2)) (rest : MProgram BA2 Bool d) :
    toPureProg (ins :: rest) = compileInstr ins ++ toPureProg rest := rfl

private lemma ba2_mul_one_ctor (x : BA2) : x * BA2.one = x := by cases x <;> rfl

/-- **Lemma 1 (Part 1 — Pure-Literal Normal Form, `COUNTEREXAMPLE.md`):**
Every `d`-input `BA2`-program `ψ` of length `L` has an equivalent pure-literal `BA2`-program `W`
of length `T ≤ 4 * L` computing the exact same function `(pureToProg W).eval z = ψ.eval z`, with
prefix sums `P_t(z) = w_t · z + c_t` and `‖w_t‖₁ ≤ t ≤ 4 * L`. -/
theorem lemma1_pure_literal_normal_form {d : ℕ} (ψ : MProgram BA2 Bool d) :
    let W := toPureProg ψ
    W.length ≤ 4 * ψ.length ∧
    (∀ z : Fin d → Bool, (pureToProg W).eval z = ψ.eval z) ∧
    (∀ t ≤ W.length, l1Norm (prefixWeight W t) ≤ 4 * ψ.length) := by
  have hev : ∀ z : Fin d → Bool, (pureToProg (toPureProg ψ)).eval z = ψ.eval z := by
    intro z
    induction ψ with
    | nil => rfl
    | cons ins rest ih =>
      rw [toPureProg_cons, pureToProg_append, MProgram.eval_append, MProgram.eval_cons,
        compileInstr_eval, ih]
  have hlen : (toPureProg ψ).length ≤ 4 * ψ.length := by
    clear hev
    induction ψ with
    | nil => simp
    | cons ins rest ih =>
      rw [toPureProg_cons, List.length_append, List.length_cons]
      have h1 := compileInstr_length ins
      omega
  exact ⟨hlen, hev, fun t ht => (l1Norm_prefixWeight_le _ t).trans (ht.trans hlen)⟩

/-- **Lemma 1 (Part 2 — Prefix-Sum Characterization of `BA_2`, `COUNTEREXAMPLE.md`):**
For any pure-literal walk `W : PureProg d` and input `z : Fin d → Bool`, the `BA_2` evaluation
`(pureToProg W).eval z` is uniquely determined by `(P_0(z), …, P_T(z))`. -/
theorem lemma1_prefix_sum_char {d : ℕ} (W : PureProg d) (z : Fin d → Bool) :
    let T := W.length
    let allOne : Prop := ∀ s ∈ W, s.kind.evalBA2 (z s.idx) = .one
    let posOk : Prop := ∀ t ≤ T, 0 ≤ prefixSum W t z ∧ prefixSum W t z ≤ 1
    let negOk : Prop := ∀ t ≤ T, -1 ≤ prefixSum W t z ∧ prefixSum W t z ≤ 0
    ((pureToProg W).eval z = .one  ↔ allOne) ∧
    ((pureToProg W).eval z = .a    ↔ ¬ allOne ∧ posOk ∧ prefixSum W T z = 1) ∧
    ((pureToProg W).eval z = .ab   ↔ ¬ allOne ∧ posOk ∧ prefixSum W T z = 0) ∧
    ((pureToProg W).eval z = .b    ↔ ¬ allOne ∧ negOk ∧ prefixSum W T z = -1) ∧
    ((pureToProg W).eval z = .ba   ↔ ¬ allOne ∧ negOk ∧ prefixSum W T z = 0) ∧
    ((pureToProg W).eval z = .zero ↔ ¬ posOk ∧ ¬ negOk) := by
  induction W using List.reverseRecOn with
  | nil =>
    refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
    · exact iff_of_true rfl (fun _ h => absurd h (List.not_mem_nil))
    · simp only [pureToProg_nil, MProgram.eval_nil, List.not_mem_nil, IsEmpty.forall_iff,
        implies_true, not_true_eq_false, false_and, iff_false]; decide
    · simp only [pureToProg_nil, MProgram.eval_nil, List.not_mem_nil, IsEmpty.forall_iff,
        implies_true, not_true_eq_false, false_and, iff_false]; decide
    · simp only [pureToProg_nil, MProgram.eval_nil, List.not_mem_nil, IsEmpty.forall_iff,
        implies_true, not_true_eq_false, false_and, iff_false]; decide
    · simp only [pureToProg_nil, MProgram.eval_nil, List.not_mem_nil, IsEmpty.forall_iff,
        implies_true, not_true_eq_false, false_and, iff_false]; decide
    · simp only [pureToProg_nil, MProgram.eval_nil, List.length_nil]
      constructor
      · intro h; exact absurd h (by decide)
      · rintro ⟨hnp, _⟩
        exfalso
        apply hnp
        intro t ht
        have ht0 : t = 0 := by omega
        rw [ht0]; simp
  | append_singleton W s ih =>
    rcases ih with ⟨h1, ha, hab, hb, hba, hz⟩
    let e := (pureToProg W).eval z
    let P := prefixSum W W.length z
    have hlen : (W ++ [s]).length = W.length + 1 := by simp
    have heval : (pureToProg (W ++ [s])).eval z = e * s.kind.evalBA2 (z s.idx) := by
      rw [pureToProg_append, MProgram.eval_append]
      simp [e, pureToProg, PureStep.toInstr]
    have hP_snoc : prefixSum (W ++ [s]) (W.length + 1) z = P + ba2Sigma (s.kind.evalBA2 (z s.idx)) :=
      prefixSum_snoc W s z
    have hP_lt : ∀ t ≤ W.length, prefixSum (W ++ [s]) t z = prefixSum W t z :=
      fun t ht => prefixSum_append_left W [s] t ht z
    have hpos_iff : (∀ t ≤ W.length + 1, 0 ≤ prefixSum (W ++ [s]) t z ∧ prefixSum (W ++ [s]) t z ≤ 1) ↔
        (∀ t ≤ W.length, 0 ≤ prefixSum W t z ∧ prefixSum W t z ≤ 1) ∧
        (0 ≤ P + ba2Sigma (s.kind.evalBA2 (z s.idx)) ∧ P + ba2Sigma (s.kind.evalBA2 (z s.idx)) ≤ 1) := by
      constructor
      · intro h
        refine ⟨fun t ht => by simpa [hP_lt t ht] using h t (by omega), ?_⟩
        simpa [hP_snoc] using h (W.length + 1) le_rfl
      · rintro ⟨hprev, hlast⟩ t ht
        by_cases hteq : t = W.length + 1
        · subst hteq; simpa [hP_snoc] using hlast
        · have ht' : t ≤ W.length := by omega
          simpa [hP_lt t ht'] using hprev t ht'
    have hneg_iff : (∀ t ≤ W.length + 1, -1 ≤ prefixSum (W ++ [s]) t z ∧ prefixSum (W ++ [s]) t z ≤ 0) ↔
        (∀ t ≤ W.length, -1 ≤ prefixSum W t z ∧ prefixSum W t z ≤ 0) ∧
        (-1 ≤ P + ba2Sigma (s.kind.evalBA2 (z s.idx)) ∧ P + ba2Sigma (s.kind.evalBA2 (z s.idx)) ≤ 0) := by
      constructor
      · intro h
        refine ⟨fun t ht => by simpa [hP_lt t ht] using h t (by omega), ?_⟩
        simpa [hP_snoc] using h (W.length + 1) le_rfl
      · rintro ⟨hprev, hlast⟩ t ht
        by_cases hteq : t = W.length + 1
        · subst hteq; simpa [hP_snoc] using hlast
        · have ht' : t ≤ W.length := by omega
          simpa [hP_lt t ht'] using hprev t ht'
    have hall_iff : (∀ r ∈ W ++ [s], r.kind.evalBA2 (z r.idx) = .one) ↔
        (∀ r ∈ W, r.kind.evalBA2 (z r.idx) = .one) ∧ s.kind.evalBA2 (z s.idx) = .one := by
      simp only [List.mem_append, List.mem_singleton, or_imp, forall_and, forall_eq]
    have hone_P : e = .one → ∀ t ≤ W.length, prefixSum W t z = 0 := by
      intro he1 t _
      have hall := h1.mp he1
      unfold prefixSum
      have hzero : ∀ r ∈ W.take t, r.delta z = 0 := fun r hr => by
        have hrW := List.mem_of_mem_take hr
        simp [PureStep.delta, hall r hrW, ba2Sigma]
      generalize W.take t = L at hzero ⊢
      induction L with
      | nil => rfl
      | cons r rest ihr =>
        simp [hzero r List.mem_cons_self, ihr (fun u hu => hzero u (List.mem_cons_of_mem r hu))]
    have hab_not_neg : e = .ab → ¬ (∀ t ≤ W.length, -1 ≤ prefixSum W t z ∧ prefixSum W t z ≤ 0) := by
      intro heab hneg
      have hnotall := (hab.mp heab).1
      have hPe := (hab.mp heab).2.2
      have hba' : e = .ba := hba.mpr ⟨hnotall, hneg, hPe⟩
      rw [heab] at hba'; cases hba'
    have hba_not_pos : e = .ba → ¬ (∀ t ≤ W.length, 0 ≤ prefixSum W t z ∧ prefixSum W t z ≤ 1) := by
      intro heba hpos
      have hnotall := (hba.mp heba).1
      have hPe := (hba.mp heba).2.2
      have hab' : e = .ab := hab.mpr ⟨hnotall, hpos, hPe⟩
      rw [heba] at hab'; cases hab'
    have hs_gen : s.kind.evalBA2 (z s.idx) = .one ∨
        s.kind.evalBA2 (z s.idx) = .a ∨ s.kind.evalBA2 (z s.idx) = .b := by
      cases s.kind <;> cases z s.idx <;> simp [LitKind.evalBA2]
    dsimp only
    rw [hlen, heval, hpos_iff, hneg_iff, hall_iff, hP_snoc]
    rcases hs_gen with hs1 | hsa | hsb
    · rw [hs1, ba2_mul_one_ctor]; simp only [ba2Sigma, add_zero, and_true]
      refine ⟨h1, ?_, ?_, ?_, ?_, ?_⟩
      · constructor
        · intro he; rcases ha.mp he with ⟨hna, hp, hP1⟩; exact ⟨hna, ⟨hp, by omega⟩, hP1⟩
        · rintro ⟨hna, ⟨hp, _⟩, hP1⟩; exact ha.mpr ⟨hna, hp, hP1⟩
      · constructor
        · intro he; rcases hab.mp he with ⟨hna, hp, hP0⟩; exact ⟨hna, ⟨hp, by omega⟩, hP0⟩
        · rintro ⟨hna, ⟨hp, _⟩, hP0⟩; exact hab.mpr ⟨hna, hp, hP0⟩
      · constructor
        · intro he; rcases hb.mp he with ⟨hna, hn, hPm1⟩; exact ⟨hna, ⟨hn, by omega⟩, hPm1⟩
        · rintro ⟨hna, ⟨hn, _⟩, hPm1⟩; exact hb.mpr ⟨hna, hn, hPm1⟩
      · constructor
        · intro he; rcases hba.mp he with ⟨hna, hn, hP0⟩; exact ⟨hna, ⟨hn, by omega⟩, hP0⟩
        · rintro ⟨hna, ⟨hn, _⟩, hP0⟩; exact hba.mpr ⟨hna, hn, hP0⟩
      · constructor
        · intro he; rcases hz.mp he with ⟨hnp, hnn⟩
          exact ⟨fun ⟨hp, _⟩ => hnp hp, fun ⟨hn, _⟩ => hnn hn⟩
        · rintro ⟨hnp, hnn⟩
          exact hz.mpr ⟨fun hp => hnp ⟨hp, hp W.length le_rfl⟩, fun hn => hnn ⟨hn, hn W.length le_rfl⟩⟩
    · rw [hsa]; simp only [ba2Sigma, reduceCtorEq, and_false, not_false_eq_true, true_and]
      cases he : e
      · have hP0 := hone_P he
        have hPl : P = 0 := hP0 W.length le_rfl
        have hposW : ∀ t ≤ W.length, 0 ≤ prefixSum W t z ∧ prefixSum W t z ≤ 1 :=
          fun t ht => by rw [hP0 t ht]; omega
        simp only [HMul.hMul, Mul.mul, BA2.mul, hPl, reduceCtorEq, iff_self, true_and, true_iff, false_iff]
        refine ⟨⟨⟨hposW, by omega⟩, by omega⟩, by omega, by omega, by omega,
          fun ⟨hnp, _⟩ => hnp ⟨hposW, by omega⟩⟩
      · have hPa := ha.mp he
        have hPl : P = 1 := hPa.2.2
        simp only [HMul.hMul, Mul.mul, BA2.mul, hPl, reduceCtorEq, iff_self, true_and, false_iff, true_iff]
        refine ⟨by omega, by omega, by omega, by omega, ⟨by omega, fun ⟨_, h⟩ => by omega⟩⟩
      · have hPb := hb.mp he
        have hPl : P = -1 := hPb.2.2
        have hnegW := hPb.2.1
        have hnotPosW : ¬ (∀ t ≤ W.length, 0 ≤ prefixSum W t z ∧ prefixSum W t z ≤ 1) := by
          intro hp; have := hp W.length le_rfl; change 0 ≤ P ∧ P ≤ 1 at this; omega
        simp only [HMul.hMul, Mul.mul, BA2.mul, hPl, reduceCtorEq, iff_self, true_and, true_iff, false_iff]
        refine ⟨by omega, fun ⟨⟨hp, _⟩, _⟩ => hnotPosW hp, by omega, ⟨⟨hnegW, by omega⟩, by omega⟩,
          fun ⟨_, hnn⟩ => hnn ⟨hnegW, by omega⟩⟩
      · have hPab := hab.mp he
        have hPl : P = 0 := hPab.2.2
        have hposW := hPab.2.1
        simp only [HMul.hMul, Mul.mul, BA2.mul, hPl, reduceCtorEq, iff_self, true_and, true_iff, false_iff]
        refine ⟨⟨⟨hposW, by omega⟩, by omega⟩, by omega, by omega, by omega,
          fun ⟨hnp, _⟩ => hnp ⟨hposW, by omega⟩⟩
      · have hPba := hba.mp he
        have hPl : P = 0 := hPba.2.2
        have hnotPosW := hba_not_pos he
        simp only [HMul.hMul, Mul.mul, BA2.mul, hPl, reduceCtorEq, iff_self, true_and, true_iff, false_iff]
        refine ⟨fun ⟨⟨hp, _⟩, _⟩ => hnotPosW hp, by omega, by omega, by omega,
          ⟨fun ⟨hp, _⟩ => hnotPosW hp, by omega⟩⟩
      · have hPz := hz.mp he
        simp only [HMul.hMul, Mul.mul, BA2.mul, reduceCtorEq, iff_self, true_and, true_iff, false_iff]
        refine ⟨fun ⟨⟨hp, _⟩, _⟩ => hPz.1 hp, fun ⟨⟨hp, _⟩, _⟩ => hPz.1 hp,
          fun ⟨⟨hn, _⟩, _⟩ => hPz.2 hn, fun ⟨⟨hn, _⟩, _⟩ => hPz.2 hn,
          ⟨fun ⟨hp, _⟩ => hPz.1 hp, fun ⟨hn, _⟩ => hPz.2 hn⟩⟩
    · rw [hsb]; simp only [ba2Sigma, reduceCtorEq, and_false, not_false_eq_true, true_and]
      cases he : e
      · have hP0 := hone_P he
        have hPl : P = 0 := hP0 W.length le_rfl
        have hnegW : ∀ t ≤ W.length, -1 ≤ prefixSum W t z ∧ prefixSum W t z ≤ 0 :=
          fun t ht => by rw [hP0 t ht]; omega
        simp only [HMul.hMul, Mul.mul, BA2.mul, hPl, reduceCtorEq, iff_self, true_and, true_iff, false_iff]
        refine ⟨by omega, by omega, ⟨⟨hnegW, by omega⟩, by omega⟩, by omega,
          fun ⟨_, hnn⟩ => hnn ⟨hnegW, by omega⟩⟩
      · have hPa := ha.mp he
        have hPl : P = 1 := hPa.2.2
        have hposW := hPa.2.1
        have hnotNegW : ¬ (∀ t ≤ W.length, -1 ≤ prefixSum W t z ∧ prefixSum W t z ≤ 0) := by
          intro hn; have := hn W.length le_rfl; change -1 ≤ P ∧ P ≤ 0 at this; omega
        simp only [HMul.hMul, Mul.mul, BA2.mul, hPl, reduceCtorEq, iff_self, true_and, true_iff, false_iff]
        refine ⟨by omega, ⟨⟨hposW, by omega⟩, by omega⟩, by omega, fun ⟨⟨hn, _⟩, _⟩ => hnotNegW hn,
          fun ⟨hnp, _⟩ => hnp ⟨hposW, by omega⟩⟩
      · have hPb := hb.mp he
        have hPl : P = -1 := hPb.2.2
        simp only [HMul.hMul, Mul.mul, BA2.mul, hPl, reduceCtorEq, iff_self, true_and, false_iff, true_iff]
        refine ⟨by omega, by omega, by omega, by omega, ⟨fun ⟨_, h⟩ => by omega, by omega⟩⟩
      · have hPab := hab.mp he
        have hPl : P = 0 := hPab.2.2
        have hnotNegW := hab_not_neg he
        simp only [HMul.hMul, Mul.mul, BA2.mul, hPl, reduceCtorEq, iff_self, true_and, true_iff, false_iff]
        refine ⟨by omega, by omega, fun ⟨⟨hn, _⟩, _⟩ => hnotNegW hn, by omega,
          ⟨by omega, fun ⟨hn, _⟩ => hnotNegW hn⟩⟩
      · have hPba := hba.mp he
        have hPl : P = 0 := hPba.2.2
        have hnegW := hPba.2.1
        simp only [HMul.hMul, Mul.mul, BA2.mul, hPl, reduceCtorEq, iff_self, true_and, true_iff, false_iff]
        refine ⟨by omega, by omega, ⟨⟨hnegW, by omega⟩, by omega⟩, by omega,
          fun ⟨_, hnn⟩ => hnn ⟨hnegW, by omega⟩⟩
      · have hPz := hz.mp he
        simp only [HMul.hMul, Mul.mul, BA2.mul, reduceCtorEq, iff_self, true_and, true_iff, false_iff]
        refine ⟨fun ⟨⟨hp, _⟩, _⟩ => hPz.1 hp, fun ⟨⟨hp, _⟩, _⟩ => hPz.1 hp,
          fun ⟨⟨hn, _⟩, _⟩ => hPz.2 hn, fun ⟨⟨hn, _⟩, _⟩ => hPz.2 hn,
          ⟨fun ⟨hp, _⟩ => hPz.1 hp, fun ⟨hn, _⟩ => hPz.2 hn⟩⟩

end Lemma1

/-! ## Section 3: Lemma 2 — Witness Set `X_m`, Recursive Walk `W_m`, and `BA_2`-Program `Φ_m` -/

section Lemma2

def u1 (m : ℕ) : Fin (4 + 2 * m) := ⟨0, by omega⟩
def u2 (m : ℕ) : Fin (4 + 2 * m) := ⟨1, by omega⟩
def u3 (m : ℕ) : Fin (4 + 2 * m) := ⟨2, by omega⟩
def u4 (m : ℕ) : Fin (4 + 2 * m) := ⟨3, by omega⟩
def xVar (m : ℕ) (k : Fin m) : Fin (4 + 2 * m) := ⟨4 + 2 * k.1, by omega⟩
def zVar (m : ℕ) (k : Fin m) : Fin (4 + 2 * m) := ⟨5 + 2 * k.1, by omega⟩

/-- Indicator vector `1_S ∈ {0, 1}^n` of a list of coordinates `S`. -/
def indVec {n : ℕ} (S : List (Fin n)) : Fin n → Bool :=
  fun i => decide (i ∈ S)

@[simp] lemma indVec_apply {n : ℕ} (S : List (Fin n)) (i : Fin n) :
    indVec S i = decide (i ∈ S) := rfl

-- Level-0 witness points and excluded point `y*` (`COUNTEREXAMPLE.md`, Lemma 2).
def ptU4 (m : ℕ) : Fin (4 + 2 * m) → Bool := indVec [u4 m]
def ptU12 (m : ℕ) : Fin (4 + 2 * m) → Bool := indVec [u1 m, u2 m]
def ptU13 (m : ℕ) : Fin (4 + 2 * m) → Bool := indVec [u1 m, u3 m]
def ptU24 (m : ℕ) : Fin (4 + 2 * m) → Bool := indVec [u2 m, u4 m]
def ptU34 (m : ℕ) : Fin (4 + 2 * m) → Bool := indVec [u3 m, u4 m]
def ptU23 (m : ℕ) : Fin (4 + 2 * m) → Bool := indVec [u2 m, u3 m]
def yStar (m : ℕ) : Fin (4 + 2 * m) → Bool := indVec [u1 m, u2 m, u3 m]

-- Level-(k+1) witness points for `k : Fin m` (0-indexed `k` = level `k + 1` in `COUNTEREXAMPLE.md`).
def ptLvlX (m : ℕ) (k : Fin m) : Fin (4 + 2 * m) → Bool :=
  if hk : k.1 = 0 then
    indVec [u1 m, u2 m, u3 m, u4 m, xVar m k]
  else if (k.1 - 1) % 2 = 0 then
    indVec [u4 m, xVar m ⟨k.1 - 1, by omega⟩, zVar m ⟨k.1 - 1, by omega⟩, xVar m k]
  else
    indVec [u2 m, u4 m, xVar m ⟨k.1 - 1, by omega⟩, zVar m ⟨k.1 - 1, by omega⟩, xVar m k]

def ptLvlZ (m : ℕ) (k : Fin m) : Fin (4 + 2 * m) → Bool :=
  if hk : k.1 = 0 then
    indVec [u1 m, u2 m, u3 m, u4 m, zVar m k]
  else if (k.1 - 1) % 2 = 0 then
    indVec [u4 m, xVar m ⟨k.1 - 1, by omega⟩, zVar m ⟨k.1 - 1, by omega⟩, zVar m k]
  else
    indVec [u2 m, u4 m, xVar m ⟨k.1 - 1, by omega⟩, zVar m ⟨k.1 - 1, by omega⟩, zVar m k]

/-- Witness set `X_m ⊆ {0, 1}^{4 + 2m}` of size `2m + 6` (`COUNTEREXAMPLE.md`, Lemma 2). -/
def Xm (m : ℕ) : Set (Fin (4 + 2 * m) → Bool) :=
  {p | p = ptU4 m ∨ p = ptU12 m ∨ p = ptU13 m ∨ p = ptU24 m ∨ p = ptU34 m ∨ p = ptU23 m ∨
       ∃ k : Fin m, p = ptLvlX m k ∨ p = ptLvlZ m k}

/-- Target affine form `L*_m(x) = u_1 + u_2 + u_3 + u_4 + ∑_{k=1}^m (-1)^k 2^k (x_k + z_k) - 1`. -/
def LStar (m : ℕ) (x : Fin (4 + 2 * m) → Bool) : ℤ :=
  bitInt (x (u1 m)) + bitInt (x (u2 m)) + bitInt (x (u3 m)) + bitInt (x (u4 m)) +
    (∑ k : Fin m, (-1 : ℤ) ^ (k.1 + 1) * (2 : ℤ) ^ (k.1 + 1) *
      (bitInt (x (xVar m k)) + bitInt (x (zVar m k)))) - 1

/-- Sign kind for 0-indexed level `lvl` (level `lvl + 1`): odd `lvl + 1` uses `-v`, even uses `+v`. -/
def levelKind (lvl : ℕ) : LitKind :=
  if lvl % 2 = 0 then .negVar else .posVar

lemma levelKind_delta {d : ℕ} (lvl : ℕ) (i : Fin d) (x : Fin d → Bool) :
    (PureStep.mk i (levelKind lvl)).delta x = (-1 : ℤ) ^ (lvl + 1) * bitInt (x i) := by
  unfold levelKind PureStep.delta
  by_cases h : lvl % 2 = 0
  · have hpow : (-1 : ℤ) ^ (lvl + 1) = -1 := by
      have ⟨q, hq⟩ : ∃ q, lvl = 2 * q := ⟨lvl / 2, by omega⟩
      rw [hq, pow_succ, pow_mul]; norm_num
    simp [h, hpow, LitKind.evalBA2, ba2Sigma, bitInt]
    cases x i <;> rfl
  · have hpow : (-1 : ℤ) ^ (lvl + 1) = 1 := by
      have ⟨q, hq⟩ : ∃ q, lvl = 2 * q + 1 := ⟨lvl / 2, by omega⟩
      rw [hq, show 2 * q + 1 + 1 = 2 * (q + 1) by omega, pow_mul]; norm_num
    simp [h, hpow, LitKind.evalBA2, ba2Sigma, bitInt]
    cases x i <;> rfl

/-- One substitution step `r → r + 1` in the recursive walks `A_k`, `B_k`. -/
def substLvl (m r : ℕ) (hr : r + 1 < m) (before : Bool)
    (s : PureStep (4 + 2 * m)) : PureProg (4 + 2 * m) :=
  let pX := xVar m ⟨r, by omega⟩
  let pZ := zVar m ⟨r, by omega⟩
  let nX := xVar m ⟨r + 1, hr⟩
  let nZ := zVar m ⟨r + 1, hr⟩
  let kd := levelKind (r + 1)
  if s.idx = pX ∨ s.idx = pZ then
    if before then [⟨nX, kd⟩, ⟨nZ, kd⟩, s] else [s, ⟨nX, kd⟩, ⟨nZ, kd⟩]
  else [s]

/-- Recursive walk `A_{lvl+1}` (`lvl < m`). -/
def walkA_aux (m : ℕ) : (lvl : ℕ) → lvl < m → PureProg (4 + 2 * m)
  | 0, h => [⟨xVar m ⟨0, h⟩, .negVar⟩, ⟨zVar m ⟨0, h⟩, .negVar⟩]
  | r + 1, h => (walkA_aux m r (by omega)).flatMap (substLvl m r h (decide (r % 2 = 0)))

/-- Recursive walk `B_{lvl+1}` (`lvl < m`). -/
def walkB_aux (m : ℕ) : (lvl : ℕ) → lvl < m → PureProg (4 + 2 * m)
  | 0, h => [⟨xVar m ⟨0, h⟩, .negVar⟩, ⟨zVar m ⟨0, h⟩, .negVar⟩]
  | r + 1, h => (walkB_aux m r (by omega)).flatMap (substLvl m r h (decide (r % 2 = 1)))

/-- Full walk `W_m = (+u_1) A_m (+u_4) B_m (-(1 - u_3)) (+u_2)` for `m ≥ 1`. -/
def walkW (m : ℕ) (hm : 1 ≤ m) : PureProg (4 + 2 * m) :=
  [⟨u1 m, .posVar⟩] ++ walkA_aux m (m - 1) (by omega) ++
  [⟨u4 m, .posVar⟩] ++ walkB_aux m (m - 1) (by omega) ++
  [⟨u3 m, .negNot⟩, ⟨u2 m, .posVar⟩]

/-- Single-block `BA_2`-program `φ_m = W_m · W_m^rev` of length `2^{m+3}`. -/
def phiWalk (m : ℕ) (hm : 1 ≤ m) : PureProg (4 + 2 * m) :=
  walkW m hm ++ pureRevNeg (walkW m hm)

def phiProg (m : ℕ) (hm : 1 ≤ m) : MProgram BA2 Bool (4 + 2 * m) :=
  pureToProg (phiWalk m hm)

/-- Language `L_m = {x ∈ {0, 1}^{4 + 2m} | ∀ t ≤ |W_m|, 0 ≤ P_t^{W_m}(x) ≤ 1}`. -/
def Lm (m : ℕ) (hm : 1 ≤ m) : Set (Fin (4 + 2 * m) → Bool) :=
  {x | ∀ t ≤ (walkW m hm).length, 0 ≤ prefixSum (walkW m hm) t x ∧ prefixSum (walkW m hm) t x ≤ 1}

/-- Split a `2n`-bit input `z` into its left and right `n`-bit halves. -/
def leftHalf {n : ℕ} (z : Fin (2 * n) → Bool) : Fin n → Bool :=
  fun i => z ⟨i.1, by omega⟩

def rightHalf {n : ℕ} (z : Fin (2 * n) → Bool) : Fin n → Bool :=
  fun i => z ⟨n + i.1, by omega⟩

/-- Combine two `n`-bit inputs `x, y` into a `2n`-bit input `pairBits x y`. -/
def pairBits {n : ℕ} (x y : Fin n → Bool) : Fin (2 * n) → Bool :=
  fun i => if h : i.1 < n then x ⟨i.1, h⟩ else y ⟨i.1 - n, by omega⟩

lemma leftHalf_pairBits {n : ℕ} (x y : Fin n → Bool) : leftHalf (pairBits x y) = x := by
  funext i; simp [leftHalf, pairBits, i.2]

lemma rightHalf_pairBits {n : ℕ} (x y : Fin n → Bool) : rightHalf (pairBits x y) = y := by
  funext i
  have hnot : ¬ (n + i.1 < n) := by omega
  have hsub : n + i.1 - n = i.1 := by omega
  simp [rightHalf, pairBits, hnot, hsub]

/-- Lift an `n`-input program onto the left or right half of `2n` inputs. -/
def liftLeft {M A : Type} {n : ℕ} (φ : MProgram M A n) : MProgram M A (2 * n) :=
  φ.map (fun ins => (⟨ins.1.1, by omega⟩, ins.2))

def liftRight {M A : Type} {n : ℕ} (φ : MProgram M A n) : MProgram M A (2 * n) :=
  φ.map (fun ins => (⟨n + ins.1.1, by omega⟩, ins.2))

@[simp] lemma liftLeft_nil {M A : Type} {n : ℕ} :
    liftLeft ([] : MProgram M A n) = [] := rfl

@[simp] lemma liftLeft_cons {M A : Type} {n : ℕ} (ins : Fin n × (A → M)) (rest : MProgram M A n) :
    liftLeft (ins :: rest) = (⟨ins.1.1, by omega⟩, ins.2) :: liftLeft rest := rfl

@[simp] lemma liftRight_nil {M A : Type} {n : ℕ} :
    liftRight ([] : MProgram M A n) = [] := rfl

@[simp] lemma liftRight_cons {M A : Type} {n : ℕ} (ins : Fin n × (A → M)) (rest : MProgram M A n) :
    liftRight (ins :: rest) = (⟨n + ins.1.1, by omega⟩, ins.2) :: liftRight rest := rfl

lemma liftLeft_eval {M : Type} [Monoid M] {n : ℕ} (φ : MProgram M Bool n) (z : Fin (2 * n) → Bool) :
    (liftLeft φ).eval z = φ.eval (leftHalf z) := by
  induction φ with
  | nil => rfl
  | cons ins rest ih => rw [liftLeft_cons, MProgram.eval_cons, MProgram.eval_cons, ih]; rfl

lemma liftRight_eval {M : Type} [Monoid M] {n : ℕ} (φ : MProgram M Bool n) (z : Fin (2 * n) → Bool) :
    (liftRight φ).eval z = φ.eval (rightHalf z) := by
  induction φ with
  | nil => rfl
  | cons ins rest ih => rw [liftRight_cons, MProgram.eval_cons, MProgram.eval_cons, ih]; rfl

/-- Product language `M_m = L_m × L_m ⊆ {0, 1}^{4m + 8}` and length-`2^{m+4}` `BA_2`-program `Φ_m`. -/
def Mm (m : ℕ) (hm : 1 ≤ m) : Set (Fin (2 * (4 + 2 * m)) → Bool) :=
  {z | leftHalf z ∈ Lm m hm ∧ rightHalf z ∈ Lm m hm}

def PhiProg (m : ℕ) (hm : 1 ≤ m) : MProgram BA2 Bool (2 * (4 + 2 * m)) :=
  liftLeft (phiProg m hm) ++ liftRight (phiProg m hm)

-- Helper lemmas for `flatMap` on pure-literal walks.
private lemma list_sum_take_rev_neg (L : List ℤ) (t : ℕ) (ht : t ≤ L.length) :
    (((L.reverse).map (- ·)).take t).sum = (L.take (L.length - t)).sum - L.sum := by
  induction L using List.reverseRecOn generalizing t with
  | nil =>
    have ht0 : t = 0 := by simpa using ht
    subst ht0; simp
  | append_singleton L a ih =>
    simp only [List.reverse_append, List.reverse_cons, List.reverse_nil, List.nil_append,
      List.singleton_append, List.map_cons, List.length_append, List.length_singleton] at ht ⊢
    cases t with
    | zero => simp
    | succ t' =>
      have ht' : t' ≤ L.length := by omega
      have hsub : L.length + 1 - (t' + 1) = L.length - t' := by omega
      rw [List.take_succ_cons, List.sum_cons, ih t' ht', hsub,
        List.take_append_of_le_length (by omega : L.length - t' ≤ L.length),
        List.sum_append, List.sum_singleton]
      ring

private lemma prefixSum_pureRevNeg {d : ℕ} (W : PureProg d) (t : ℕ) (ht : t ≤ W.length)
    (z : Fin d → Bool) :
    prefixSum (pureRevNeg W) t z = prefixSum W (W.length - t) z - prefixSum W W.length z := by
  unfold prefixSum pureRevNeg
  have hinner : (W.reverse.map (fun s => PureStep.mk s.idx s.kind.neg)).map (fun s => s.delta z) =
      ((W.map (fun s => s.delta z)).reverse).map (- ·) := by
    conv_rhs => rw [← List.map_reverse, List.map_map]
    rw [List.map_map]
    congr 1; funext s; exact s.kind.sigma_neg (z s.idx)
  rw [List.map_take, hinner]
  have hlen : t ≤ (W.map (fun s => s.delta z)).length := by simpa using ht
  rw [list_sum_take_rev_neg _ t hlen]
  simp [List.map_take]

private lemma prefixSum_flatMap_zero_steps {d : ℕ} (W : PureProg d)
    (f : PureStep d → PureProg d) (x : Fin d → Bool)
    (hstep : ∀ s ∈ W,
      (∀ t ≤ (f s).length, prefixSum (f s) t x = 0 ∨ prefixSum (f s) t x = s.delta x) ∧
      prefixSum (f s) (f s).length x = s.delta x) :
    prefixSum (W.flatMap f) (W.flatMap f).length x = prefixSum W W.length x ∧
    (∀ t ≤ (W.flatMap f).length, ∃ t' ≤ W.length, prefixSum (W.flatMap f) t x = prefixSum W t' x) := by
  induction W with
  | nil =>
    refine ⟨rfl, fun t ht => ⟨0, le_rfl, ?_⟩⟩
    have : t = 0 := by simpa using ht
    subst this; rfl
  | cons s rest ih =>
    have hs := hstep s List.mem_cons_self
    have hrest := ih (fun r hr => hstep r (List.mem_cons_of_mem s hr))
    rw [List.flatMap_cons]
    have htot : prefixSum (f s ++ rest.flatMap f) (f s ++ rest.flatMap f).length x =
        prefixSum (s :: rest) (s :: rest).length x := by
      rw [List.length_append, prefixSum_append_right, hs.2, hrest.1]
      simp [prefixSum]
    refine ⟨htot, fun t ht => ?_⟩
    rw [List.length_append] at ht
    by_cases hlt : t ≤ (f s).length
    · rw [prefixSum_append_left _ _ t hlt]
      rcases hs.1 t hlt with h0 | hd
      · exact ⟨0, Nat.zero_le _, by simpa using h0⟩
      · exact ⟨1, by simp, by simpa [prefixSum] using hd⟩
    · have hge : (f s).length ≤ t := by omega
      have hsub_le : t - (f s).length ≤ (rest.flatMap f).length := by omega
      rcases hrest.2 (t - (f s).length) hsub_le with ⟨t', ht'le, ht'eq⟩
      refine ⟨t' + 1, by simp; omega, ?_⟩
      have htsplit : t = (f s).length + (t - (f s).length) := by omega
      rw [htsplit, prefixSum_append_right, hs.2, ht'eq]
      simp [prefixSum]

private lemma prefixSum_flatMap_balanced_blocks {d : ℕ} (W : PureProg d)
    (f : PureStep d → PureProg d) (x : Fin d → Bool) (base : ℤ)
    (hstep : ∀ s ∈ W,
      prefixSum (f s) (f s).length x = 0 ∧
      (∀ t ≤ (f s).length, 0 ≤ base + prefixSum (f s) t x ∧ base + prefixSum (f s) t x ≤ 1))
    (hbase : 0 ≤ base ∧ base ≤ 1) :
    prefixSum (W.flatMap f) (W.flatMap f).length x = 0 ∧
    (∀ t ≤ (W.flatMap f).length,
      0 ≤ base + prefixSum (W.flatMap f) t x ∧ base + prefixSum (W.flatMap f) t x ≤ 1) := by
  induction W with
  | nil =>
    refine ⟨rfl, fun t ht => ?_⟩
    have : t = 0 := by simpa using ht
    subst this; simpa using hbase
  | cons s rest ih =>
    have hs := hstep s List.mem_cons_self
    have hrest := ih (fun r hr => hstep r (List.mem_cons_of_mem s hr))
    rw [List.flatMap_cons]
    refine ⟨?_, fun t ht => ?_⟩
    · rw [List.length_append, prefixSum_append_right, hs.1, hrest.1]; ring
    · rw [List.length_append] at ht
      by_cases hlt : t ≤ (f s).length
      · rw [prefixSum_append_left _ _ t hlt]; exact hs.2 t hlt
      · have htsplit : t = (f s).length + (t - (f s).length) := by omega
        rw [htsplit, prefixSum_append_right, hs.1, zero_add]
        exact hrest.2 (t - (f s).length) (by omega)

-- Structural counts, length, and total sum of `walkA_aux` and `walkB_aux`!
private lemma walkAB_aux_spec (m : ℕ) (isB : Bool) :
    ∀ (lvl : ℕ) (h : lvl < m),
      let W := if isB then walkB_aux m lvl h else walkA_aux m lvl h
      W.length = 2 ^ (lvl + 2) - 2 ∧
      (∀ s ∈ W, ∃ j : Fin m, j.1 ≤ lvl ∧ (s.idx = xVar m j ∨ s.idx = zVar m j) ∧ s.kind = levelKind j.1) ∧
      W.countP (fun s => decide (s.idx = xVar m ⟨lvl, h⟩ ∨ s.idx = zVar m ⟨lvl, h⟩)) = 2 ^ (lvl + 1) ∧
      (∀ x : Fin (4 + 2 * m) → Bool,
        prefixSum W W.length x =
          ∑ j : Fin m, if j.1 ≤ lvl then
            (-1 : ℤ) ^ (j.1 + 1) * (2 : ℤ) ^ j.1 * (bitInt (x (xVar m j)) + bitInt (x (zVar m j)))
          else 0) := by
  intro lvl
  induction lvl with
  | zero =>
    intro h
    have hW : (if isB then walkB_aux m 0 h else walkA_aux m 0 h) =
        [⟨xVar m ⟨0, h⟩, .negVar⟩, ⟨zVar m ⟨0, h⟩, .negVar⟩] := by
      cases isB <;> rfl
    dsimp only
    rw [hW]
    refine ⟨by simp, ?_, ?_, fun x => ?_⟩
    · intro s hs
      simp only [List.mem_cons, List.not_mem_nil, or_false] at hs
      rcases hs with rfl | rfl
      · exact ⟨⟨0, h⟩, le_rfl, Or.inl rfl, rfl⟩
      · exact ⟨⟨0, h⟩, le_rfl, Or.inr rfl, rfl⟩
    · simp
    · have hsum : (∑ j : Fin m, if j.1 ≤ 0 then
          (-1 : ℤ) ^ (j.1 + 1) * (2 : ℤ) ^ j.1 * (bitInt (x (xVar m j)) + bitInt (x (zVar m j)))
          else 0) = -(bitInt (x (xVar m ⟨0, h⟩)) + bitInt (x (zVar m ⟨0, h⟩))) := by
        rw [Finset.sum_eq_single ⟨0, h⟩]
        · simp
        · intro j _ hne
          have hj0 : ¬ (j.1 ≤ 0) := by
            intro hle; exact hne (Fin.ext (by dsimp; omega))
          simp [hj0]
        · intro habs; exact absurd (Finset.mem_univ _) habs
      rw [hsum]
      simp [prefixSum, PureStep.delta, LitKind.evalBA2, ba2Sigma, bitInt]
      cases x (xVar m ⟨0, h⟩) <;> cases x (zVar m ⟨0, h⟩) <;> rfl
  | succ r ih =>
    intro h
    have hr : r < m := by omega
    rcases ih hr with ⟨hlen_r, hmem_r, hcnt_r, hsum_r⟩
    let prevW := if isB then walkB_aux m r hr else walkA_aux m r hr
    let bef : Bool := if isB then decide (r % 2 = 1) else decide (r % 2 = 0)
    have hW_eq : (if isB then walkB_aux m (r + 1) h else walkA_aux m (r + 1) h) =
        prevW.flatMap (substLvl m r h bef) := by
      cases isB <;> rfl
    dsimp only
    rw [hW_eq]
    -- Helper: length, count, and sum of `L.flatMap (substLvl m r h bef)` for any `L` with all steps at levels `≤ r`!
    have hflat_len : ∀ L : PureProg (4 + 2 * m),
        (L.flatMap (substLvl m r h bef)).length =
          L.length + 2 * L.countP (fun s => decide (s.idx = xVar m ⟨r, hr⟩ ∨ s.idx = zVar m ⟨r, hr⟩)) := by
      intro L
      induction L with
      | nil => simp
      | cons s rest ihL =>
        simp only [List.flatMap_cons, List.length_append, List.length_cons, List.countP_cons, ihL]
        unfold substLvl
        by_cases hs : s.idx = xVar m ⟨r, hr⟩ ∨ s.idx = zVar m ⟨r, hr⟩
        · cases bef <;> simp [hs] <;> omega
        · simp [hs]; omega
    have hflat_cnt : ∀ L : PureProg (4 + 2 * m),
        (∀ s ∈ L, s.idx ≠ xVar m ⟨r + 1, h⟩ ∧ s.idx ≠ zVar m ⟨r + 1, h⟩) →
        (L.flatMap (substLvl m r h bef)).countP
          (fun s => decide (s.idx = xVar m ⟨r + 1, h⟩ ∨ s.idx = zVar m ⟨r + 1, h⟩)) =
          2 * L.countP (fun s => decide (s.idx = xVar m ⟨r, hr⟩ ∨ s.idx = zVar m ⟨r, hr⟩)) := by
      intro L hno
      induction L with
      | nil => simp
      | cons s rest ihL =>
        have hs_no := hno s List.mem_cons_self
        have hrest_no := ihL (fun u hu => hno u (List.mem_cons_of_mem s hu))
        simp only [List.flatMap_cons, List.countP_append, List.countP_cons, hrest_no]
        unfold substLvl
        by_cases hs : s.idx = xVar m ⟨r, hr⟩ ∨ s.idx = zVar m ⟨r, hr⟩
        · cases bef <;> simp [hs, hs_no.1, hs_no.2] <;> omega
        · simp [hs, hs_no.1, hs_no.2]
    have hflat_sum : ∀ (L : PureProg (4 + 2 * m)) (x : Fin (4 + 2 * m) → Bool),
        prefixSum (L.flatMap (substLvl m r h bef)) (L.flatMap (substLvl m r h bef)).length x =
          prefixSum L L.length x +
            (L.countP (fun s => decide (s.idx = xVar m ⟨r, hr⟩ ∨ s.idx = zVar m ⟨r, hr⟩)) : ℤ) *
              ((-1 : ℤ) ^ (r + 2) * (bitInt (x (xVar m ⟨r + 1, h⟩)) + bitInt (x (zVar m ⟨r + 1, h⟩)))) := by
      intro L x
      induction L with
      | nil => simp [prefixSum]
      | cons s rest ihL =>
        simp only [List.flatMap_cons, List.length_append, prefixSum_append_right, ihL,
          List.countP_cons]
        have hprev_cons : prefixSum (s :: rest) (s :: rest).length x =
            s.delta x + prefixSum rest rest.length x := by
          simp [prefixSum]
        rw [hprev_cons]
        unfold substLvl
        by_cases hs : s.idx = xVar m ⟨r, hr⟩ ∨ s.idx = zVar m ⟨r, hr⟩
        · have hx1 := levelKind_delta (r + 1) (xVar m ⟨r + 1, h⟩) x
          have hz1 := levelKind_delta (r + 1) (zVar m ⟨r + 1, h⟩) x
          cases bef <;> simp only [hs, ↓reduceIte, Bool.false_eq_true, prefixSum_total, List.map_cons,
            List.map_nil, List.sum_cons, List.sum_nil, add_zero, hx1, hz1, decide_true,
            Nat.cast_add, Nat.cast_one] <;> ring
        · simp only [hs, ↓reduceIte, decide_false, Bool.false_eq_true, prefixSum_total, List.map_cons,
            List.map_nil, List.sum_cons, List.sum_nil, add_zero]
          ring
    have hno_prev : ∀ s ∈ prevW, s.idx ≠ xVar m ⟨r + 1, h⟩ ∧ s.idx ≠ zVar m ⟨r + 1, h⟩ := by
      intro s hs
      rcases hmem_r s hs with ⟨j, hjle, hidx, _⟩
      rcases hidx with h1 | h1 <;> rw [h1] <;>
        exact ⟨fun heq => by have := congrArg Fin.val heq; dsimp [xVar, zVar] at this; omega,
               fun heq => by have := congrArg Fin.val heq; dsimp [xVar, zVar] at this; omega⟩
    refine ⟨?_, ?_, ?_, fun x => ?_⟩
    · rw [hflat_len prevW, hlen_r, hcnt_r]
      have hpow : 2 ^ (r + 1 + 2) = 2 ^ (r + 2) + 2 * 2 ^ (r + 1) := by ring
      have hge2 : 2 ≤ 2 ^ (r + 2) := by
        calc 2 = 2 ^ 1 := by norm_num
          _ ≤ 2 ^ (r + 2) := Nat.pow_le_pow_right (by decide) (by omega)
      omega
    · intro s hs
      rcases List.mem_flatMap.mp hs with ⟨u, hu, hsu⟩
      dsimp only [substLvl] at hsu
      split_ifs at hsu
      · simp only [List.mem_cons, List.not_mem_nil, or_false] at hsu
        rcases hsu with rfl | rfl | rfl
        · exact ⟨⟨r + 1, h⟩, le_rfl, Or.inl rfl, rfl⟩
        · exact ⟨⟨r + 1, h⟩, le_rfl, Or.inr rfl, rfl⟩
        · rcases hmem_r s hu with ⟨j, hjle, hidx, hk⟩
          exact ⟨j, by omega, hidx, hk⟩
      · simp only [List.mem_cons, List.not_mem_nil, or_false] at hsu
        rcases hsu with rfl | rfl | rfl
        · rcases hmem_r s hu with ⟨j, hjle, hidx, hk⟩
          exact ⟨j, by omega, hidx, hk⟩
        · exact ⟨⟨r + 1, h⟩, le_rfl, Or.inl rfl, rfl⟩
        · exact ⟨⟨r + 1, h⟩, le_rfl, Or.inr rfl, rfl⟩
      · simp only [List.mem_cons, List.not_mem_nil, or_false] at hsu
        subst hsu
        rcases hmem_r s hu with ⟨j, hjle, hidx, hk⟩
        exact ⟨j, by omega, hidx, hk⟩
    · rw [hflat_cnt prevW hno_prev, hcnt_r]; ring
    · rw [hflat_sum prevW x, hsum_r x, hcnt_r]
      have hsplit : (∑ j : Fin m, if j.1 ≤ r + 1 then
            (-1 : ℤ) ^ (j.1 + 1) * (2 : ℤ) ^ j.1 * (bitInt (x (xVar m j)) + bitInt (x (zVar m j)))
          else 0) =
          (∑ j : Fin m, if j.1 ≤ r then
            (-1 : ℤ) ^ (j.1 + 1) * (2 : ℤ) ^ j.1 * (bitInt (x (xVar m j)) + bitInt (x (zVar m j)))
          else 0) +
          (-1 : ℤ) ^ (r + 2) * (2 : ℤ) ^ (r + 1) *
            (bitInt (x (xVar m ⟨r + 1, h⟩)) + bitInt (x (zVar m ⟨r + 1, h⟩))) := by
        have hterm : (∑ j : Fin m, if j.1 = r + 1 then
            (-1 : ℤ) ^ (j.1 + 1) * (2 : ℤ) ^ j.1 * (bitInt (x (xVar m j)) + bitInt (x (zVar m j)))
            else 0) =
            (-1 : ℤ) ^ (r + 2) * (2 : ℤ) ^ (r + 1) *
              (bitInt (x (xVar m ⟨r + 1, h⟩)) + bitInt (x (zVar m ⟨r + 1, h⟩))) := by
          rw [Finset.sum_eq_single ⟨r + 1, h⟩]
          · simp
          · intro j _ hne
            have : j.1 ≠ r + 1 := fun heq => hne (Fin.ext heq)
            simp [this]
          · intro habs; exact absurd (Finset.mem_univ _) habs
        rw [← hterm, ← Finset.sum_add_distrib]
        refine Finset.sum_congr rfl fun j _ => ?_
        by_cases h1 : j.1 ≤ r
        · have h2 : j.1 ≤ r + 1 := by omega
          have h3 : j.1 ≠ r + 1 := by omega
          simp [h1, h2, h3]
        · by_cases h2 : j.1 = r + 1
          · simp [h2]
          · have h3 : ¬ (j.1 ≤ r + 1) := by omega
            simp [h1, h2, h3]
      rw [hsplit]
      push_cast
      ring

/-- **Lemma 2 (Part 1 — Lengths and Endpoint `L*_m`, `COUNTEREXAMPLE.md`):**
`|W_m| = 2^{m+2}`, `|φ_m| = 2^{m+3}`, `|Φ_m| = 2^{m+4}`, and `P_{|W_m|}^{W_m}(x) = L*_m(x)`. -/
theorem lemma2_walk_length_and_endpoint (m : ℕ) (hm : 1 ≤ m) :
    (walkW m hm).length = 2 ^ (m + 2) ∧
    (phiProg m hm).length = 2 ^ (m + 3) ∧
    (PhiProg m hm).length = 2 ^ (m + 4) ∧
    ∀ x : Fin (4 + 2 * m) → Bool, prefixSum (walkW m hm) (walkW m hm).length x = LStar m x := by
  have hA := walkAB_aux_spec m false (m - 1) (by omega)
  have hB := walkAB_aux_spec m true (m - 1) (by omega)
  simp only [Bool.false_eq_true, ↓reduceIte] at hA hB
  have hm1 : m - 1 + 2 = m + 1 := by omega
  have hlenW : (walkW m hm).length = 2 ^ (m + 2) := by
    simp only [walkW, List.length_append, List.length_cons, List.length_nil, hA.1, hB.1, hm1]
    have hge2 : 2 ≤ 2 ^ (m + 1) := by
      calc 2 = 2 ^ 1 := by norm_num
        _ ≤ 2 ^ (m + 1) := Nat.pow_le_pow_right (by decide) (by omega)
    have hpow : 2 ^ (m + 2) = 2 ^ (m + 1) + 2 ^ (m + 1) := by ring
    omega
  have hlenPhi1 : (phiProg m hm).length = 2 ^ (m + 3) := by
    simp only [phiProg, pureToProg_length, phiWalk, List.length_append, pureRevNeg_length, hlenW]
    ring
  have hlenPhi2 : (PhiProg m hm).length = 2 ^ (m + 4) := by
    simp only [PhiProg, liftLeft, liftRight, List.length_append, List.length_map, hlenPhi1]
    ring
  refine ⟨hlenW, hlenPhi1, hlenPhi2, fun x => ?_⟩
  have hsumW : prefixSum (walkW m hm) (walkW m hm).length x =
      (PureStep.mk (u1 m) .posVar).delta x +
      prefixSum (walkA_aux m (m - 1) (by omega)) (walkA_aux m (m - 1) (by omega)).length x +
      (PureStep.mk (u4 m) .posVar).delta x +
      prefixSum (walkB_aux m (m - 1) (by omega)) (walkB_aux m (m - 1) (by omega)).length x +
      (PureStep.mk (u3 m) .negNot).delta x +
      (PureStep.mk (u2 m) .posVar).delta x := by
    simp only [walkW, prefixSum_total, List.map_append, List.map_cons, List.map_nil,
      List.sum_append, List.sum_cons, List.sum_nil, add_zero]
    ring
  rw [hsumW, hA.2.2.2 x, hB.2.2.2 x]
  have hall_le : ∀ j : Fin m, j.1 ≤ m - 1 := fun j => by omega
  have hsumAB : (∑ j : Fin m, if j.1 ≤ m - 1 then
      (-1 : ℤ) ^ (j.1 + 1) * (2 : ℤ) ^ j.1 * (bitInt (x (xVar m j)) + bitInt (x (zVar m j)))
      else 0) +
      (∑ j : Fin m, if j.1 ≤ m - 1 then
        (-1 : ℤ) ^ (j.1 + 1) * (2 : ℤ) ^ j.1 * (bitInt (x (xVar m j)) + bitInt (x (zVar m j)))
      else 0) =
      ∑ j : Fin m, (-1 : ℤ) ^ (j.1 + 1) * (2 : ℤ) ^ (j.1 + 1) *
        (bitInt (x (xVar m j)) + bitInt (x (zVar m j))) := by
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun j _ => ?_
    simp only [hall_le j, ↓reduceIte]
    ring
  have hd1 : (PureStep.mk (u1 m) .posVar).delta x = bitInt (x (u1 m)) := by
    simp [PureStep.delta, LitKind.sigma_evalBA2, LitKind.coeff, LitKind.constTerm]
  have hd2 : (PureStep.mk (u2 m) .posVar).delta x = bitInt (x (u2 m)) := by
    simp [PureStep.delta, LitKind.sigma_evalBA2, LitKind.coeff, LitKind.constTerm]
  have hd3 : (PureStep.mk (u3 m) .negNot).delta x = bitInt (x (u3 m)) - 1 := by
    simp [PureStep.delta, LitKind.sigma_evalBA2, LitKind.coeff, LitKind.constTerm]; ring
  have hd4 : (PureStep.mk (u4 m) .posVar).delta x = bitInt (x (u4 m)) := by
    simp [PureStep.delta, LitKind.sigma_evalBA2, LitKind.coeff, LitKind.constTerm]
  unfold LStar
  rw [hd1, hd2, hd3, hd4]
  linarith [hsumAB]

-- Helper: a walk of all-zero steps preserves prefix sums identically.
private lemma prefixSum_all_zero_steps {d : ℕ} (W : PureProg d) (x : Fin d → Bool)
    (hz : ∀ s ∈ W, s.delta x = 0) :
    ∀ t ≤ W.length, prefixSum W t x = 0 := by
  intro t _
  unfold prefixSum
  have htake : ∀ s ∈ W.take t, s.delta x = 0 := fun s hs => hz s (List.mem_of_mem_take hs)
  generalize W.take t = L at htake ⊢
  induction L with
  | nil => rfl
  | cons s rest ih =>
    simp [htake s List.mem_cons_self, ih (fun u hu => htake u (List.mem_cons_of_mem s hu))]

-- Helper: check prefix sums of `W_m` when `A_m` and `B_m` satisfy given bounds!
private lemma walkW_in_Lm_of_AB {m : ℕ} (hm : 1 ≤ m) (x : Fin (4 + 2 * m) → Bool)
    (hA_end : prefixSum (walkA_aux m (m - 1) (by omega)) (walkA_aux m (m - 1) (by omega)).length x = dA)
    (hB_end : prefixSum (walkB_aux m (m - 1) (by omega)) (walkB_aux m (m - 1) (by omega)).length x = dB)
    (hA_rng : ∀ t ≤ (walkA_aux m (m - 1) (by omega)).length,
      0 ≤ bitInt (x (u1 m)) + prefixSum (walkA_aux m (m - 1) (by omega)) t x ∧
      bitInt (x (u1 m)) + prefixSum (walkA_aux m (m - 1) (by omega)) t x ≤ 1)
    (hB_rng : ∀ t ≤ (walkB_aux m (m - 1) (by omega)).length,
      0 ≤ bitInt (x (u1 m)) + dA + bitInt (x (u4 m)) + prefixSum (walkB_aux m (m - 1) (by omega)) t x ∧
      bitInt (x (u1 m)) + dA + bitInt (x (u4 m)) + prefixSum (walkB_aux m (m - 1) (by omega)) t x ≤ 1)
    (_hu1 : 0 ≤ bitInt (x (u1 m)) ∧ bitInt (x (u1 m)) ≤ 1)
    (hu4 : 0 ≤ bitInt (x (u1 m)) + dA + bitInt (x (u4 m)) ∧
      bitInt (x (u1 m)) + dA + bitInt (x (u4 m)) ≤ 1)
    (hu3 : 0 ≤ bitInt (x (u1 m)) + dA + bitInt (x (u4 m)) + dB + (bitInt (x (u3 m)) - 1) ∧
      bitInt (x (u1 m)) + dA + bitInt (x (u4 m)) + dB + (bitInt (x (u3 m)) - 1) ≤ 1)
    (hu2 : 0 ≤ bitInt (x (u1 m)) + dA + bitInt (x (u4 m)) + dB + (bitInt (x (u3 m)) - 1) + bitInt (x (u2 m)) ∧
      bitInt (x (u1 m)) + dA + bitInt (x (u4 m)) + dB + (bitInt (x (u3 m)) - 1) + bitInt (x (u2 m)) ≤ 1) :
    x ∈ Lm m hm := by
  let A := walkA_aux m (m - 1) (by omega)
  let B := walkB_aux m (m - 1) (by omega)
  let P1 : PureProg (4 + 2 * m) := [⟨u1 m, .posVar⟩]
  let P2 : PureProg (4 + 2 * m) := [⟨u4 m, .posVar⟩]
  let P3 : PureProg (4 + 2 * m) := [⟨u3 m, .negNot⟩, ⟨u2 m, .posVar⟩]
  have hd1 : prefixSum P1 1 x = bitInt (x (u1 m)) := by
    simp [P1, prefixSum, PureStep.delta, LitKind.sigma_evalBA2, LitKind.coeff, LitKind.constTerm]
  have hd4 : prefixSum P2 1 x = bitInt (x (u4 m)) := by
    simp [P2, prefixSum, PureStep.delta, LitKind.sigma_evalBA2, LitKind.coeff, LitKind.constTerm]
  have hd31 : prefixSum P3 1 x = bitInt (x (u3 m)) - 1 := by
    simp [P3, prefixSum, PureStep.delta, LitKind.sigma_evalBA2, LitKind.coeff, LitKind.constTerm]; ring
  have hd32 : prefixSum P3 2 x = bitInt (x (u3 m)) - 1 + bitInt (x (u2 m)) := by
    simp [P3, prefixSum, PureStep.delta, LitKind.sigma_evalBA2, LitKind.coeff, LitKind.constTerm]; ring
  intro t ht
  change 0 ≤ prefixSum ((((P1 ++ A) ++ P2) ++ B) ++ P3) t x ∧
    prefixSum ((((P1 ++ A) ++ P2) ++ B) ++ P3) t x ≤ 1
  have ht' : t ≤ 1 + A.length + 1 + B.length + 2 := by
    simp only [walkW, List.length_append, List.length_cons, List.length_nil] at ht
    dsimp only [A, B]; omega
  have hP1l : P1.length = 1 := rfl
  have hP2l : P2.length = 1 := rfl
  by_cases h0 : t = 0
  · subst h0; simp
  · by_cases h1 : t ≤ 1 + A.length
    · rw [prefixSum_append_left _ P3 t (by simp [hP1l, hP2l]; omega)]
      rw [prefixSum_append_left _ B t (by simp [hP1l, hP2l]; omega)]
      rw [prefixSum_append_left _ P2 t (by simp [hP1l]; omega)]
      have hts : t = P1.length + (t - 1) := by omega
      rw [hts, prefixSum_append_right P1 A (t - 1) x, hP1l, hd1]
      exact hA_rng (t - 1) (by dsimp only [A] at h1; omega)
    · by_cases h2 : t = 1 + A.length + 1
      · rw [prefixSum_append_left _ P3 t (by simp [hP1l, hP2l]; omega)]
        rw [prefixSum_append_left _ B t (by simp [hP1l, hP2l]; omega)]
        have hts : t = (P1 ++ A).length + 1 := by simp [hP1l]; omega
        rw [hts, prefixSum_append_right (P1 ++ A) P2 1 x]
        rw [List.length_append, prefixSum_append_right P1 A A.length x]
        rw [hP1l, hd1, hA_end, hd4]
        exact hu4
      · by_cases h3 : t ≤ 1 + A.length + 1 + B.length
        · rw [prefixSum_append_left _ P3 t (by simp [hP1l, hP2l]; omega)]
          have hts : t = ((P1 ++ A) ++ P2).length + (t - (1 + A.length + 1)) := by simp [hP1l, hP2l]; omega
          rw [hts, prefixSum_append_right ((P1 ++ A) ++ P2) B _ x]
          rw [List.length_append, prefixSum_append_right (P1 ++ A) P2 P2.length x]
          rw [List.length_append, prefixSum_append_right P1 A A.length x]
          rw [hP1l, hP2l, hd1, hA_end, hd4]
          exact hB_rng (t - (1 + A.length + 1)) (by dsimp only [B] at h3; omega)
        · have hts : t = (((P1 ++ A) ++ P2) ++ B).length + (t - (1 + A.length + 1 + B.length)) := by
            simp [hP1l, hP2l]; omega
          rw [hts, prefixSum_append_right (((P1 ++ A) ++ P2) ++ B) P3 _ x]
          rw [List.length_append, prefixSum_append_right ((P1 ++ A) ++ P2) B B.length x]
          rw [List.length_append, prefixSum_append_right (P1 ++ A) P2 P2.length x]
          rw [List.length_append, prefixSum_append_right P1 A A.length x]
          rw [hP1l, hP2l, hd1, hA_end, hd4, hB_end]
          have hr : t - (1 + A.length + 1 + B.length) = 1 ∨ t - (1 + A.length + 1 + B.length) = 2 := by omega
          rcases hr with hr1 | hr2
          · rw [hr1, hd31]; exact hu3
          · rw [hr2, hd32]; constructor <;> linarith [hu2.1, hu2.2]

-- Zero-tail invariance: if `x` is false on all levels `> k0`, then `walkA_aux` / `walkB_aux` at `lvl ≥ k0`
-- have the exact same total sum and prefix-sum set as at level `k0`!
private lemma walkAB_zero_above (m : ℕ) (isB : Bool) (x : Fin (4 + 2 * m) → Bool)
    (k0 : ℕ) (hk0 : k0 < m)
    (hzero_above : ∀ j : Fin m, k0 < j.1 → x (xVar m j) = false ∧ x (zVar m j) = false) :
    ∀ (lvl : ℕ) (hlvl : lvl < m), k0 ≤ lvl →
      let Wlvl := if isB then walkB_aux m lvl hlvl else walkA_aux m lvl hlvl
      let W0 := if isB then walkB_aux m k0 hk0 else walkA_aux m k0 hk0
      prefixSum Wlvl Wlvl.length x = prefixSum W0 W0.length x ∧
      (∀ t ≤ Wlvl.length, ∃ t' ≤ W0.length, prefixSum Wlvl t x = prefixSum W0 t' x) := by
  intro lvl
  induction lvl with
  | zero =>
    intro hlvl hle
    have hk00 : k0 = 0 := by omega
    subst hk00
    exact ⟨rfl, fun t ht => ⟨t, ht, rfl⟩⟩
  | succ r ih =>
    intro hlvl hle
    by_cases heq : k0 = r + 1
    · subst heq
      exact ⟨rfl, fun t ht => ⟨t, ht, rfl⟩⟩
    · have hle' : k0 ≤ r := by omega
      have hr : r < m := by omega
      rcases ih hr hle' with ⟨hend_r, hrng_r⟩
      let prevW := if isB then walkB_aux m r hr else walkA_aux m r hr
      let bef : Bool := if isB then decide (r % 2 = 1) else decide (r % 2 = 0)
      have hW_eq : (if isB then walkB_aux m (r + 1) hlvl else walkA_aux m (r + 1) hlvl) =
          prevW.flatMap (substLvl m r hlvl bef) := by
        cases isB <;> rfl
      have hxz := hzero_above ⟨r + 1, hlvl⟩ (by dsimp; omega)
      have hdx : (PureStep.mk (xVar m ⟨r + 1, hlvl⟩) (levelKind (r + 1))).delta x = 0 := by
        rw [levelKind_delta, hxz.1]; simp [bitInt]
      have hdz : (PureStep.mk (zVar m ⟨r + 1, hlvl⟩) (levelKind (r + 1))).delta x = 0 := by
        rw [levelKind_delta, hxz.2]; simp [bitInt]
      have hstep : ∀ s ∈ prevW,
          (∀ t ≤ (substLvl m r hlvl bef s).length,
            prefixSum (substLvl m r hlvl bef s) t x = 0 ∨
            prefixSum (substLvl m r hlvl bef s) t x = s.delta x) ∧
          prefixSum (substLvl m r hlvl bef s) (substLvl m r hlvl bef s).length x = s.delta x := by
        intro s _
        by_cases hcond : s.idx = xVar m ⟨r, by omega⟩ ∨ s.idx = zVar m ⟨r, by omega⟩
        · cases bef
          · simp only [substLvl, hcond, ↓reduceIte, Bool.false_eq_true]
            refine ⟨fun t ht => ?_, by simp [prefixSum, hdx, hdz]⟩
            have ht3 : t = 0 ∨ t = 1 ∨ t = 2 ∨ t = 3 := by simp at ht; omega
            rcases ht3 with rfl | rfl | rfl | rfl <;> simp [prefixSum, hdx, hdz]
          · simp only [substLvl, hcond, ↓reduceIte]
            refine ⟨fun t ht => ?_, by simp [prefixSum, hdx, hdz]⟩
            have ht3 : t = 0 ∨ t = 1 ∨ t = 2 ∨ t = 3 := by simp at ht; omega
            rcases ht3 with rfl | rfl | rfl | rfl <;> simp [prefixSum, hdx, hdz]
        · simp only [substLvl, hcond, ↓reduceIte]
          refine ⟨fun t ht => ?_, by simp [prefixSum]⟩
          have ht1 : t = 0 ∨ t = 1 := by simp at ht; omega
          rcases ht1 with rfl | rfl <;> simp [prefixSum]
      have hflat := prefixSum_flatMap_zero_steps prevW (substLvl m r hlvl bef) x hstep
      dsimp only
      rw [hW_eq]
      refine ⟨hflat.1.trans hend_r, fun t ht => ?_⟩
      rcases hflat.2 t ht with ⟨t1, ht1le, ht1eq⟩
      rcases hrng_r t1 ht1le with ⟨t0, ht0le, ht0eq⟩
      exact ⟨t0, ht0le, ht1eq.trans ht0eq⟩

/-- **Lemma 2 (Part 2 & Part 3 — Witnesses `X_m ⊆ L_m`, `y* ∉ L_m`, and Non-Constant Coordinates):** -/
theorem lemma2_witnesses (m : ℕ) (hm : 1 ≤ m) :
    (∀ p ∈ Xm m, p ∈ Lm m hm) ∧
    (yStar m ∉ Lm m hm ∧ prefixSum (walkW m hm) (walkW m hm).length (yStar m) = 2) ∧
    (∀ i : Fin (4 + 2 * m), (∃ p ∈ Xm m, p i = false) ∧ (∃ q ∈ Xm m, q i = true)) := by
  have hA_spec := walkAB_aux_spec m false (m - 1) (by omega)
  have hB_spec := walkAB_aux_spec m true (m - 1) (by omega)
  simp only [Bool.false_eq_true, ↓reduceIte] at hA_spec hB_spec
  -- Helper for Level-0 points (all x_j = z_j = false)
  have hLvl0 : ∀ (p : Fin (4 + 2 * m) → Bool),
      (∀ j : Fin m, p (xVar m j) = false ∧ p (zVar m j) = false) →
      (0 ≤ bitInt (p (u1 m)) ∧ bitInt (p (u1 m)) ≤ 1) →
      (0 ≤ bitInt (p (u1 m)) + bitInt (p (u4 m)) ∧ bitInt (p (u1 m)) + bitInt (p (u4 m)) ≤ 1) →
      (0 ≤ bitInt (p (u1 m)) + bitInt (p (u4 m)) + (bitInt (p (u3 m)) - 1) ∧
        bitInt (p (u1 m)) + bitInt (p (u4 m)) + (bitInt (p (u3 m)) - 1) ≤ 1) →
      (0 ≤ bitInt (p (u1 m)) + bitInt (p (u4 m)) + (bitInt (p (u3 m)) - 1) + bitInt (p (u2 m)) ∧
        bitInt (p (u1 m)) + bitInt (p (u4 m)) + (bitInt (p (u3 m)) - 1) + bitInt (p (u2 m)) ≤ 1) →
      p ∈ Lm m hm := by
    intro p hxz hu1 hu4 hu3 hu2
    have hAz : ∀ s ∈ walkA_aux m (m - 1) (by omega), s.delta p = 0 := by
      intro s hs
      rcases hA_spec.2.1 s hs with ⟨j, _, hidx, hkd⟩
      have hpx : p s.idx = false := by rcases hidx with h1 | h1 <;> rw [h1]; exact (hxz j).1; exact (hxz j).2
      rw [show s = PureStep.mk s.idx (levelKind j.1) from by cases s; simp at hkd; subst hkd; rfl]
      rw [levelKind_delta, hpx]; simp [bitInt]
    have hBz : ∀ s ∈ walkB_aux m (m - 1) (by omega), s.delta p = 0 := by
      intro s hs
      rcases hB_spec.2.1 s hs with ⟨j, _, hidx, hkd⟩
      have hpx : p s.idx = false := by rcases hidx with h1 | h1 <;> rw [h1]; exact (hxz j).1; exact (hxz j).2
      rw [show s = PureStep.mk s.idx (levelKind j.1) from by cases s; simp at hkd; subst hkd; rfl]
      rw [levelKind_delta, hpx]; simp [bitInt]
    have hA0 := prefixSum_all_zero_steps _ p hAz
    have hB0 := prefixSum_all_zero_steps _ p hBz
    exact walkW_in_Lm_of_AB hm p (hA0 _ le_rfl) (hB0 _ le_rfl)
      (fun t ht => by rw [hA0 t ht, add_zero]; exact hu1)
      (fun t ht => by rw [hB0 t ht, add_zero, add_zero]; exact hu4)
      hu1 (by simpa using hu4) (by simpa using hu3) (by simpa using hu2)
  -- Helper: any u_a is disjoint from xVar/zVar
  have hxz_of_u : ∀ (S : List (Fin (4 + 2 * m))), (∀ i ∈ S, i.1 < 4) →
      ∀ j : Fin m, indVec S (xVar m j) = false ∧ indVec S (zVar m j) = false := by
    intro S hS j
    constructor <;> simp only [indVec, decide_eq_false_iff_not] <;> intro hmem <;>
      have := hS _ hmem <;> dsimp [xVar, zVar] at this <;> omega
  -- Helper: Level-k witness membership in Lm
  have hLvlk : ∀ (k : Fin m) (isZ : Bool),
      (if isZ then ptLvlZ m k else ptLvlX m k) ∈ Lm m hm := by
    intro k isZ
    cases hk : k.1 with
    | zero =>
      -- Level 1 (`k = 0`): `p = 1_{u1,u2,u3,u4, w}` with `w ∈ {x_0, z_0}`!
      let wv : Fin (4 + 2 * m) := if isZ then zVar m k else xVar m k
      have hp_eq : (if isZ then ptLvlZ m k else ptLvlX m k) =
          indVec [u1 m, u2 m, u3 m, u4 m, wv] := by
        cases isZ <;> simp [ptLvlZ, ptLvlX, hk, wv]
      rw [hp_eq]
      let p := indVec [u1 m, u2 m, u3 m, u4 m, wv]
      have hzero_above : ∀ j : Fin m, 0 < j.1 → p (xVar m j) = false ∧ p (zVar m j) = false := by
        intro j hj
        constructor <;> simp only [p, indVec, decide_eq_false_iff_not, List.mem_cons, List.not_mem_nil,
          or_false, not_or]
        · refine ⟨?_, ?_, ?_, ?_, ?_⟩
          all_goals (intro heq; have := congrArg Fin.val heq; cases isZ <;> dsimp [u1, u2, u3, u4, xVar, zVar, wv] at this <;> omega)
        · refine ⟨?_, ?_, ?_, ?_, ?_⟩
          all_goals (intro heq; have := congrArg Fin.val heq; cases isZ <;> dsimp [u1, u2, u3, u4, xVar, zVar, wv] at this <;> omega)
      have hA_red := walkAB_zero_above m false p 0 (by omega) hzero_above (m - 1) (by omega) (Nat.zero_le _)
      have hB_red := walkAB_zero_above m true p 0 (by omega) hzero_above (m - 1) (by omega) (Nat.zero_le _)
      simp only [Bool.false_eq_true, ↓reduceIte] at hA_red hB_red
      have hpx0 : p (xVar m ⟨0, by omega⟩) = !isZ := by
        have hkeq : k = ⟨0, by omega⟩ := Fin.ext hk
        cases isZ
        · simp [p, wv, hkeq]
        · simp only [p, wv, indVec, decide_eq_false_iff_not, List.mem_cons, List.not_mem_nil,
            or_false, not_or, Bool.not_true]
          refine ⟨?_, ?_, ?_, ?_, ?_⟩
          all_goals (intro heq; have := congrArg Fin.val heq; dsimp [u1, u2, u3, u4, xVar, zVar] at this; omega)
      have hpz0 : p (zVar m ⟨0, by omega⟩) = isZ := by
        have hkeq : k = ⟨0, by omega⟩ := Fin.ext hk
        cases isZ
        · simp only [p, wv, indVec, decide_eq_false_iff_not, List.mem_cons, List.not_mem_nil,
            or_false, not_or]
          refine ⟨?_, ?_, ?_, ?_, ?_⟩
          all_goals (intro heq; have := congrArg Fin.val heq; dsimp [u1, u2, u3, u4, xVar, zVar] at this; omega)
        · simp [p, wv, hkeq]
      have hW0_end : prefixSum (walkA_aux m 0 (by omega)) (walkA_aux m 0 (by omega)).length p = -1 := by
        cases isZ <;> simp [walkA_aux, prefixSum, PureStep.delta, hpx0, hpz0, LitKind.evalBA2, ba2Sigma]
      have hW0_rng : ∀ t ≤ (walkA_aux m 0 (by omega)).length,
          0 ≤ 1 + prefixSum (walkA_aux m 0 (by omega)) t p ∧
          1 + prefixSum (walkA_aux m 0 (by omega)) t p ≤ 1 := by
        intro t ht
        have ht2 : t = 0 ∨ t = 1 ∨ t = 2 := by simp [walkA_aux] at ht; omega
        rcases ht2 with rfl | rfl | rfl <;> cases isZ <;>
          simp [walkA_aux, prefixSum, PureStep.delta, hpx0, hpz0, LitKind.evalBA2, ba2Sigma]
      have hpu1 : bitInt (p (u1 m)) = 1 := by simp [p, bitInt]
      have hpu2 : bitInt (p (u2 m)) = 1 := by simp [p, bitInt]
      have hpu3 : bitInt (p (u3 m)) = 1 := by simp [p, bitInt]
      have hpu4 : bitInt (p (u4 m)) = 1 := by simp [p, bitInt]
      have hB0_eq : walkB_aux m 0 (by omega) = walkA_aux m 0 (by omega) := rfl
      exact walkW_in_Lm_of_AB hm p (hA_red.1.trans hW0_end) (hB_red.1.trans hW0_end)
        (fun t ht => by
          rcases hA_red.2 t ht with ⟨t', ht'le, ht'eq⟩
          rw [hpu1, ht'eq]; exact hW0_rng t' ht'le)
        (fun t ht => by
          rcases hB_red.2 t ht with ⟨t', ht'le, ht'eq⟩
          rw [hpu1, hpu4, ht'eq, hB0_eq]; simpa using hW0_rng t' ht'le)
        (by omega) (by omega) (by omega) (by omega)
    | succ r =>
      -- Level `k + 1 = r + 2 ≥ 2`!
      let wv : Fin (4 + 2 * m) := if isZ then zVar m k else xVar m k
      let p := if isZ then ptLvlZ m k else ptLvlX m k
      have hp_def : p =
          if r % 2 = 0 then
            indVec [u4 m, xVar m ⟨r, by omega⟩, zVar m ⟨r, by omega⟩, wv]
          else
            indVec [u2 m, u4 m, xVar m ⟨r, by omega⟩, zVar m ⟨r, by omega⟩, wv] := by
        cases isZ <;> simp [p, ptLvlZ, ptLvlX, hk, wv]
      have hp_zero_ne : ∀ j : Fin m, j.1 ≠ r → j.1 ≠ r + 1 →
          p (xVar m j) = false ∧ p (zVar m j) = false := by
        intro j hj1 hj2
        rw [hp_def]
        split_ifs
        · constructor <;> simp only [indVec, decide_eq_false_iff_not, List.mem_cons, List.not_mem_nil,
            or_false, not_or] <;> refine ⟨?_, ?_, ?_, ?_⟩ <;>
            intro heq <;> have := congrArg Fin.val heq <;> cases isZ <;>
            dsimp [u2, u4, xVar, zVar, wv] at this <;> omega
        · constructor <;> simp only [indVec, decide_eq_false_iff_not, List.mem_cons, List.not_mem_nil,
            or_false, not_or] <;> refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;>
            intro heq <;> have := congrArg Fin.val heq <;> cases isZ <;>
            dsimp [u2, u4, xVar, zVar, wv] at this <;> omega
      have hzero_above : ∀ j : Fin m, r + 1 < j.1 → p (xVar m j) = false ∧ p (zVar m j) = false :=
        fun j hj => hp_zero_ne j (by omega) (by omega)
      have hA_red := walkAB_zero_above m false p (r + 1) (by omega) hzero_above (m - 1) (by omega) (by omega)
      have hB_red := walkAB_zero_above m true p (r + 1) (by omega) hzero_above (m - 1) (by omega) (by omega)
      simp only [Bool.false_eq_true, ↓reduceIte] at hA_red hB_red
      have hpx_r : p (xVar m ⟨r, by omega⟩) = true := by rw [hp_def]; split_ifs <;> simp
      have hpz_r : p (zVar m ⟨r, by omega⟩) = true := by rw [hp_def]; split_ifs <;> simp
      have hkeq : k = ⟨r + 1, by omega⟩ := Fin.ext hk
      have hpx_r1 : p (xVar m ⟨r + 1, by omega⟩) = !isZ := by
        rw [hp_def]; cases isZ
        · split_ifs <;> simp [wv, hkeq]
        · split_ifs <;> simp only [wv, indVec, decide_eq_false_iff_not, List.mem_cons, List.not_mem_nil,
            or_false, not_or, Bool.not_true]
          · refine ⟨?_, ?_, ?_, ?_⟩
            all_goals (intro heq; have := congrArg Fin.val heq; dsimp [u4, xVar, zVar] at this; omega)
          · refine ⟨?_, ?_, ?_, ?_, ?_⟩
            all_goals (intro heq; have := congrArg Fin.val heq; dsimp [u2, u4, xVar, zVar] at this; omega)
      have hpz_r1 : p (zVar m ⟨r + 1, by omega⟩) = isZ := by
        rw [hp_def]; cases isZ
        · split_ifs <;> simp only [wv, indVec, decide_eq_false_iff_not, List.mem_cons, List.not_mem_nil,
            or_false, not_or]
          · refine ⟨?_, ?_, ?_, ?_⟩
            all_goals (intro heq; have := congrArg Fin.val heq; dsimp [u4, xVar, zVar] at this; omega)
          · refine ⟨?_, ?_, ?_, ?_, ?_⟩
            all_goals (intro heq; have := congrArg Fin.val heq; dsimp [u2, u4, xVar, zVar] at this; omega)
        · split_ifs <;> simp [wv, hkeq]
      -- Balanced block check for `A` (base 0) and `B` (base 1) at stage `r → r + 1`!
      have hAB_bal : ∀ (isB : Bool) (base : ℤ),
          base = (if isB then 1 else 0) →
          let W := if isB then walkB_aux m (r + 1) (by omega) else walkA_aux m (r + 1) (by omega)
          prefixSum W W.length p = 0 ∧
          (∀ t ≤ W.length, 0 ≤ base + prefixSum W t p ∧ base + prefixSum W t p ≤ 1) := by
        intro isB base hbase
        let prevW := if isB then walkB_aux m r (by omega) else walkA_aux m r (by omega)
        let bef : Bool := if isB then decide (r % 2 = 1) else decide (r % 2 = 0)
        have hW_eq : (if isB then walkB_aux m (r + 1) (by omega) else walkA_aux m (r + 1) (by omega)) =
            prevW.flatMap (substLvl m r (by omega) bef) := by
          cases isB <;> rfl
        have hprev_mem := (walkAB_aux_spec m isB r (by omega)).2.1
        dsimp only at hprev_mem ⊢
        rw [hW_eq]
        apply prefixSum_flatMap_balanced_blocks prevW (substLvl m r (by omega) bef) p base _ (by
          cases isB <;> simp at hbase <;> omega)
        intro s hs
        rcases hprev_mem s hs with ⟨j, hjle, hidx, hkd⟩
        have hseq : s = PureStep.mk s.idx (levelKind j.1) := by
          cases s; simp at hkd; subst hkd; rfl
        unfold substLvl
        by_cases hjr : j.1 = r
        · have hjeq : j = ⟨r, by omega⟩ := Fin.ext hjr
          have hcond : s.idx = xVar m ⟨r, by omega⟩ ∨ s.idx = zVar m ⟨r, by omega⟩ := by
            rwa [← hjeq]
          have hps : p s.idx = true := by
            rcases hcond with h1 | h1 <;> rw [h1]; exact hpx_r; exact hpz_r
          have hds : s.delta p = (-1 : ℤ) ^ (r + 1) := by
            rw [hseq, levelKind_delta, hjr, hps]; simp [bitInt]
          have hdx1 : (PureStep.mk (xVar m ⟨r + 1, by omega⟩) (levelKind (r + 1))).delta p =
              (-1 : ℤ) ^ (r + 2) * bitInt (!isZ) := by
            rw [levelKind_delta, hpx_r1]
          have hdz1 : (PureStep.mk (zVar m ⟨r + 1, by omega⟩) (levelKind (r + 1))).delta p =
              (-1 : ℤ) ^ (r + 2) * bitInt isZ := by
            rw [levelKind_delta, hpz_r1]
          by_cases hrp : r % 2 = 0
          · have hpow1 : (-1 : ℤ) ^ (r + 1) = -1 := by
              have ⟨q, hq⟩ : ∃ q, r = 2 * q := ⟨r / 2, by omega⟩
              rw [hq, pow_succ, pow_mul]; norm_num
            have hpow2 : (-1 : ℤ) ^ (r + 2) = 1 := by
              have ⟨q, hq⟩ : ∃ q, r = 2 * q := ⟨r / 2, by omega⟩
              rw [hq, show 2 * q + 2 = 2 * (q + 1) by omega, pow_mul]; norm_num
            rw [hpow1] at hds; rw [hpow2] at hdx1 hdz1
            cases isB
            · -- A: base = 0, bef = true -> `[+x, +z, -v]`
              have hb0 : base = 0 := by simpa using hbase
              have hbef : bef = true := by simp [bef, hrp]
              simp only [hcond, ↓reduceIte, hbef]
              refine ⟨by cases isZ <;> simp [prefixSum, hds, hdx1, hdz1, bitInt], fun t ht => ?_⟩
              have ht3 : t = 0 ∨ t = 1 ∨ t = 2 ∨ t = 3 := by simp at ht; omega
              rcases ht3 with rfl | rfl | rfl | rfl <;> cases isZ <;>
                simp [hb0, prefixSum, hds, hdx1, hdz1, bitInt]
            · -- B: base = 1, bef = false -> `[-v, +x, +z]`
              have hb1 : base = 1 := by simpa using hbase
              have hbef : bef = false := by simp [bef]; omega
              simp only [hcond, ↓reduceIte, hbef, Bool.false_eq_true]
              refine ⟨by cases isZ <;> simp [prefixSum, hds, hdx1, hdz1, bitInt], fun t ht => ?_⟩
              have ht3 : t = 0 ∨ t = 1 ∨ t = 2 ∨ t = 3 := by simp at ht; omega
              rcases ht3 with rfl | rfl | rfl | rfl <;> cases isZ <;>
                simp [hb1, prefixSum, hds, hdx1, hdz1, bitInt]
          · have hrp1 : r % 2 = 1 := by omega
            have hpow1 : (-1 : ℤ) ^ (r + 1) = 1 := by
              have ⟨q, hq⟩ : ∃ q, r = 2 * q + 1 := ⟨r / 2, by omega⟩
              rw [hq, show 2 * q + 1 + 1 = 2 * (q + 1) by omega, pow_mul]; norm_num
            have hpow2 : (-1 : ℤ) ^ (r + 2) = -1 := by
              have ⟨q, hq⟩ : ∃ q, r = 2 * q + 1 := ⟨r / 2, by omega⟩
              rw [hq, show 2 * q + 1 + 2 = 2 * (q + 1) + 1 by omega, pow_succ, pow_mul]; norm_num
            rw [hpow1] at hds; rw [hpow2] at hdx1 hdz1
            cases isB
            · -- A: base = 0, bef = false -> `[+v, -x, -z]`
              have hb0 : base = 0 := by simpa using hbase
              have hbef : bef = false := by simp [bef, hrp]
              simp only [hcond, ↓reduceIte, hbef, Bool.false_eq_true]
              refine ⟨by cases isZ <;> simp [prefixSum, hds, hdx1, hdz1, bitInt], fun t ht => ?_⟩
              have ht3 : t = 0 ∨ t = 1 ∨ t = 2 ∨ t = 3 := by simp at ht; omega
              rcases ht3 with rfl | rfl | rfl | rfl <;> cases isZ <;>
                simp [hb0, prefixSum, hds, hdx1, hdz1, bitInt]
            · -- B: base = 1, bef = true -> `[-x, -z, +v]`
              have hb1 : base = 1 := by simpa using hbase
              have hbef : bef = true := by simp [bef, hrp1]
              simp only [hcond, ↓reduceIte, hbef]
              refine ⟨by cases isZ <;> simp [prefixSum, hds, hdx1, hdz1, bitInt], fun t ht => ?_⟩
              have ht3 : t = 0 ∨ t = 1 ∨ t = 2 ∨ t = 3 := by simp at ht; omega
              rcases ht3 with rfl | rfl | rfl | rfl <;> cases isZ <;>
                simp [hb1, prefixSum, hds, hdx1, hdz1, bitInt]
        · -- `j.1 < r`: `s` is untouched (`[s]`) and `s.delta p = 0`!
          have hnotcond : ¬ (s.idx = xVar m ⟨r, by omega⟩ ∨ s.idx = zVar m ⟨r, by omega⟩) := by
            rintro (h1 | h1) <;> rcases hidx with h2 | h2 <;> rw [h2] at h1 <;>
              have := congrArg Fin.val h1 <;> dsimp [xVar, zVar] at this <;> omega
          have hps : p s.idx = false := by
            have h0 := hp_zero_ne j hjr (by omega)
            rcases hidx with h1 | h1 <;> rw [h1]; exact h0.1; exact h0.2
          have hds : s.delta p = 0 := by
            rw [hseq, levelKind_delta, hps]; simp [bitInt]
          simp only [hnotcond, ↓reduceIte]
          refine ⟨by simp [prefixSum, hds], fun t ht => ?_⟩
          have ht1 : t = 0 ∨ t = 1 := by simp at ht; omega
          rcases ht1 with rfl | rfl <;> cases isB <;> simp at hbase <;> simp [hbase, prefixSum, hds]
      have hA_b := hAB_bal false 0 rfl
      have hB_b := hAB_bal true 1 rfl
      simp only [Bool.false_eq_true, ↓reduceIte] at hA_b hB_b
      have hpu1 : bitInt (p (u1 m)) = 0 := by
        rw [hp_def]; split_ifs
        · have : u1 m ∉ [u4 m, xVar m ⟨r, by omega⟩, zVar m ⟨r, by omega⟩, wv] := by
            simp only [List.mem_cons, List.not_mem_nil, or_false, not_or]
            refine ⟨?_, ?_, ?_, ?_⟩
            all_goals (intro heq; have := congrArg Fin.val heq; cases isZ <;> dsimp [u1, u4, xVar, zVar, wv] at this <;> omega)
          simp [indVec, bitInt, this]
        · have : u1 m ∉ [u2 m, u4 m, xVar m ⟨r, by omega⟩, zVar m ⟨r, by omega⟩, wv] := by
            simp only [List.mem_cons, List.not_mem_nil, or_false, not_or]
            refine ⟨?_, ?_, ?_, ?_, ?_⟩
            all_goals (intro heq; have := congrArg Fin.val heq; cases isZ <;> dsimp [u1, u2, u4, xVar, zVar, wv] at this <;> omega)
          simp [indVec, bitInt, this]
      have hpu3 : bitInt (p (u3 m)) = 0 := by
        rw [hp_def]; split_ifs
        · have : u3 m ∉ [u4 m, xVar m ⟨r, by omega⟩, zVar m ⟨r, by omega⟩, wv] := by
            simp only [List.mem_cons, List.not_mem_nil, or_false, not_or]
            refine ⟨?_, ?_, ?_, ?_⟩
            all_goals (intro heq; have := congrArg Fin.val heq; cases isZ <;> dsimp [u3, u4, xVar, zVar, wv] at this <;> omega)
          simp [indVec, bitInt, this]
        · have : u3 m ∉ [u2 m, u4 m, xVar m ⟨r, by omega⟩, zVar m ⟨r, by omega⟩, wv] := by
            simp only [List.mem_cons, List.not_mem_nil, or_false, not_or]
            refine ⟨?_, ?_, ?_, ?_, ?_⟩
            all_goals (intro heq; have := congrArg Fin.val heq; cases isZ <;> dsimp [u2, u3, u4, xVar, zVar, wv] at this <;> omega)
          simp [indVec, bitInt, this]
      have hpu4 : bitInt (p (u4 m)) = 1 := by rw [hp_def]; split_ifs <;> simp [bitInt]
      have hpu2_rng : 0 ≤ bitInt (p (u2 m)) ∧ bitInt (p (u2 m)) ≤ 1 := by
        cases p (u2 m) <;> simp [bitInt]
      exact walkW_in_Lm_of_AB hm p (hA_red.1.trans hA_b.1) (hB_red.1.trans hB_b.1)
        (fun t ht => by
          rcases hA_red.2 t ht with ⟨t', ht'le, ht'eq⟩
          rw [hpu1, ht'eq]; exact hA_b.2 t' ht'le)
        (fun t ht => by
          rcases hB_red.2 t ht with ⟨t', ht'le, ht'eq⟩
          rw [hpu1, hpu4, ht'eq]; simpa using hB_b.2 t' ht'le)
        (by omega) (by omega) (by omega) (by omega)
  refine ⟨?_, ?_, ?_⟩
  · -- Part 2a: `∀ p ∈ Xm m, p ∈ Lm m hm`
    intro p hp
    rcases hp with rfl | rfl | rfl | rfl | rfl | rfl | ⟨k, rfl | rfl⟩
    · apply hLvl0 _ (hxz_of_u _ (by intro i hi; simp only [List.mem_cons, List.not_mem_nil, or_false] at hi; subst hi; simp [u4])) <;>
        simp [u1, u2, u3, u4, bitInt]
    · apply hLvl0 _ (hxz_of_u _ (by intro i hi; simp only [List.mem_cons, List.not_mem_nil, or_false] at hi; rcases hi with rfl | rfl <;> simp [u1, u2])) <;>
        simp [u1, u2, u3, u4, bitInt]
    · apply hLvl0 _ (hxz_of_u _ (by intro i hi; simp only [List.mem_cons, List.not_mem_nil, or_false] at hi; rcases hi with rfl | rfl <;> simp [u1, u3])) <;>
        simp [u1, u2, u3, u4, bitInt]
    · apply hLvl0 _ (hxz_of_u _ (by intro i hi; simp only [List.mem_cons, List.not_mem_nil, or_false] at hi; rcases hi with rfl | rfl <;> simp [u2, u4])) <;>
        simp [u1, u2, u3, u4, bitInt]
    · apply hLvl0 _ (hxz_of_u _ (by intro i hi; simp only [List.mem_cons, List.not_mem_nil, or_false] at hi; rcases hi with rfl | rfl <;> simp [u3, u4])) <;>
        simp [u1, u2, u3, u4, bitInt]
    · apply hLvl0 _ (hxz_of_u _ (by intro i hi; simp only [List.mem_cons, List.not_mem_nil, or_false] at hi; rcases hi with rfl | rfl <;> simp [u2, u3])) <;>
        simp [u1, u2, u3, u4, bitInt]
    · exact hLvlk k false
    · exact hLvlk k true
  · -- Part 2b: `yStar m ∉ Lm m hm ∧ prefixSum (walkW m hm) |W_m| (yStar m) = 2`
    have hy2 : prefixSum (walkW m hm) (walkW m hm).length (yStar m) = 2 := by
      rw [(lemma2_walk_length_and_endpoint m hm).2.2.2 (yStar m)]
      unfold LStar
      have hxz := hxz_of_u [u1 m, u2 m, u3 m] (by
        intro i hi; simp only [List.mem_cons, List.not_mem_nil, or_false] at hi
        rcases hi with rfl | rfl | rfl <;> simp [u1, u2, u3])
      have hsum0 : (∑ k : Fin m, (-1 : ℤ) ^ (k.1 + 1) * (2 : ℤ) ^ (k.1 + 1) *
          (bitInt (yStar m (xVar m k)) + bitInt (yStar m (zVar m k)))) = 0 := by
        apply Finset.sum_eq_zero
        intro k _; unfold yStar; rw [(hxz k).1, (hxz k).2]; simp [bitInt]
      rw [hsum0]
      simp [yStar, u1, u2, u3, u4, bitInt]
    exact ⟨fun hmem => by have := (hmem (walkW m hm).length le_rfl).2; omega, hy2⟩
  · -- Part 3: every coordinate takes both `false` and `true` on `Xm m`!
    intro i
    have h4in : ptU4 m ∈ Xm m := Or.inl rfl
    have h12in : ptU12 m ∈ Xm m := Or.inr (Or.inl rfl)
    have h13in : ptU13 m ∈ Xm m := Or.inr (Or.inr (Or.inl rfl))
    by_cases h0 : i.1 = 0
    · have hi : i = u1 m := Fin.ext h0; subst hi
      exact ⟨⟨ptU4 m, h4in, by simp [ptU4, u1, u4]⟩, ⟨ptU12 m, h12in, by simp [ptU12]⟩⟩
    · by_cases h1 : i.1 = 1
      · have hi : i = u2 m := Fin.ext h1; subst hi
        exact ⟨⟨ptU4 m, h4in, by simp [ptU4, u2, u4]⟩, ⟨ptU12 m, h12in, by simp [ptU12]⟩⟩
      · by_cases h2 : i.1 = 2
        · have hi : i = u3 m := Fin.ext h2; subst hi
          exact ⟨⟨ptU4 m, h4in, by simp [ptU4, u3, u4]⟩, ⟨ptU13 m, h13in, by simp [ptU13]⟩⟩
        · by_cases h3 : i.1 = 3
          · have hi : i = u4 m := Fin.ext h3; subst hi
            exact ⟨⟨ptU12 m, h12in, by simp [ptU12, u1, u2, u4]⟩, ⟨ptU4 m, h4in, by simp [ptU4]⟩⟩
          · -- `i.1 ≥ 4`: either `xVar m k` or `zVar m k`!
            let k : Fin m := ⟨(i.1 - 4) / 2, by omega⟩
            have hfalse : ptU4 m i = false := by
              simp only [ptU4, indVec, decide_eq_false_iff_not, List.mem_cons, List.not_mem_nil, or_false]
              intro heq; have := congrArg Fin.val heq; dsimp [u4] at this; omega
            by_cases hpar : (i.1 - 4) % 2 = 0
            · have hi : i = xVar m k := Fin.ext (by dsimp [xVar, k]; omega)
              refine ⟨⟨ptU4 m, h4in, hfalse⟩, ⟨ptLvlX m k, Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr ⟨k, Or.inl rfl⟩))))), ?_⟩⟩
              rw [hi]; unfold ptLvlX; split_ifs <;> simp
            · have hi : i = zVar m k := Fin.ext (by dsimp [zVar, k]; omega)
              refine ⟨⟨ptU4 m, h4in, hfalse⟩, ⟨ptLvlZ m k, Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr ⟨k, Or.inr rfl⟩))))), ?_⟩⟩
              rw [hi]; unfold ptLvlZ; split_ifs <;> simp

/-- **Lemma 2 (Part 4 — Exact Recognition of `M_m = L_m × L_m` by `(Φ_m, {1, ab})`):** -/
theorem lemma2_Phi_recognizes_Mm (m : ℕ) (hm : 1 ≤ m) :
    Recognizes (PhiProg m hm) {BA2.one, BA2.ab} (Mm m hm) := by
  -- First characterize `(phiProg m hm).eval x` for every `x`!
  have hphi : ∀ x : Fin (4 + 2 * m) → Bool,
      ((phiProg m hm).eval x = .one ∨ (phiProg m hm).eval x = .ab) ↔ x ∈ Lm m hm := by
    intro x
    let W := walkW m hm
    have hlen : (phiWalk m hm).length = 2 * W.length := by
      simp [phiWalk, pureRevNeg_length, W]; omega
    have hP_end : prefixSum (phiWalk m hm) (phiWalk m hm).length x = 0 := by
      rw [hlen, show 2 * W.length = W.length + W.length by omega]
      change prefixSum (W ++ pureRevNeg W) (W.length + W.length) x = 0
      rw [prefixSum_append_right W (pureRevNeg W) W.length x,
        prefixSum_pureRevNeg W W.length le_rfl x, Nat.sub_self, prefixSum_zero]
      ring
    have hpos_iff : (∀ t ≤ (phiWalk m hm).length,
        0 ≤ prefixSum (phiWalk m hm) t x ∧ prefixSum (phiWalk m hm) t x ≤ 1) ↔ x ∈ Lm m hm := by
      constructor
      · intro h t ht
        have htW : t ≤ W.length := ht
        have := h t (by omega)
        change 0 ≤ prefixSum (W ++ pureRevNeg W) t x ∧ prefixSum (W ++ pureRevNeg W) t x ≤ 1 at this
        rwa [prefixSum_append_left W (pureRevNeg W) t htW x] at this
      · intro hx t ht
        change 0 ≤ prefixSum (W ++ pureRevNeg W) t x ∧ prefixSum (W ++ pureRevNeg W) t x ≤ 1
        by_cases hle : t ≤ W.length
        · rw [prefixSum_append_left W (pureRevNeg W) t hle x]
          exact hx t hle
        · have hts : t = W.length + (t - W.length) := by omega
          have hsub_le : t - W.length ≤ W.length := by omega
          rw [hts, prefixSum_append_right W (pureRevNeg W) (t - W.length) x,
            prefixSum_pureRevNeg W (t - W.length) hsub_le x]
          have hsimp : prefixSum W W.length x + (prefixSum W (W.length - (t - W.length)) x - prefixSum W W.length x) =
              prefixSum W (W.length - (t - W.length)) x := by ring
          rw [hsimp]
          exact hx (W.length - (t - W.length)) (Nat.sub_le _ _)
    have hchar := lemma1_prefix_sum_char (phiWalk m hm) x
    dsimp only at hchar
    constructor
    · rintro (h1 | hab)
      · have hall := hchar.1.mp h1
        apply hpos_iff.mp
        intro t ht
        have hz : ∀ s ∈ phiWalk m hm, s.delta x = 0 := fun s hs => by simp [PureStep.delta, hall s hs, ba2Sigma]
        rw [prefixSum_all_zero_steps (phiWalk m hm) x hz t ht]; omega
      · exact hpos_iff.mp (hchar.2.2.1.mp hab).2.1
    · intro hx
      have hpos := hpos_iff.mpr hx
      by_cases hall : ∀ s ∈ phiWalk m hm, s.kind.evalBA2 (x s.idx) = .one
      · exact Or.inl (hchar.1.mpr hall)
      · exact Or.inr (hchar.2.2.1.mpr ⟨hall, hpos, hP_end⟩)
  -- Also note `(phiProg m hm).eval x` is NEVER `.a` or `.b` (since final sum is `0`)!
  have hphi_no_ab : ∀ x : Fin (4 + 2 * m) → Bool,
      (phiProg m hm).eval x ≠ .a ∧ (phiProg m hm).eval x ≠ .b := by
    intro x
    let W := walkW m hm
    have hP_end : prefixSum (phiWalk m hm) (phiWalk m hm).length x = 0 := by
      have hlen : (phiWalk m hm).length = W.length + W.length := by simp [phiWalk, pureRevNeg_length, W]
      rw [hlen]
      change prefixSum (W ++ pureRevNeg W) (W.length + W.length) x = 0
      rw [prefixSum_append_right W (pureRevNeg W) W.length x,
        prefixSum_pureRevNeg W W.length le_rfl x, Nat.sub_self, prefixSum_zero]; ring
    have hchar := lemma1_prefix_sum_char (phiWalk m hm) x
    dsimp only at hchar
    exact ⟨fun ha => by have := (hchar.2.1.mp ha).2.2; omega,
           fun hb => by have := (hchar.2.2.2.1.mp hb).2.2; omega⟩
  -- Combine via all 4×4 products of `{one, ab, ba, zero}`!
  have hprod_mem : ∀ u v : BA2, u ≠ .a → u ≠ .b → v ≠ .a → v ≠ .b →
      ((u * v = .one ∨ u * v = .ab) ↔ (u = .one ∨ u = .ab) ∧ (v = .one ∨ v = .ab)) := by
    decide
  intro z
  change (PhiProg m hm).eval z = .one ∨ (PhiProg m hm).eval z = .ab ↔
    leftHalf z ∈ Lm m hm ∧ rightHalf z ∈ Lm m hm
  rw [PhiProg, MProgram.eval_append, liftLeft_eval, liftRight_eval]
  have hu := hphi_no_ab (leftHalf z)
  have hv := hphi_no_ab (rightHalf z)
  rw [hprod_mem _ _ hu.1 hu.2 hv.1 hv.2, hphi (leftHalf z), hphi (rightHalf z)]

end Lemma2

/-! ## Section 4: Lemma 3 — Exact Mod-2 Cardinality Upper Bound `|L_m| ≤ 2^{m+4} < 2^{n-3}` -/

section Lemma3

/-- The weighted alternating sum `S(x, z) = ∑_{k=1}^m (-1)^k 2^k (x_k + z_k)` on `{0, 1}^{2m}`. -/
def altSum (m : ℕ) (xz : Fin (2 * m) → Bool) : ℤ :=
  ∑ k : Fin m, (-1 : ℤ) ^ (k.1 + 1) * (2 : ℤ) ^ (k.1 + 1) *
    (bitInt (xz ⟨2 * k.1, by omega⟩) + bitInt (xz ⟨2 * k.1 + 1, by omega⟩))

private lemma altSum_even (m : ℕ) (xz : Fin (2 * m) → Bool) : 2 ∣ altSum m xz := by
  unfold altSum
  apply Finset.dvd_sum
  intro k _
  have h2 : (2 : ℤ) ∣ (2 : ℤ) ^ (k.1 + 1) := by
    rw [pow_succ]; exact dvd_mul_left 2 _
  exact dvd_mul_of_dvd_left (dvd_mul_of_dvd_right h2 _) _

private lemma card_valid_pairs_le_two (R : ℤ) :
    (Finset.univ.filter (fun p : Bool × Bool => (R + 2 * (bitInt p.1 + bitInt p.2)) % 4 = 0)).card ≤ 2 := by
  by_cases h0 : R % 4 = 0
  · have hsub : Finset.univ.filter (fun p : Bool × Bool => (R + 2 * (bitInt p.1 + bitInt p.2)) % 4 = 0) ⊆
        {(false, false), (true, true)} := by
      rintro ⟨b0, b1⟩ hp
      have hm := (Finset.mem_filter.mp hp).2
      cases b0 <;> cases b1 <;> simp [bitInt] at hm ⊢ <;> omega
    exact (Finset.card_le_card hsub).trans (by decide)
  · have hsub : Finset.univ.filter (fun p : Bool × Bool => (R + 2 * (bitInt p.1 + bitInt p.2)) % 4 = 0) ⊆
        {(false, true), (true, false)} := by
      rintro ⟨b0, b1⟩ hp
      have hm := (Finset.mem_filter.mp hp).2
      cases b0 <;> cases b1 <;> simp [bitInt] at hm ⊢ <;> omega
    exact (Finset.card_le_card hsub).trans (by decide)

/-- Exact mod-2 fiber bound: for every `m` and every `R : ℤ`, at most `2^m` vectors in `{0, 1}^{2m}`
satisfy `altSum m xz = R`. -/
theorem card_altSum_eq_le (m : ℕ) :
    ∀ R : ℤ, (Finset.univ.filter (fun xz : Fin (2 * m) → Bool => altSum m xz = R)).card ≤ 2 ^ m := by
  induction m with
  | zero =>
    intro R
    calc (Finset.univ.filter (fun xz : Fin 0 → Bool => altSum 0 xz = R)).card
        ≤ (Finset.univ : Finset (Fin 0 → Bool)).card := Finset.card_filter_le _ _
      _ = 1 := by decide
  | succ m ih =>
    intro R
    let split : (Fin (2 * (m + 1)) → Bool) ≃ (Bool × Bool) × (Fin (2 * m) → Bool) :=
      { toFun := fun xz => ((xz ⟨0, by omega⟩, xz ⟨1, by omega⟩), fun j => xz ⟨j.1 + 2, by omega⟩)
        invFun := fun p i =>
          if h0 : i.1 = 0 then p.1.1
          else if h1 : i.1 = 1 then p.1.2
          else p.2 ⟨i.1 - 2, by omega⟩
        left_inv := fun xz => by
          funext i
          by_cases h0 : i.1 = 0
          · simp [h0]; congr 1; exact Fin.ext h0.symm
          · by_cases h1 : i.1 = 1
            · simp [h1]; congr 1; exact Fin.ext h1.symm
            · simp [h0, h1]; congr 1; exact Fin.ext (by dsimp; omega)
        right_inv := fun ⟨⟨b0, b1⟩, tail⟩ => by
          ext
          · rfl
          · rfl
          · simp }
    have halt_split : ∀ xz : Fin (2 * (m + 1)) → Bool,
        altSum (m + 1) xz =
          -2 * (bitInt (xz ⟨0, by omega⟩) + bitInt (xz ⟨1, by omega⟩)) -
          2 * altSum m (fun j => xz ⟨j.1 + 2, by omega⟩) := by
      intro xz
      unfold altSum
      rw [Fin.sum_univ_succ]
      simp only [Fin.val_zero, zero_add, pow_one, mul_zero, Fin.val_succ]
      have htail : (∑ k : Fin m, (-1 : ℤ) ^ (k.1 + 1 + 1) * (2 : ℤ) ^ (k.1 + 1 + 1) *
          (bitInt (xz ⟨2 * (k.1 + 1), by omega⟩) + bitInt (xz ⟨2 * (k.1 + 1) + 1, by omega⟩))) =
          -2 * (∑ k : Fin m, (-1 : ℤ) ^ (k.1 + 1) * (2 : ℤ) ^ (k.1 + 1) *
            (bitInt (xz ⟨2 * k.1 + 2, by omega⟩) + bitInt (xz ⟨2 * k.1 + 1 + 2, by omega⟩))) := by
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun k _ => ?_
        have hidx1 : (⟨2 * (k.1 + 1), by omega⟩ : Fin (2 * (m + 1))) = ⟨2 * k.1 + 2, by omega⟩ :=
          Fin.ext (by dsimp; omega)
        have hidx2 : (⟨2 * (k.1 + 1) + 1, by omega⟩ : Fin (2 * (m + 1))) = ⟨2 * k.1 + 1 + 2, by omega⟩ :=
          Fin.ext (by dsimp; omega)
        rw [hidx1, hidx2]
        ring
      rw [htail]; ring
    let goodP : Finset (Bool × Bool) :=
      Finset.univ.filter (fun p : Bool × Bool => (R + 2 * (bitInt p.1 + bitInt p.2)) % 4 = 0)
    let target (p : Bool × Bool) : ℤ := -(R + 2 * (bitInt p.1 + bitInt p.2)) / 2
    let S := Finset.univ.filter (fun xz : Fin (2 * (m + 1)) → Bool => altSum (m + 1) xz = R)
    let T := goodP.biUnion (fun p =>
      (Finset.univ.filter (fun tail : Fin (2 * m) → Bool => altSum m tail = target p)).map
        ⟨fun tail => (p, tail), fun _ _ h => by injection h⟩)
    have himg : S.image split ⊆ T := by
      intro y hy
      rcases Finset.mem_image.mp hy with ⟨xz, hxz, rfl⟩
      have hEq : altSum (m + 1) xz = R := (Finset.mem_filter.mp hxz).2
      rw [halt_split xz] at hEq
      have heven : 2 ∣ altSum m (fun j => xz ⟨j.1 + 2, by omega⟩) := altSum_even m _
      rcases heven with ⟨q, hq⟩
      have hmod4 : (R + 2 * (bitInt (xz ⟨0, by omega⟩) + bitInt (xz ⟨1, by omega⟩))) % 4 = 0 := by
        have : R + 2 * (bitInt (xz ⟨0, by omega⟩) + bitInt (xz ⟨1, by omega⟩)) = 4 * (-q) := by linarith
        omega
      have htgt : altSum m (fun j => xz ⟨j.1 + 2, by omega⟩) =
          target (xz ⟨0, by omega⟩, xz ⟨1, by omega⟩) := by
        have htd : target (xz ⟨0, by omega⟩, xz ⟨1, by omega⟩) =
            -(R + 2 * (bitInt (xz ⟨0, by omega⟩) + bitInt (xz ⟨1, by omega⟩))) / 2 := rfl
        rw [htd]; omega
      simp only [T, Finset.mem_biUnion, Finset.mem_map, Finset.mem_filter, Finset.mem_univ,
        true_and]
      exact ⟨(xz ⟨0, by omega⟩, xz ⟨1, by omega⟩),
        Finset.mem_filter.mpr ⟨Finset.mem_univ _, hmod4⟩,
        fun j => xz ⟨j.1 + 2, by omega⟩, htgt, rfl⟩
    calc S.card
        = (S.image split).card := (Finset.card_image_of_injective S split.injective).symm
      _ ≤ T.card := Finset.card_le_card himg
      _ ≤ ∑ p ∈ goodP, ((Finset.univ.filter (fun tail : Fin (2 * m) → Bool =>
            altSum m tail = target p)).map ⟨fun tail => (p, tail), fun _ _ h => by injection h⟩).card :=
          Finset.card_biUnion_le
      _ ≤ ∑ _p ∈ goodP, 2 ^ m := by
          refine Finset.sum_le_sum fun p _ => ?_
          rw [Finset.card_map]
          exact ih (target p)
      _ = goodP.card * 2 ^ m := by simp
      _ ≤ 2 * 2 ^ m := Nat.mul_le_mul_right _ (card_valid_pairs_le_two R)
      _ = 2 ^ (m + 1) := by ring

/-- **Lemma 3 (`COUNTEREXAMPLE.md`):** For every `m ≥ 1`, `|L_m| ≤ 2^{m+4}`, and for `m ≥ 4`,
`|L_m| < 2^{n - 3}` where `n = 4 + 2m`. -/
theorem lemma3_Lm_card_bound (m : ℕ) (hm : 1 ≤ m) :
    haveI : DecidablePred (· ∈ Lm m hm) := Classical.decPred _
    (Finset.univ.filter (fun x => x ∈ Lm m hm)).card ≤ 2 ^ (m + 4) ∧
    (4 ≤ m → (Finset.univ.filter (fun x => x ∈ Lm m hm)).card < 2 ^ ((4 + 2 * m) - 3)) := by
  classical
  let split4 : (Fin (4 + 2 * m) → Bool) ≃ (Fin 4 → Bool) × (Fin (2 * m) → Bool) :=
    { toFun := fun x => (fun i => x ⟨i.1, by omega⟩, fun j => x ⟨j.1 + 4, by omega⟩)
      invFun := fun p i => if h : i.1 < 4 then p.1 ⟨i.1, h⟩ else p.2 ⟨i.1 - 4, by omega⟩
      left_inv := fun x => by
        funext i
        by_cases h : i.1 < 4
        · simp [h]
        · simp [h]; congr 1; exact Fin.ext (by dsimp; omega)
      right_inv := fun ⟨u, xz⟩ => by
        ext i
        · simp [i.2]
        · have hnot : ¬ (i.1 + 4 < 4) := by omega
          simp [hnot] }
  let uSum (u : Fin 4 → Bool) : ℤ :=
    bitInt (u 0) + bitInt (u 1) + bitInt (u 2) + bitInt (u 3)
  let Ru (u : Fin 4 → Bool) : ℤ :=
    if (1 - uSum u) % 2 = 0 then 1 - uSum u else 2 - uSum u
  let S := Finset.univ.filter (fun x : Fin (4 + 2 * m) → Bool => x ∈ Lm m hm)
  let T := (Finset.univ : Finset (Fin 4 → Bool)).biUnion (fun u =>
    (Finset.univ.filter (fun xz : Fin (2 * m) → Bool => altSum m xz = Ru u)).map
      ⟨fun xz => (u, xz), fun _ _ h => by injection h⟩)
  have himg : S.image split4 ⊆ T := by
    intro y hy
    rcases Finset.mem_image.mp hy with ⟨x, hx, rfl⟩
    have hxLm : x ∈ Lm m hm := (Finset.mem_filter.mp hx).2
    have hLstar_rng := hxLm (walkW m hm).length le_rfl
    rw [(lemma2_walk_length_and_endpoint m hm).2.2.2 x] at hLstar_rng
    have hLstar_eq : LStar m x = uSum (split4 x).1 + altSum m (split4 x).2 - 1 := by
      unfold LStar uSum altSum
      have hsum_eq : (∑ k : Fin m, (-1 : ℤ) ^ (k.1 + 1) * (2 : ℤ) ^ (k.1 + 1) *
          (bitInt (x (xVar m k)) + bitInt (x (zVar m k)))) =
          (∑ k : Fin m, (-1 : ℤ) ^ (k.1 + 1) * (2 : ℤ) ^ (k.1 + 1) *
            (bitInt ((split4 x).2 ⟨2 * k.1, by omega⟩) + bitInt ((split4 x).2 ⟨2 * k.1 + 1, by omega⟩))) := by
        refine Finset.sum_congr rfl fun k _ => ?_
        have h1 : xVar m k = ⟨2 * k.1 + 4, by omega⟩ := Fin.ext (by dsimp [xVar]; omega)
        have h2 : zVar m k = ⟨2 * k.1 + 1 + 4, by omega⟩ := Fin.ext (by dsimp [zVar]; omega)
        simp [split4, h1, h2]
      rw [hsum_eq]
      rfl
    rw [hLstar_eq] at hLstar_rng
    have heven : altSum m (split4 x).2 % 2 = 0 := Int.emod_eq_zero_of_dvd (altSum_even m _)
    have hEqR : altSum m (split4 x).2 = Ru (split4 x).1 := by
      unfold Ru; split_ifs <;> omega
    simp only [T, Finset.mem_biUnion, Finset.mem_map, Finset.mem_filter, Finset.mem_univ,
      true_and]
    exact ⟨(split4 x).1, (split4 x).2, hEqR, rfl⟩
  have hbound : S.card ≤ 2 ^ (m + 4) := by
    calc S.card
        = (S.image split4).card := (Finset.card_image_of_injective S split4.injective).symm
      _ ≤ T.card := Finset.card_le_card himg
      _ ≤ ∑ u : Fin 4 → Bool, ((Finset.univ.filter (fun xz : Fin (2 * m) → Bool =>
            altSum m xz = Ru u)).map ⟨fun xz => (u, xz), fun _ _ h => by injection h⟩).card :=
          Finset.card_biUnion_le
      _ ≤ ∑ _u : Fin 4 → Bool, 2 ^ m := by
          refine Finset.sum_le_sum fun u _ => ?_
          rw [Finset.card_map]; exact card_altSum_eq_le m (Ru u)
      _ = (Finset.univ : Finset (Fin 4 → Bool)).card * 2 ^ m := by simp
      _ = 16 * 2 ^ m := by simp
      _ = 2 ^ (m + 4) := by ring
  refine ⟨hbound, fun hm4 => ?_⟩
  have hlt : 2 ^ (m + 4) < 2 ^ ((4 + 2 * m) - 3) :=
    Nat.pow_lt_pow_right (by decide) (by omega)
  exact lt_of_le_of_lt hbound hlt

end Lemma3

/-! ## Section 5: Lemma 4 — Exponential Weight-Forcing Lemma (`‖w‖₁ ≥ 2^{m+2}`) -/

section Lemma4

/-- Evaluate `affEval w c (indVec S)` for small explicit lists of distinct coordinates. -/
private lemma affEval_indVec_nodup {n : ℕ} (w : Fin n → ℤ) (c : ℤ) (S : List (Fin n)) (hnd : S.Nodup) :
    affEval w c (indVec S) = (S.map w).sum + c := by
  unfold affEval
  congr 1
  have hmem : ∀ i : Fin n, w i * bitInt (indVec S i) = if i ∈ S then w i else 0 := by
    intro i; by_cases h : i ∈ S <;> simp [indVec, bitInt, h]
  simp only [hmem]
  have hfin : (∑ i : Fin n, if i ∈ S then w i else 0) = ∑ i ∈ S.toFinset, w i := by
    rw [← Finset.sum_filter]
    congr 1; ext i; simp
  rw [hfin, List.sum_toFinset _ hnd]

/-- Exact Level-0 affine identity (`COUNTEREXAMPLE.md`, Lemma 4 Step 1 & Lemma 5 Case 1):
`2 Q(y*) + 2 Q(1_{u4}) = Q(1_{u1,u2}) + Q(1_{u1,u3}) + Q(1_{u2,u4}) + Q(1_{u3,u4})`. -/
lemma level0_affEval_identity (m : ℕ) (w : Fin (4 + 2 * m) → ℤ) (c : ℤ) :
    2 * affEval w c (yStar m) + 2 * affEval w c (ptU4 m) =
      affEval w c (ptU12 m) + affEval w c (ptU13 m) +
      affEval w c (ptU24 m) + affEval w c (ptU34 m) := by
  have hy : affEval w c (yStar m) = w (u1 m) + w (u2 m) + w (u3 m) + c := by
    rw [yStar, affEval_indVec_nodup w c _ (by simp [u1, u2, u3, Fin.ext_iff])]; simp [add_assoc]
  have h4 : affEval w c (ptU4 m) = w (u4 m) + c := by
    rw [ptU4, affEval_indVec_nodup w c _ (by simp)]; simp
  have h12 : affEval w c (ptU12 m) = w (u1 m) + w (u2 m) + c := by
    rw [ptU12, affEval_indVec_nodup w c _ (by simp [u1, u2, Fin.ext_iff])]; simp [add_assoc]
  have h13 : affEval w c (ptU13 m) = w (u1 m) + w (u3 m) + c := by
    rw [ptU13, affEval_indVec_nodup w c _ (by simp [u1, u3, Fin.ext_iff])]; simp [add_assoc]
  have h24 : affEval w c (ptU24 m) = w (u2 m) + w (u4 m) + c := by
    rw [ptU24, affEval_indVec_nodup w c _ (by simp [u2, u4, Fin.ext_iff])]; simp [add_assoc]
  have h34 : affEval w c (ptU34 m) = w (u3 m) + w (u4 m) + c := by
    rw [ptU34, affEval_indVec_nodup w c _ (by simp [u3, u4, Fin.ext_iff])]; simp [add_assoc]
  linarith

/-- **Lemma 4 (Exponential Weight-Forcing Lemma, `COUNTEREXAMPLE.md`):**
Any integer affine form `Q(y) = w · y + c` on `{0, 1}^{4 + 2m}` with `Q(X_m) ⊆ {0, 1}` and
`Q(y*) ∉ {0, 1}` satisfies `‖w‖₁ ≥ 2^{m+2}`. -/
theorem lemma4_weight_forcing (m : ℕ) (hm : 1 ≤ m) (w : Fin (4 + 2 * m) → ℤ) (c : ℤ)
    (hX : ∀ y ∈ Xm m, 0 ≤ affEval w c y ∧ affEval w c y ≤ 1)
    (hy : ¬ (0 ≤ affEval w c (yStar m) ∧ affEval w c (yStar m) ≤ 1)) :
    2 ^ (m + 2) ≤ l1Norm w := by
  -- WLOG `Q(y*) ≥ 2`: if `Q(y*) ≤ -1`, replace `(w, c)` by `(-w, 1 - c)` (preserving `l1Norm w`)!
  suffices hpos : ∀ (w' : Fin (4 + 2 * m) → ℤ) (c' : ℤ),
      (∀ y ∈ Xm m, 0 ≤ affEval w' c' y ∧ affEval w' c' y ≤ 1) →
      2 ≤ affEval w' c' (yStar m) → 2 ^ (m + 2) ≤ l1Norm w' by
    by_cases hge2 : 2 ≤ affEval w c (yStar m)
    · exact hpos w c hX hge2
    · have hle : affEval w c (yStar m) ≤ -1 := by omega
      have hl1_neg : l1Norm (fun i => -w i) = l1Norm w := by
        unfold l1Norm; refine Finset.sum_congr rfl fun i _ => Int.natAbs_neg _
      have haff_neg : ∀ y, affEval (fun i => -w i) (1 - c) y = 1 - affEval w c y := by
        intro y; unfold affEval
        have : (∑ i : Fin (4 + 2 * m), -w i * bitInt (y i)) = -(∑ i : Fin (4 + 2 * m), w i * bitInt (y i)) := by
          rw [← Finset.sum_neg_distrib]; refine Finset.sum_congr rfl fun i _ => by ring
        rw [this]; ring
      rw [← hl1_neg]
      apply hpos (fun i => -w i) (1 - c)
      · intro y hyX; rw [haff_neg y]; have := hX y hyX; omega
      · rw [haff_neg]; omega
  clear hX hy w c
  intro w c hX hy2
  -- Step 1 (Level 0)
  have h4_eq : affEval w c (ptU4 m) = w (u4 m) + c := by
    rw [ptU4, affEval_indVec_nodup w c _ (by simp)]; simp
  have h12_eq : affEval w c (ptU12 m) = w (u1 m) + w (u2 m) + c := by
    rw [ptU12, affEval_indVec_nodup w c _ (by simp [u1, u2, Fin.ext_iff])]; simp [add_assoc]
  have h13_eq : affEval w c (ptU13 m) = w (u1 m) + w (u3 m) + c := by
    rw [ptU13, affEval_indVec_nodup w c _ (by simp [u1, u3, Fin.ext_iff])]; simp [add_assoc]
  have h24_eq : affEval w c (ptU24 m) = w (u2 m) + w (u4 m) + c := by
    rw [ptU24, affEval_indVec_nodup w c _ (by simp [u2, u4, Fin.ext_iff])]; simp [add_assoc]
  have h34_eq : affEval w c (ptU34 m) = w (u3 m) + w (u4 m) + c := by
    rw [ptU34, affEval_indVec_nodup w c _ (by simp [u3, u4, Fin.ext_iff])]; simp [add_assoc]
  have h23_eq : affEval w c (ptU23 m) = w (u2 m) + w (u3 m) + c := by
    rw [ptU23, affEval_indVec_nodup w c _ (by simp [u2, u3, Fin.ext_iff])]; simp [add_assoc]
  have h4_r := hX (ptU4 m) (Or.inl rfl)
  have h12_r := hX (ptU12 m) (Or.inr (Or.inl rfl))
  have h13_r := hX (ptU13 m) (Or.inr (Or.inr (Or.inl rfl)))
  have h24_r := hX (ptU24 m) (Or.inr (Or.inr (Or.inr (Or.inl rfl))))
  have h34_r := hX (ptU34 m) (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl rfl)))))
  have h23_r := hX (ptU23 m) (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl rfl))))))
  have hid := level0_affEval_identity m w c
  have hwu4c : w (u4 m) + c = 0 := by linarith
  have hwu2 : w (u2 m) = 1 := by linarith
  have hwu3 : w (u3 m) = 1 := by linarith
  have hwu1c : w (u1 m) + c = 0 := by linarith
  have hwu1_ge : 1 ≤ w (u1 m) := by linarith
  have hwu4_ge : 1 ≤ w (u4 m) := by linarith
  -- Step 2 & Step 3: `(-1)^(k+1) * w(x_k) ≥ 2^(k+1)` and `(-1)^(k+1) * w(z_k) ≥ 2^(k+1)` for all `k : Fin m`!
  have hind : ∀ (k : ℕ) (hk : k < m),
      (2 : ℤ) ^ (k + 1) ≤ (-1 : ℤ) ^ (k + 1) * w (xVar m ⟨k, hk⟩) ∧
      (2 : ℤ) ^ (k + 1) ≤ (-1 : ℤ) ^ (k + 1) * w (zVar m ⟨k, hk⟩) := by
    intro k
    induction k with
    | zero =>
      intro hk
      have hX0 := hX (ptLvlX m ⟨0, hk⟩) (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr ⟨⟨0, hk⟩, Or.inl rfl⟩))))))
      have hZ0 := hX (ptLvlZ m ⟨0, hk⟩) (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr ⟨⟨0, hk⟩, Or.inr rfl⟩))))))
      have hndX : [u1 m, u2 m, u3 m, u4 m, xVar m ⟨0, hk⟩].Nodup := by
        simp [u1, u2, u3, u4, xVar, Fin.ext_iff]
      have hndZ : [u1 m, u2 m, u3 m, u4 m, zVar m ⟨0, hk⟩].Nodup := by
        simp [u1, u2, u3, u4, zVar, Fin.ext_iff]
      have heX : affEval w c (ptLvlX m ⟨0, hk⟩) =
          w (u1 m) + w (u2 m) + w (u3 m) + w (u4 m) + w (xVar m ⟨0, hk⟩) + c := by
        simp only [ptLvlX, ↓reduceDIte]; rw [affEval_indVec_nodup w c _ hndX]; simp [add_assoc]
      have heZ : affEval w c (ptLvlZ m ⟨0, hk⟩) =
          w (u1 m) + w (u2 m) + w (u3 m) + w (u4 m) + w (zVar m ⟨0, hk⟩) + c := by
        simp only [ptLvlZ, ↓reduceDIte]; rw [affEval_indVec_nodup w c _ hndZ]; simp [add_assoc]
      rw [heX] at hX0; rw [heZ] at hZ0
      norm_num
      constructor <;> linarith
    | succ r ih =>
      intro hk
      rcases ih (by omega) with ⟨ihX, ihZ⟩
      have hXr := hX (ptLvlX m ⟨r + 1, hk⟩)
        (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr ⟨⟨r + 1, hk⟩, Or.inl rfl⟩))))))
      have hZr := hX (ptLvlZ m ⟨r + 1, hk⟩)
        (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr ⟨⟨r + 1, hk⟩, Or.inr rfl⟩))))))
      by_cases hrp : r % 2 = 0
      · have hpow_r : (-1 : ℤ) ^ (r + 1) = -1 := by
          have ⟨q, hq⟩ : ∃ q, r = 2 * q := ⟨r / 2, by omega⟩
          rw [hq, pow_succ, pow_mul]; norm_num
        have hpow_r1 : (-1 : ℤ) ^ (r + 1 + 1) = 1 := by
          have ⟨q, hq⟩ : ∃ q, r = 2 * q := ⟨r / 2, by omega⟩
          rw [hq, show 2 * q + 1 + 1 = 2 * (q + 1) by omega, pow_mul]; norm_num
        rw [hpow_r] at ihX ihZ
        have hndX : [u4 m, xVar m ⟨r, by omega⟩, zVar m ⟨r, by omega⟩, xVar m ⟨r + 1, hk⟩].Nodup := by
          simp only [List.nodup_cons, List.mem_cons, List.not_mem_nil, or_false, not_or, List.nodup_nil,
            not_false_eq_true, and_true, Fin.ext_iff, u4, xVar, zVar]
          refine ⟨⟨by omega, by omega, by omega⟩, ⟨by omega, by omega⟩, by omega⟩
        have hndZ : [u4 m, xVar m ⟨r, by omega⟩, zVar m ⟨r, by omega⟩, zVar m ⟨r + 1, hk⟩].Nodup := by
          simp only [List.nodup_cons, List.mem_cons, List.not_mem_nil, or_false, not_or, List.nodup_nil,
            not_false_eq_true, and_true, Fin.ext_iff, u4, xVar, zVar]
          refine ⟨⟨by omega, by omega, by omega⟩, ⟨by omega, by omega⟩, by omega⟩
        have heX : affEval w c (ptLvlX m ⟨r + 1, hk⟩) =
            w (u4 m) + w (xVar m ⟨r, by omega⟩) + w (zVar m ⟨r, by omega⟩) + w (xVar m ⟨r + 1, hk⟩) + c := by
          simp only [ptLvlX, Nat.succ_ne_zero, ↓reduceDIte, Nat.add_sub_cancel, hrp, ↓reduceIte]
          rw [affEval_indVec_nodup w c _ hndX]; simp [add_assoc]
        have heZ : affEval w c (ptLvlZ m ⟨r + 1, hk⟩) =
            w (u4 m) + w (xVar m ⟨r, by omega⟩) + w (zVar m ⟨r, by omega⟩) + w (zVar m ⟨r + 1, hk⟩) + c := by
          simp only [ptLvlZ, Nat.succ_ne_zero, ↓reduceDIte, Nat.add_sub_cancel, hrp, ↓reduceIte]
          rw [affEval_indVec_nodup w c _ hndZ]; simp [add_assoc]
        rw [heX] at hXr; rw [heZ] at hZr
        rw [hpow_r1, one_mul, one_mul, show (2 : ℤ) ^ (r + 1 + 1) = (2 : ℤ) ^ (r + 1) + (2 : ℤ) ^ (r + 1) by ring]
        constructor <;> linarith
      · have hpow_r : (-1 : ℤ) ^ (r + 1) = 1 := by
          have ⟨q, hq⟩ : ∃ q, r = 2 * q + 1 := ⟨r / 2, by omega⟩
          rw [hq, show 2 * q + 1 + 1 = 2 * (q + 1) by omega, pow_mul]; norm_num
        have hpow_r1 : (-1 : ℤ) ^ (r + 1 + 1) = -1 := by
          have ⟨q, hq⟩ : ∃ q, r = 2 * q + 1 := ⟨r / 2, by omega⟩
          rw [hq, show 2 * q + 1 + 1 + 1 = 2 * (q + 1) + 1 by omega, pow_succ, pow_mul]; norm_num
        rw [hpow_r] at ihX ihZ
        have hndX : [u2 m, u4 m, xVar m ⟨r, by omega⟩, zVar m ⟨r, by omega⟩, xVar m ⟨r + 1, hk⟩].Nodup := by
          simp only [List.nodup_cons, List.mem_cons, List.not_mem_nil, or_false, not_or, List.nodup_nil,
            not_false_eq_true, and_true, Fin.ext_iff, u2, u4, xVar, zVar]
          refine ⟨⟨by omega, by omega, by omega, by omega⟩, ⟨by omega, by omega, by omega⟩,
            ⟨by omega, by omega⟩, by omega⟩
        have hndZ : [u2 m, u4 m, xVar m ⟨r, by omega⟩, zVar m ⟨r, by omega⟩, zVar m ⟨r + 1, hk⟩].Nodup := by
          simp only [List.nodup_cons, List.mem_cons, List.not_mem_nil, or_false, not_or, List.nodup_nil,
            not_false_eq_true, and_true, Fin.ext_iff, u2, u4, xVar, zVar]
          refine ⟨⟨by omega, by omega, by omega, by omega⟩, ⟨by omega, by omega, by omega⟩,
            ⟨by omega, by omega⟩, by omega⟩
        have heX : affEval w c (ptLvlX m ⟨r + 1, hk⟩) =
            w (u2 m) + w (u4 m) + w (xVar m ⟨r, by omega⟩) + w (zVar m ⟨r, by omega⟩) + w (xVar m ⟨r + 1, hk⟩) + c := by
          simp only [ptLvlX, Nat.succ_ne_zero, ↓reduceDIte, Nat.add_sub_cancel, hrp, ↓reduceIte]
          rw [affEval_indVec_nodup w c _ hndX]; simp [add_assoc]
        have heZ : affEval w c (ptLvlZ m ⟨r + 1, hk⟩) =
            w (u2 m) + w (u4 m) + w (xVar m ⟨r, by omega⟩) + w (zVar m ⟨r, by omega⟩) + w (zVar m ⟨r + 1, hk⟩) + c := by
          simp only [ptLvlZ, Nat.succ_ne_zero, ↓reduceDIte, Nat.add_sub_cancel, hrp, ↓reduceIte]
          rw [affEval_indVec_nodup w c _ hndZ]; simp [add_assoc]
        rw [heX] at hXr; rw [heZ] at hZr
        rw [hpow_r1, show (2 : ℤ) ^ (r + 1 + 1) = (2 : ℤ) ^ (r + 1) + (2 : ℤ) ^ (r + 1) by ring]
        constructor <;> linarith
  -- Step 4: Sum `(w i).natAbs` over all `4 + 2m` coordinates!
  have hsum_split : l1Norm w =
      (w (u1 m)).natAbs + (w (u2 m)).natAbs + (w (u3 m)).natAbs + (w (u4 m)).natAbs +
      ∑ k : Fin m, ((w (xVar m k)).natAbs + (w (zVar m k)).natAbs) := by
    unfold l1Norm
    let e : Fin (4 + 2 * m) ≃ Fin 4 ⊕ (Fin m × Bool) :=
      { toFun := fun i =>
          if h : i.1 < 4 then Sum.inl ⟨i.1, h⟩
          else Sum.inr (⟨(i.1 - 4) / 2, by omega⟩, decide ((i.1 - 4) % 2 = 1))
        invFun := fun s =>
          match s with
          | Sum.inl j => ⟨j.1, by omega⟩
          | Sum.inr (k, false) => xVar m k
          | Sum.inr (k, true) => zVar m k
        left_inv := fun i => by
          by_cases h : i.1 < 4
          · simp [h]
          · simp only [h, ↓reduceDIte]
            by_cases hp : (i.1 - 4) % 2 = 1
            · simp [hp]; exact Fin.ext (by dsimp [zVar]; omega)
            · simp [hp]; exact Fin.ext (by dsimp [xVar]; omega)
        right_inv := fun s => by
          rcases s with j | ⟨k, b⟩
          · simp [j.2]
          · cases b
            · have h1 : ¬ ((xVar m k).1 < 4) := by dsimp [xVar]; omega
              have h2 : ((xVar m k).1 - 4) / 2 = k.1 := by dsimp [xVar]; omega
              have h3 : ((xVar m k).1 - 4) % 2 ≠ 1 := by dsimp [xVar]; omega
              simp [h1, h2, h3]
            · have h1 : ¬ ((zVar m k).1 < 4) := by dsimp [zVar]; omega
              have h2 : ((zVar m k).1 - 4) / 2 = k.1 := by dsimp [zVar]; omega
              have h3 : ((zVar m k).1 - 4) % 2 = 1 := by dsimp [zVar]; omega
              simp [h1, h2, h3] }
    rw [← Equiv.sum_comp e.symm]
    rw [Fintype.sum_sum_type, Fintype.sum_prod_type]
    simp only [Fin.sum_univ_four, Fintype.sum_bool, e, Equiv.coe_fn_symm_mk]
    have hu_eq : (w ⟨(0 : Fin 4).1, by omega⟩).natAbs + (w ⟨(1 : Fin 4).1, by omega⟩).natAbs +
        (w ⟨(2 : Fin 4).1, by omega⟩).natAbs + (w ⟨(3 : Fin 4).1, by omega⟩).natAbs =
        (w (u1 m)).natAbs + (w (u2 m)).natAbs + (w (u3 m)).natAbs + (w (u4 m)).natAbs := rfl
    rw [hu_eq]
    congr 1
    refine Finset.sum_congr rfl fun k _ => Nat.add_comm _ _
  have hgeom_all : ∀ q : ℕ, ∑ k : Fin q, (2 ^ (k.1 + 1) + 2 ^ (k.1 + 1)) = 2 ^ (q + 2) - 4 := by
    intro q
    induction q with
    | zero => simp
    | succ q' ihq' =>
      rw [Fin.sum_univ_castSucc]
      simp only [Fin.val_castSucc, Fin.val_last]
      rw [ihq']
      have hge4 : 4 ≤ 2 ^ (q' + 2) := by
        calc 4 = 2 ^ 2 := by norm_num
          _ ≤ 2 ^ (q' + 2) := Nat.pow_le_pow_right (by decide) (by omega)
      have hpow : 2 ^ (q' + 1 + 2) = 2 ^ (q' + 2) + (2 ^ (q' + 1) + 2 ^ (q' + 1)) := by ring
      rw [← Nat.sub_add_comm hge4, ← hpow]
  have hgeom := hgeom_all m
  have habs_ge : ∀ k : Fin m,
      2 ^ (k.1 + 1) ≤ (w (xVar m k)).natAbs ∧ 2 ^ (k.1 + 1) ≤ (w (zVar m k)).natAbs := by
    intro k
    rcases hind k.1 k.2 with ⟨hx, hz⟩
    rw [Fin.eta] at hx hz
    have hpow_nat : (2 ^ (k.1 + 1) : ℤ) = ((2 ^ (k.1 + 1) : ℕ) : ℤ) := by norm_cast
    have hsign : (-1 : ℤ) ^ (k.1 + 1) = 1 ∨ (-1 : ℤ) ^ (k.1 + 1) = -1 := by
      rcases Nat.even_or_odd (k.1 + 1) with ⟨q, hq⟩ | ⟨q, hq⟩
      · left; rw [hq, show q + q = 2 * q by omega, pow_mul]; norm_num
      · right; rw [hq, pow_succ, pow_mul]; norm_num
    rcases hsign with hs | hs <;> rw [hs] at hx hz <;> constructor <;> omega
  have hge4 : 4 ≤ 2 ^ (m + 2) := by
    calc 4 = 2 ^ 2 := by norm_num
      _ ≤ 2 ^ (m + 2) := Nat.pow_le_pow_right (by decide) (by omega)
  have hsum_tail : 2 ^ (m + 2) - 4 ≤ ∑ k : Fin m, ((w (xVar m k)).natAbs + (w (zVar m k)).natAbs) := by
    rw [← hgeom]
    exact Finset.sum_le_sum fun k _ => Nat.add_le_add (habs_ge k).1 (habs_ge k).2
  rw [hsum_split]
  have h1 : 1 ≤ (w (u1 m)).natAbs := by omega
  have h2 : 1 ≤ (w (u2 m)).natAbs := by omega
  have h3 : 1 ≤ (w (u3 m)).natAbs := by omega
  have h4 : 1 ≤ (w (u4 m)).natAbs := by omega
  omega

end Lemma4

/-! ## Section 6: Lemma 5, Theorem 1 (`|ψ| ≥ 2^m` / `2^{(N-8)/4}`), and Corollary 1 (`¬ HasPLP BA2`) -/

section Lemma5AndTheorem1

/-- A possibly-empty subcube of `{0, 1}^n`: either empty or specified by fixing coordinates via `C : Fin n → Option Bool`. -/
def IsSubcube {n : ℕ} (S : Set (Fin n → Bool)) : Prop :=
  S = ∅ ∨ ∃ C : Fin n → Option Bool, S = {y | ∀ i b, C i = some b → y i = b}

private lemma isSubcube_empty {n : ℕ} : IsSubcube (∅ : Set (Fin n → Bool)) := Or.inl rfl

private lemma isSubcube_univ {n : ℕ} : IsSubcube (Set.univ : Set (Fin n → Bool)) :=
  Or.inr ⟨fun _ => none, by ext y; simp⟩

private lemma isSubcube_inter {n : ℕ} {S₁ S₂ : Set (Fin n → Bool)}
    (h₁ : IsSubcube S₁) (h₂ : IsSubcube S₂) : IsSubcube (S₁ ∩ S₂) := by
  rcases h₁ with rfl | ⟨C₁, rfl⟩
  · exact Or.inl (Set.empty_inter _)
  rcases h₂ with rfl | ⟨C₂, rfl⟩
  · exact Or.inl (Set.inter_empty _)
  by_cases hconf : ∃ i b₁ b₂, C₁ i = some b₁ ∧ C₂ i = some b₂ ∧ b₁ ≠ b₂
  · left
    ext y
    simp only [Set.mem_inter_iff, Set.mem_ofPred_eq, Set.mem_empty_iff_false, iff_false]
    rintro ⟨hy₁, hy₂⟩
    rcases hconf with ⟨i, b₁, b₂, h1, h2, hne⟩
    exact hne ((hy₁ i b₁ h1).symm.trans (hy₂ i b₂ h2))
  · push Not at hconf
    right
    refine ⟨fun i => match C₁ i with | some b => some b | none => C₂ i, ?_⟩
    ext y
    simp only [Set.mem_inter_iff, Set.mem_ofPred_eq]
    constructor
    · rintro ⟨hy₁, hy₂⟩ i b hC
      cases hC1 : C₁ i with
      | some b₁ =>
        rw [hC1] at hC; cases hC; exact hy₁ i b hC1
      | none =>
        rw [hC1] at hC; exact hy₂ i b hC
    · intro hy
      refine ⟨fun i b h1 => hy i b (by simp [h1]), fun i b h2 => ?_⟩
      cases hC1 : C₁ i with
      | none => exact hy i b (by simp [hC1, h2])
      | some b₁ =>
        have hEq : b₁ = b := hconf i b₁ b hC1 h2
        subst hEq
        exact hy i b₁ (by simp [hC1])

private lemma isSubcube_forall_le {n : ℕ} (T : ℕ) (P : ℕ → Set (Fin n → Bool))
    (hP : ∀ t ≤ T, IsSubcube (P t)) :
    IsSubcube {y | ∀ t ≤ T, y ∈ P t} := by
  induction T with
  | zero =>
    have heq : {y : Fin n → Bool | ∀ t ≤ 0, y ∈ P t} = P 0 := by
      ext y; simp only [Set.mem_ofPred_eq, Nat.le_zero, forall_eq]
    rw [heq]; exact hP 0 le_rfl
  | succ T ih =>
    have heq : {y : Fin n → Bool | ∀ t ≤ T + 1, y ∈ P t} =
        {y | ∀ t ≤ T, y ∈ P t} ∩ P (T + 1) := by
      ext y; simp only [Set.mem_ofPred_eq, Set.mem_inter_iff]
      constructor
      · intro h; exact ⟨fun t ht => h t (by omega), h (T + 1) le_rfl⟩
      · rintro ⟨h1, h2⟩ t ht
        by_cases hteq : t = T + 1
        · subst hteq; exact h2
        · exact h1 t (by omega)
    rw [heq]
    exact isSubcube_inter (ih (fun t ht => hP t (by omega))) (hP (T + 1) le_rfl)

private lemma isSubcube_of_single_coord {n : ℕ} (j : Fin n) (S : Set (Fin n → Bool))
    (hdep : ∀ y y' : Fin n → Bool, y j = y' j → (y ∈ S ↔ y' ∈ S)) :
    IsSubcube S := by
  let y0 : Fin n → Bool := fun _ => false
  let y1 : Fin n → Bool := fun _ => true
  by_cases h0 : y0 ∈ S <;> by_cases h1 : y1 ∈ S
  · right; refine ⟨fun _ => none, ?_⟩
    ext y; simp only [Set.mem_ofPred_eq, reduceCtorEq, IsEmpty.forall_iff, implies_true, iff_true]
    cases hy : y j
    · exact (hdep y y0 hy).mpr h0
    · exact (hdep y y1 hy).mpr h1
  · right; refine ⟨fun i => if i = j then some false else none, ?_⟩
    ext y; simp only [Set.mem_ofPred_eq]
    constructor
    · intro hy i b hC
      by_cases hij : i = j
      · subst hij; simp at hC; subst hC
        cases hyj : y i
        · rfl
        · exact absurd ((hdep y y1 hyj).mp hy) h1
      · simp [hij] at hC
    · intro h
      have hyj : y j = false := h j false (by simp)
      exact (hdep y y0 hyj).mpr h0
  · right; refine ⟨fun i => if i = j then some true else none, ?_⟩
    ext y; simp only [Set.mem_ofPred_eq]
    constructor
    · intro hy i b hC
      by_cases hij : i = j
      · subst hij; simp at hC; subst hC
        cases hyj : y i
        · exact absurd ((hdep y y0 hyj).mp hy) h0
        · rfl
      · simp [hij] at hC
    · intro h
      have hyj : y j = true := h j true (by simp)
      exact (hdep y y1 hyj).mpr h1
  · left; ext y
    simp only [Set.mem_empty_iff_false, iff_false]
    intro hy
    cases hyj : y j
    · exact h0 ((hdep y y0 hyj).mp hy)
    · exact h1 ((hdep y y1 hyj).mp hy)

private lemma isSubcube_of_l1_le_one {n : ℕ} (v : Fin n → ℤ) (c : ℤ) (hv : l1Norm v ≤ 1)
    (Q : ℤ → Prop) :
    IsSubcube {y : Fin n → Bool | Q (affEval v c y)} := by
  by_cases hall0 : ∀ i : Fin n, v i = 0
  · have hconst : ∀ y : Fin n → Bool, affEval v c y = c := fun y => by
      unfold affEval
      have : ∑ i : Fin n, v i * bitInt (y i) = 0 :=
        Finset.sum_eq_zero fun i _ => by rw [hall0 i, zero_mul]
      rw [this, zero_add]
    by_cases hQc : Q c
    · right; refine ⟨fun _ => none, ?_⟩; ext y; simp [hconst y, hQc]
    · left; ext y; simp [hconst y, hQc]
  · push Not at hall0
    rcases hall0 with ⟨j, hjne⟩
    have hother : ∀ i : Fin n, i ≠ j → v i = 0 := by
      intro i hij
      have hge1 : 1 ≤ (v j).natAbs := Int.natAbs_pos.mpr hjne
      have hpair : (v j).natAbs + (v i).natAbs ≤ l1Norm v := by
        unfold l1Norm
        have hsub : ({j, i} : Finset (Fin n)) ⊆ Finset.univ := Finset.subset_univ _
        have hle := Finset.sum_le_sum_of_subset (f := fun k => (v k).natAbs) hsub
        rw [Finset.sum_pair (Ne.symm hij)] at hle
        exact hle
      have hi0 : (v i).natAbs = 0 := by omega
      exact Int.natAbs_eq_zero.mp hi0
    apply isSubcube_of_single_coord j
    intro y y' hyj
    have heq : affEval v c y = affEval v c y' := by
      unfold affEval; congr 1
      refine Finset.sum_congr rfl fun i _ => ?_
      by_cases hij : i = j
      · subst hij; rw [hyj]
      · rw [hother i hij, zero_mul, zero_mul]
    simp [heq]

private lemma affEval_range_le_one_imp_l1_le_one {n : ℕ} (v : Fin n → ℤ) (c : ℤ)
    (h : ∀ y : Fin n → Bool, 0 ≤ affEval v c y ∧ affEval v c y ≤ 1) :
    l1Norm v ≤ 1 := by
  let yMax : Fin n → Bool := fun i => decide (0 < v i)
  let yMin : Fin n → Bool := fun i => decide (v i < 0)
  have hdiff : affEval v c yMax - affEval v c yMin = (l1Norm v : ℤ) := by
    unfold affEval l1Norm
    rw [Nat.cast_sum]
    have hsub : ((∑ i : Fin n, v i * bitInt (yMax i)) + c) -
        ((∑ i : Fin n, v i * bitInt (yMin i)) + c) =
        ∑ i : Fin n, (v i * bitInt (yMax i) - v i * bitInt (yMin i)) := by
      rw [Finset.sum_sub_distrib]; ring
    rw [hsub]
    refine Finset.sum_congr rfl fun i _ => ?_
    dsimp [yMax, yMin, bitInt]
    by_cases hp : 0 < v i
    · have hn : ¬ (v i < 0) := by omega
      simp only [hp, hn, decide_true, decide_false, Bool.false_eq_true, ↓reduceIte, mul_one, mul_zero,
        sub_zero, Int.natCast_natAbs, abs_of_pos]
    · by_cases hn : v i < 0
      · simp only [hp, hn, decide_true, decide_false, Bool.false_eq_true, ↓reduceIte, mul_one, mul_zero,
          zero_sub, Int.natCast_natAbs, abs_of_neg]
      · have h0 : v i = 0 := by omega
        simp [h0]
  have h1 := h yMax
  have h2 := h yMin
  omega

private lemma avoid_subcube_exists_coord {n : ℕ} {D : Set (Fin n → Bool)}
    (hD : IsSubcube D) {p : Fin n → Bool} (hp : p ∉ D) :
    ∃ S : Finset (Fin n), S.card ≤ 1 ∧ ∀ y : Fin n → Bool, (∀ i ∈ S, y i = p i) → y ∉ D := by
  rcases hD with rfl | ⟨C, rfl⟩
  · exact ⟨∅, by simp, fun y _ hy => hy⟩
  · simp only [Set.mem_ofPred_eq, not_forall] at hp
    rcases hp with ⟨i, b, hCi, hpne⟩
    refine ⟨{i}, by simp, fun y hy hmem => ?_⟩
    exact hpne ((hy i (Finset.mem_singleton_self i)).symm.trans (hmem i b hCi))

private lemma card_fix_finset_eq {n : ℕ} (p : Fin n → Bool) (S : Finset (Fin n)) :
    (Finset.univ.filter (fun y : Fin n → Bool => ∀ i ∈ S, y i = p i)).card = 2 ^ (n - S.card) := by
  let e : {y : Fin n → Bool // ∀ i ∈ S, y i = p i} ≃ ({i : Fin n // i ∉ S} → Bool) :=
    { toFun := fun y j => y.1 j.1
      invFun := fun f => ⟨fun i => if hi : i ∈ S then p i else f ⟨i, hi⟩,
        fun i hi => by simp [hi]⟩
      left_inv := fun ⟨y, hy⟩ => Subtype.ext (funext fun i => by
        by_cases hi : i ∈ S
        · simp [hi, hy i hi]
        · simp [hi])
      right_inv := fun f => funext fun ⟨i, hi⟩ => by simp [hi] }
  have hcard1 : (Finset.univ.filter (fun y : Fin n → Bool => ∀ i ∈ S, y i = p i)).card =
      Fintype.card {y : Fin n → Bool // ∀ i ∈ S, y i = p i} := (Fintype.card_subtype _).symm
  rw [hcard1, Fintype.card_congr e, Fintype.card_fun, Fintype.card_bool]
  have hcomp : Fintype.card {i : Fin n // i ∉ S} = n - S.card := by
    rw [Fintype.card_subtype_compl, Fintype.card_fin, Fintype.card_coe]
  rw [hcomp]

private lemma no_proper_subcube_contains_Xm {m : ℕ} (hm : 1 ≤ m) {D : Set (Fin (4 + 2 * m) → Bool)}
    (hD : IsSubcube D) (hsub : Xm m ⊆ D) : D = Set.univ := by
  rcases hD with rfl | ⟨C, rfl⟩
  · exact absurd (hsub (Or.inl rfl)) (Set.notMem_empty _)
  · ext y
    simp only [Set.mem_ofPred_eq, Set.mem_univ, iff_true]
    intro i b hCi
    rcases (lemma2_witnesses m hm).2.2 i with ⟨⟨pF, hpFX, hpF⟩, ⟨pT, hpTX, hpT⟩⟩
    cases b
    · exact absurd ((hsub hpTX i false hCi).symm.trans hpT) (by decide)
    · exact absurd ((hsub hpFX i true hCi).symm.trans hpF) (by decide)

-- Negating every step of a pure-literal walk applies `BA2.swap` to its `BA2` evaluation!
private def pureSwap {d : ℕ} (W : PureProg d) : PureProg d :=
  W.map (fun s => ⟨s.idx, s.kind.neg⟩)

private lemma pureSwap_length {d : ℕ} (W : PureProg d) : (pureSwap W).length = W.length := by
  simp [pureSwap]

private lemma pureSwap_eval {d : ℕ} (W : PureProg d) (z : Fin d → Bool) :
    (pureToProg (pureSwap W)).eval z = BA2.swap ((pureToProg W).eval z) := by
  induction W with
  | nil => rfl
  | cons s rest ih =>
    change (pureToProg (⟨s.idx, s.kind.neg⟩ :: pureSwap rest)).eval z = _
    simp only [pureToProg_cons, MProgram.eval_cons, PureStep.toInstr,
      LitKind.evalBA2_neg, ih, map_mul]

-- Swapping the left and right `n`-bit halves of a `2n`-input pure-literal walk!
private def swapHalfIdx {n : ℕ} (i : Fin (2 * n)) : Fin (2 * n) :=
  if h : i.1 < n then ⟨n + i.1, by omega⟩ else ⟨i.1 - n, by omega⟩

private def pureSwapHalves {n : ℕ} (W : PureProg (2 * n)) : PureProg (2 * n) :=
  W.map (fun s => ⟨swapHalfIdx s.idx, s.kind⟩)

private lemma pureSwapHalves_length {n : ℕ} (W : PureProg (2 * n)) :
    (pureSwapHalves W).length = W.length := by
  simp [pureSwapHalves]

private lemma pureSwapHalves_eval {n : ℕ} (W : PureProg (2 * n)) (x y : Fin n → Bool) :
    (pureToProg (pureSwapHalves W)).eval (pairBits x y) = (pureToProg W).eval (pairBits y x) := by
  induction W with
  | nil => rfl
  | cons s rest ih =>
    change (pureToProg (⟨swapHalfIdx s.idx, s.kind⟩ :: pureSwapHalves rest)).eval (pairBits x y) = _
    simp only [pureToProg_cons, MProgram.eval_cons, PureStep.toInstr, ih]
    congr 2
    unfold swapHalfIdx pairBits
    by_cases h : s.idx.1 < n
    · have hnot : ¬ (n + s.idx.1 < n) := by omega
      have hsub : n + s.idx.1 - n = s.idx.1 := by omega
      simp [h, hnot, hsub]
    · have hlt : s.idx.1 - n < n := by omega
      simp [h, hlt]

private lemma l1Norm_rightHalf_le {n : ℕ} (w : Fin (2 * n) → ℤ) :
    l1Norm (fun j : Fin n => w ⟨n + j.1, by omega⟩) ≤ l1Norm w := by
  unfold l1Norm
  let emb : Fin n ↪ Fin (2 * n) := ⟨fun j => ⟨n + j.1, by omega⟩, fun a b h => Fin.ext (by
    have := congrArg Fin.val h; dsimp at this; omega)⟩
  have hmap : ∑ j : Fin n, (w ⟨n + j.1, by omega⟩).natAbs =
      ∑ i ∈ Finset.univ.map emb, (w i).natAbs := by
    rw [Finset.sum_map]; rfl
  rw [hmap]
  exact Finset.sum_le_sum_of_subset (Finset.subset_univ _)

private lemma prefixSum_pairBits_split {n : ℕ} (W : PureProg (2 * n)) (t : ℕ) (x y : Fin n → Bool) :
    prefixSum W t (pairBits x y) =
      affEval (fun j : Fin n => prefixWeight W t ⟨n + j.1, by omega⟩)
        ((∑ i : Fin n, prefixWeight W t ⟨i.1, by omega⟩ * bitInt (x i)) + prefixConst W t) y := by
  rw [prefixSum_eq_affEval]
  unfold affEval
  let e : Fin (2 * n) ≃ Fin n ⊕ Fin n :=
    { toFun := fun i => if h : i.1 < n then Sum.inl ⟨i.1, h⟩ else Sum.inr ⟨i.1 - n, by omega⟩
      invFun := fun s => match s with
        | Sum.inl i => ⟨i.1, by omega⟩
        | Sum.inr j => ⟨n + j.1, by omega⟩
      left_inv := fun i => by
        by_cases h : i.1 < n
        · simp [h]
        · simp [h]; exact Fin.ext (by dsimp; omega)
      right_inv := fun s => by
        rcases s with i | j
        · simp [i.2]
        · have hnot : ¬ (n + j.1 < n) := by omega
          simp [hnot] }
  rw [← Equiv.sum_comp e.symm, Fintype.sum_sum_type]
  have hL : ∀ i : Fin n, pairBits x y (e.symm (Sum.inl i)) = x i := fun i => by
    simp [e, pairBits, i.2]
  have hR : ∀ j : Fin n, pairBits x y (e.symm (Sum.inr j)) = y j := fun j => by
    have hnot : ¬ (n + j.1 < n) := by omega
    simp [e, pairBits, hnot]
  have hsumL : (∑ i : Fin n, prefixWeight W t (e.symm (Sum.inl i)) * bitInt (pairBits x y (e.symm (Sum.inl i)))) =
      ∑ i : Fin n, prefixWeight W t ⟨i.1, by omega⟩ * bitInt (x i) :=
    Finset.sum_congr rfl fun i _ => by rw [hL i]; rfl
  have hsumR : (∑ j : Fin n, prefixWeight W t (e.symm (Sum.inr j)) * bitInt (pairBits x y (e.symm (Sum.inr j)))) =
      ∑ j : Fin n, prefixWeight W t ⟨n + j.1, by omega⟩ * bitInt (y j) :=
    Finset.sum_congr rfl fun j _ => by rw [hR j]; rfl
  rw [hsumL, hsumR]; ring

/-- **Theorem 1 / Lemma 5 (`COUNTEREXAMPLE.md`, Exponential Lower Bound for `BA_2`-Programs):**
For every `m ≥ 4`, `N = 4m + 8`, EVERY `N`-input `BA_2`-program `ψ` recognizing `M_m = L_m × L_m`
(over **any** accepting set `F ⊆ BA_2`) has length `ψ.length ≥ 2^m`. -/
theorem theorem1_ba2_exp_lower_bound (m : ℕ) (hm4 : 4 ≤ m)
    (ψ : MProgram BA2 Bool (2 * (4 + 2 * m))) (F : Set BA2)
    (hrec : Recognizes ψ F (Mm m (by omega))) :
    2 ^ m ≤ ψ.length := by
  have hm : 1 ≤ m := by omega
  let n := 4 + 2 * m
  -- Convert `ψ` to pure-literal form `W₀` of length `T ≤ 4 * ψ.length`
  have hL1 := lemma1_pure_literal_normal_form ψ
  let W₀ := toPureProg ψ
  have hW0_len : W₀.length ≤ 4 * ψ.length := hL1.1
  have hW0_rec : Recognizes (pureToProg W₀) F (Mm m hm) := fun z => by
    rw [hL1.2.1 z]; exact hrec z
  -- Reduce to WLOG: `W = s₁ :: rest` with `W.length ≤ 4 * ψ.length`, `s₁.idx.1 < n`, `s₁.kind ∈ {posVar, posNot}`,
  -- recognizing `Mm m hm` over some accepting set `F₁`!
  suffices hmain : ∀ (W : PureProg (2 * n)) (F₁ : Set BA2),
      W.length ≤ 4 * ψ.length →
      Recognizes (pureToProg W) F₁ (Mm m hm) →
      (∃ s₁ rest, W = s₁ :: rest ∧ s₁.idx.1 < n ∧ (s₁.kind = .posVar ∨ s₁.kind = .posNot)) →
      2 ^ m ≤ ψ.length by
    -- Show `W₀` is non-empty (since `(ptU4, ptU4) ∈ M_m` and `(ptU4, yStar) ∉ M_m`).
    cases hW0 : W₀ with
    | nil =>
      have h1 : BA2.one ∈ F := by
        have h := (hW0_rec (pairBits (ptU4 m) (ptU4 m))).mpr (by
          exact ⟨by rw [leftHalf_pairBits]; exact (lemma2_witnesses m hm).1 _ (Or.inl rfl),
                 by rw [rightHalf_pairBits]; exact (lemma2_witnesses m hm).1 _ (Or.inl rfl)⟩)
        rw [hW0] at h
        exact h
      have h2 : BA2.one ∉ F := by
        intro hmem
        have h : leftHalf (pairBits (ptU4 m) (yStar m)) ∈ Lm m hm ∧
            rightHalf (pairBits (ptU4 m) (yStar m)) ∈ Lm m hm :=
          (hW0_rec (pairBits (ptU4 m) (yStar m))).mp (by rw [hW0]; exact hmem)
        rw [rightHalf_pairBits] at h
        exact (lemma2_witnesses m hm).2.1.1 h.2
      exact absurd h1 h2
    | cons s₁ rest =>
      -- First put step 1 into left half (`idx < n`) using `pureSwapHalves` if needed
      have hW_left : ∃ W₁ : PureProg (2 * n),
          W₁.length ≤ 4 * ψ.length ∧
          Recognizes (pureToProg W₁) F (Mm m hm) ∧
          ∃ s' rest', W₁ = s' :: rest' ∧ s'.idx.1 < n := by
        by_cases hs1 : s₁.idx.1 < n
        · exact ⟨s₁ :: rest, by rwa [← hW0], by rwa [← hW0], s₁, rest, rfl, hs1⟩
        · refine ⟨pureSwapHalves (s₁ :: rest), by rw [pureSwapHalves_length, ← hW0]; exact hW0_len, ?_,
            ⟨swapHalfIdx s₁.idx, s₁.kind⟩, pureSwapHalves rest, rfl, by
              have hlt := s₁.idx.2
              dsimp [swapHalfIdx]; simp [hs1]; omega⟩
          intro z
          have hz_eq : z = pairBits (leftHalf z) (rightHalf z) := by
            funext i; unfold pairBits leftHalf rightHalf
            by_cases hi : i.1 < n
            · simp [hi]
            · simp [hi]; congr 1; exact Fin.ext (by dsimp; omega)
          rw [hz_eq, pureSwapHalves_eval, ← hW0]
          rw [hW0_rec (pairBits (rightHalf z) (leftHalf z))]
          change leftHalf (pairBits (rightHalf z) (leftHalf z)) ∈ Lm m hm ∧
              rightHalf (pairBits (rightHalf z) (leftHalf z)) ∈ Lm m hm ↔
            leftHalf (pairBits (leftHalf z) (rightHalf z)) ∈ Lm m hm ∧
              rightHalf (pairBits (leftHalf z) (rightHalf z)) ∈ Lm m hm
          rw [leftHalf_pairBits, rightHalf_pairBits, leftHalf_pairBits, rightHalf_pairBits, and_comm]
      rcases hW_left with ⟨W₁, hW1_len, hW1_rec, s', rest', hW1_eq, hs'_lt⟩
      -- Next make `s'.kind ∈ {posVar, posNot}` using `pureSwap` if needed
      cases hk : s'.kind
      · exact hmain W₁ F hW1_len hW1_rec ⟨s', rest', hW1_eq, hs'_lt, Or.inl hk⟩
      · refine hmain (pureSwap W₁) (BA2.swap '' F) (by rw [pureSwap_length]; exact hW1_len) ?_ ?_
        · intro z
          rw [pureSwap_eval]
          constructor
          · rintro ⟨y, hyF, hyEq⟩
            have hEq : (pureToProg W₁).eval z = y := by
              have := congrArg BA2.swap hyEq
              simpa [BA2.swap_invol] using this.symm
            exact (hW1_rec z).mp (hEq ▸ hyF)
          · intro hz
            exact ⟨(pureToProg W₁).eval z, (hW1_rec z).mpr hz, rfl⟩
        · exact ⟨⟨s'.idx, s'.kind.neg⟩, pureSwap rest', by simp [hW1_eq, pureSwap], hs'_lt,
            Or.inl (by simp [hk, LitKind.neg])⟩
      · exact hmain W₁ F hW1_len hW1_rec ⟨s', rest', hW1_eq, hs'_lt, Or.inr hk⟩
      · refine hmain (pureSwap W₁) (BA2.swap '' F) (by rw [pureSwap_length]; exact hW1_len) ?_ ?_
        · intro z
          rw [pureSwap_eval]
          constructor
          · rintro ⟨y, hyF, hyEq⟩
            have hEq : (pureToProg W₁).eval z = y := by
              have := congrArg BA2.swap hyEq
              simpa [BA2.swap_invol] using this.symm
            exact (hW1_rec z).mp (hEq ▸ hyF)
          · intro hz
            exact ⟨(pureToProg W₁).eval z, (hW1_rec z).mpr hz, rfl⟩
        · exact ⟨⟨s'.idx, s'.kind.neg⟩, pureSwap rest', by simp [hW1_eq, pureSwap], hs'_lt,
            Or.inr (by simp [hk, LitKind.neg])⟩
  -- Main proof under WLOG (`W = s₁ :: rest`, `s₁.idx.1 < n`, `s₁.kind ∈ {posVar, posNot}`)!
  intro W F₁ hW_len hW_rec ⟨s₁, rest, hW_eq, hs1_lt, hs1_kind⟩
  let j₁ : Fin n := ⟨s₁.idx.1, hs1_lt⟩
  let trgBit : Bool := decide (s₁.kind = .posVar)
  have hstep1_a : ∀ (x y : Fin n → Bool), x j₁ = trgBit →
      s₁.kind.evalBA2 (pairBits x y s₁.idx) = .a ∧ prefixSum W 1 (pairBits x y) = 1 := by
    intro x y hx
    have hpb : pairBits x y s₁.idx = x j₁ := by simp [pairBits, hs1_lt, j₁]
    rw [hpb, hx]
    rcases hs1_kind with hk | hk
    · simp [hk, trgBit, LitKind.evalBA2, hW_eq, prefixSum, PureStep.delta, hpb, hx, ba2Sigma]
    · simp [hk, trgBit, LitKind.evalBA2, hW_eq, prefixSum, PureStep.delta, hpb, hx, ba2Sigma]
  -- Helper: if `x j₁ = trgBit`, then `(pureToProg W).eval (pairBits x y) ∈ {.a, .ab, .zero}`!
  have heval_pos_branch : ∀ (x y : Fin n → Bool), x j₁ = trgBit →
      (pureToProg W).eval (pairBits x y) ≠ .one ∧
      (pureToProg W).eval (pairBits x y) ≠ .b ∧
      (pureToProg W).eval (pairBits x y) ≠ .ba := by
    intro x y hx
    rcases hstep1_a x y hx with ⟨ha1, hP1⟩
    have hchar := lemma1_prefix_sum_char W (pairBits x y)
    dsimp only at hchar
    have h1le : 1 ≤ W.length := by simp [hW_eq]
    refine ⟨?_, ?_, ?_⟩
    · intro h1
      have := hchar.1.mp h1 s₁ (by simp [hW_eq])
      rw [ha1] at this; cases this
    · intro hb
      have := (hchar.2.2.2.1.mp hb).2.1 1 h1le
      omega
    · intro hba
      have := (hchar.2.2.2.2.1.mp hba).2.1 1 h1le
      omega
  by_cases h0F : BA2.zero ∈ F₁
  · -- **CASE 2: `0 ∈ F₁`** (Subcube Obstruction -> Contradiction with Lemma 3!)
    let Fbar : Set BA2 := F₁ᶜ
    have h0_not_Fbar : BA2.zero ∉ Fbar := fun h => h h0F
    -- Half-cube `H = {x : Fin n → Bool | x j₁ = trgBit}` has card `2^(n - 1) > |L_m|`!
    have hH_card : (Finset.univ.filter (fun x : Fin n → Bool => x j₁ = trgBit)).card = 2 ^ (n - 1) := by
      have hEq : Finset.univ.filter (fun x : Fin n → Bool => x j₁ = trgBit) =
          Finset.univ.filter (fun x : Fin n → Bool => ∀ i ∈ ({j₁} : Finset (Fin n)), x i = (fun _ => trgBit) i) := by
        ext x; simp
      rw [hEq, card_fix_finset_eq]; simp
    have hLm_lt := (lemma3_Lm_card_bound m hm).2 hm4
    have hex_u : ∃ u : Fin n → Bool, u j₁ = trgBit ∧ u ∉ Lm m hm := by
      classical
      by_contra hall
      push Not at hall
      have hsub : Finset.univ.filter (fun x : Fin n → Bool => x j₁ = trgBit) ⊆
          Finset.univ.filter (fun x : Fin n → Bool => x ∈ Lm m hm) := by
        intro x hx
        simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hx ⊢
        exact hall x hx
      have hle := Finset.card_le_card hsub
      rw [hH_card] at hle
      have hpow : 2 ^ (n - 3) ≤ 2 ^ (n - 1) := Nat.pow_le_pow_right (by decide) (by dsimp [n]; omega)
      dsimp only [n] at hle hpow
      omega
    rcases hex_u with ⟨u, hu_bit, hu_not_Lm⟩
    -- For EVERY `y`, `(u, y) ∉ M_m`, so `W(u, y) ∈ Fbar ∩ {.a, .ab}`, forcing `‖v_t‖₁ ≤ 1` for all `t ≤ W.length`!
    have hv_l1 : ∀ t ≤ W.length, l1Norm (fun j : Fin n => prefixWeight W t ⟨n + j.1, by omega⟩) ≤ 1 := by
      intro t ht
      apply affEval_range_le_one_imp_l1_le_one _ ((∑ i : Fin n, prefixWeight W t ⟨i.1, by omega⟩ * bitInt (u i)) + prefixConst W t)
      intro y
      rw [← prefixSum_pairBits_split W t u y]
      have hnotM : pairBits u y ∉ Mm m hm := by
        intro h
        exact hu_not_Lm (by rw [← leftHalf_pairBits u y]; exact h.1)
      have hFbar : (pureToProg W).eval (pairBits u y) ∈ Fbar := fun hmem => hnotM ((hW_rec _).mp hmem)
      have hne0 : (pureToProg W).eval (pairBits u y) ≠ .zero := fun h0 => h0_not_Fbar (h0 ▸ hFbar)
      have hpb := heval_pos_branch u y hu_bit
      have ha_or_ab : (pureToProg W).eval (pairBits u y) = .a ∨ (pureToProg W).eval (pairBits u y) = .ab := by
        cases hval : (pureToProg W).eval (pairBits u y) <;> simp_all
      have hchar := lemma1_prefix_sum_char W (pairBits u y)
      dsimp only at hchar
      rcases ha_or_ab with ha | hab
      · exact (hchar.2.1.mp ha).2.1 t ht
      · exact (hchar.2.2.1.mp hab).2.1 t ht
    -- Restrict to slice `x₀ := ptU4 m ∈ L_m`: on this slice, `(W, Fbar)` recognizes `(L_m)ᶜ`!
    let x₀ : Fin n → Bool := ptU4 m
    have hx0_Lm : x₀ ∈ Lm m hm := (lemma2_witnesses m hm).1 x₀ (Or.inl rfl)
    have hslice : ∀ y : Fin n → Bool, (pureToProg W).eval (pairBits x₀ y) ∈ Fbar ↔ y ∉ Lm m hm := by
      intro y
      have h1 : (pureToProg W).eval (pairBits x₀ y) ∈ F₁ ↔
          leftHalf (pairBits x₀ y) ∈ Lm m hm ∧ rightHalf (pairBits x₀ y) ∈ Lm m hm := hW_rec (pairBits x₀ y)
      rw [leftHalf_pairBits, rightHalf_pairBits] at h1
      simp only [hx0_Lm, true_and] at h1
      exact not_congr h1
    -- Define the 7 subcubes on the slice `y ↦ pairBits x₀ y`!
    let C1 : Set (Fin n → Bool) := {y | (pureToProg W).eval (pairBits x₀ y) = .one}
    let Cp : Set (Fin n → Bool) := {y | ∀ t ≤ W.length, 0 ≤ prefixSum W t (pairBits x₀ y) ∧ prefixSum W t (pairBits x₀ y) ≤ 1}
    let Ca : Set (Fin n → Bool) := Cp ∩ {y | prefixSum W W.length (pairBits x₀ y) = 1}
    let Cab : Set (Fin n → Bool) := Cp ∩ {y | prefixSum W W.length (pairBits x₀ y) = 0}
    let Cm : Set (Fin n → Bool) := {y | ∀ t ≤ W.length, -1 ≤ prefixSum W t (pairBits x₀ y) ∧ prefixSum W t (pairBits x₀ y) ≤ 0}
    let Cb : Set (Fin n → Bool) := Cm ∩ {y | prefixSum W W.length (pairBits x₀ y) = -1}
    let Cba : Set (Fin n → Bool) := Cm ∩ {y | prefixSum W W.length (pairBits x₀ y) = 0}
    have hC1_sub : IsSubcube C1 := by
      have hC1_eq : C1 = {y | ∀ s ∈ W, s.kind.evalBA2 (pairBits x₀ y s.idx) = .one} := by
        ext y; exact (lemma1_prefix_sum_char W (pairBits x₀ y)).1
      rw [hC1_eq]
      have haux : ∀ W' : PureProg (2 * n), IsSubcube {y | ∀ s ∈ W', s.kind.evalBA2 (pairBits x₀ y s.idx) = .one} := by
        intro W'
        induction W' with
        | nil =>
          have heq : {y : Fin n → Bool | ∀ s ∈ ([] : PureProg (2 * n)), s.kind.evalBA2 (pairBits x₀ y s.idx) = .one} = Set.univ := by
            ext y; simp
          rw [heq]; exact isSubcube_univ
        | cons s rest ih =>
          have hsplit : {y : Fin n → Bool | ∀ r ∈ s :: rest, r.kind.evalBA2 (pairBits x₀ y r.idx) = .one} =
              {y | s.kind.evalBA2 (pairBits x₀ y s.idx) = .one} ∩
              {y | ∀ r ∈ rest, r.kind.evalBA2 (pairBits x₀ y r.idx) = .one} := by
            ext y; simp
          rw [hsplit]
          refine isSubcube_inter ?_ ih
          by_cases hs : s.idx.1 < n
          · have hconst : ∀ y : Fin n → Bool, pairBits x₀ y s.idx = x₀ ⟨s.idx.1, hs⟩ := fun y => by
              simp [pairBits, hs]
            by_cases h1 : s.kind.evalBA2 (x₀ ⟨s.idx.1, hs⟩) = .one
            · have : {y : Fin n → Bool | s.kind.evalBA2 (pairBits x₀ y s.idx) = .one} = Set.univ := by
                ext y; simp [hconst y, h1]
              rw [this]; exact isSubcube_univ
            · have : {y : Fin n → Bool | s.kind.evalBA2 (pairBits x₀ y s.idx) = .one} = ∅ := by
                ext y; simp [hconst y, h1]
              rw [this]; exact isSubcube_empty
          · apply isSubcube_of_single_coord ⟨s.idx.1 - n, by omega⟩
            intro y y' hyy'
            have h1 : pairBits x₀ y s.idx = y ⟨s.idx.1 - n, by omega⟩ := by simp [pairBits, hs]
            have h2 : pairBits x₀ y' s.idx = y' ⟨s.idx.1 - n, by omega⟩ := by simp [pairBits, hs]
            simp [h1, h2, hyy']
      exact haux W
    have hP_sub : ∀ (t : ℕ) (ht : t ≤ W.length) (Q : ℤ → Prop),
        IsSubcube {y : Fin n → Bool | Q (prefixSum W t (pairBits x₀ y))} := by
      intro t ht Q
      have heq : {y : Fin n → Bool | Q (prefixSum W t (pairBits x₀ y))} =
          {y | Q (affEval (fun j : Fin n => prefixWeight W t ⟨n + j.1, by omega⟩)
            ((∑ i : Fin n, prefixWeight W t ⟨i.1, by omega⟩ * bitInt (x₀ i)) + prefixConst W t) y)} := by
        ext y; simp [prefixSum_pairBits_split W t x₀ y]
      rw [heq]
      exact isSubcube_of_l1_le_one _ _ (hv_l1 t ht) Q
    have hCp_sub : IsSubcube Cp := by
      have h := isSubcube_forall_le W.length
        (fun t => {y | 0 ≤ prefixSum W t (pairBits x₀ y) ∧ prefixSum W t (pairBits x₀ y) ≤ 1})
        (fun t ht => hP_sub t ht (fun v => 0 ≤ v ∧ v ≤ 1))
      simpa [Cp] using h
    have hCm_sub : IsSubcube Cm := by
      have h := isSubcube_forall_le W.length
        (fun t => {y | -1 ≤ prefixSum W t (pairBits x₀ y) ∧ prefixSum W t (pairBits x₀ y) ≤ 0})
        (fun t ht => hP_sub t ht (fun v => -1 ≤ v ∧ v ≤ 0))
      simpa [Cm] using h
    have hCa_sub : IsSubcube Ca := isSubcube_inter hCp_sub (hP_sub W.length le_rfl (fun v => v = 1))
    have hCab_sub : IsSubcube Cab := isSubcube_inter hCp_sub (hP_sub W.length le_rfl (fun v => v = 0))
    have hCb_sub : IsSubcube Cb := isSubcube_inter hCm_sub (hP_sub W.length le_rfl (fun v => v = -1))
    have hCba_sub : IsSubcube Cba := isSubcube_inter hCm_sub (hP_sub W.length le_rfl (fun v => v = 0))
    -- Choose `Cpos ∈ {∅, Ca, Cab, Cp}` and `Cneg ∈ {∅, Cb, Cba, Cm}` according to `Fbar`!
    classical
    let Cpos : Set (Fin n → Bool) :=
      if BA2.a ∈ Fbar then (if BA2.ab ∈ Fbar then Cp else Ca)
      else (if BA2.ab ∈ Fbar then Cab else ∅)
    let Cneg : Set (Fin n → Bool) :=
      if BA2.b ∈ Fbar then (if BA2.ba ∈ Fbar then Cm else Cb)
      else (if BA2.ba ∈ Fbar then Cba else ∅)
    have hCpos_sub : IsSubcube Cpos := by
      dsimp only [Cpos]; split_ifs
      · exact hCp_sub
      · exact hCa_sub
      · exact hCab_sub
      · exact isSubcube_empty
    have hCneg_sub : IsSubcube Cneg := by
      dsimp only [Cneg]; split_ifs
      · exact hCm_sub
      · exact hCb_sub
      · exact hCba_sub
      · exact isSubcube_empty
    -- Key relation: for EVERY `y ∉ C1`, `y ∉ Lm m hm ↔ y ∈ Cpos ∨ y ∈ Cneg`!
    have hcover_not_C1 : ∀ y : Fin n → Bool, y ∉ C1 → (y ∉ Lm m hm ↔ y ∈ Cpos ∨ y ∈ Cneg) := by
      intro y hy1
      rw [← hslice y]
      have hchar := lemma1_prefix_sum_char W (pairBits x₀ y)
      dsimp only at hchar
      have hne1 : (pureToProg W).eval (pairBits x₀ y) ≠ .one := hy1
      have hnotall : ¬ (∀ s ∈ W, s.kind.evalBA2 (pairBits x₀ y s.idx) = .one) := fun h => hne1 (hchar.1.mpr h)
      have hy_Cpos : y ∈ Cpos ↔
          ((pureToProg W).eval (pairBits x₀ y) = .a ∧ BA2.a ∈ Fbar) ∨
          ((pureToProg W).eval (pairBits x₀ y) = .ab ∧ BA2.ab ∈ Fbar) := by
        dsimp only [Cpos, Cp, Ca, Cab]
        by_cases haF : BA2.a ∈ Fbar <;> by_cases habF : BA2.ab ∈ Fbar
        · simp only [haF, habF, ↓reduceIte, and_true, Set.mem_ofPred_eq]
          constructor
          · intro hp
            have hT := hp W.length le_rfl
            have h01 : prefixSum W W.length (pairBits x₀ y) = 1 ∨
                prefixSum W W.length (pairBits x₀ y) = 0 := by omega
            rcases h01 with h1 | h0
            · exact Or.inl (hchar.2.1.mpr ⟨hnotall, hp, h1⟩)
            · exact Or.inr (hchar.2.2.1.mpr ⟨hnotall, hp, h0⟩)
          · rintro (ha | hab)
            · exact (hchar.2.1.mp ha).2.1
            · exact (hchar.2.2.1.mp hab).2.1
        · simp only [haF, habF, ↓reduceIte, and_true, and_false, or_false, Set.mem_inter_iff, Set.mem_ofPred_eq]
          exact ⟨fun ⟨hp, h1⟩ => hchar.2.1.mpr ⟨hnotall, hp, h1⟩, fun ha => ⟨(hchar.2.1.mp ha).2.1, (hchar.2.1.mp ha).2.2⟩⟩
        · simp only [haF, habF, ↓reduceIte, and_true, and_false, false_or, Set.mem_inter_iff, Set.mem_ofPred_eq]
          exact ⟨fun ⟨hp, h0⟩ => hchar.2.2.1.mpr ⟨hnotall, hp, h0⟩, fun hab => ⟨(hchar.2.2.1.mp hab).2.1, (hchar.2.2.1.mp hab).2.2⟩⟩
        · simp [haF, habF]
      have hy_Cneg : y ∈ Cneg ↔
          ((pureToProg W).eval (pairBits x₀ y) = .b ∧ BA2.b ∈ Fbar) ∨
          ((pureToProg W).eval (pairBits x₀ y) = .ba ∧ BA2.ba ∈ Fbar) := by
        dsimp only [Cneg, Cm, Cb, Cba]
        by_cases hbF : BA2.b ∈ Fbar <;> by_cases hbaF : BA2.ba ∈ Fbar
        · simp only [hbF, hbaF, ↓reduceIte, and_true, Set.mem_ofPred_eq]
          constructor
          · intro hn
            have hT := hn W.length le_rfl
            have h01 : prefixSum W W.length (pairBits x₀ y) = -1 ∨
                prefixSum W W.length (pairBits x₀ y) = 0 := by omega
            rcases h01 with h1 | h0
            · exact Or.inl (hchar.2.2.2.1.mpr ⟨hnotall, hn, h1⟩)
            · exact Or.inr (hchar.2.2.2.2.1.mpr ⟨hnotall, hn, h0⟩)
          · rintro (hb | hba)
            · exact (hchar.2.2.2.1.mp hb).2.1
            · exact (hchar.2.2.2.2.1.mp hba).2.1
        · simp only [hbF, hbaF, ↓reduceIte, and_true, and_false, or_false, Set.mem_inter_iff, Set.mem_ofPred_eq]
          exact ⟨fun ⟨hn, h1⟩ => hchar.2.2.2.1.mpr ⟨hnotall, hn, h1⟩, fun hb => ⟨(hchar.2.2.2.1.mp hb).2.1, (hchar.2.2.2.1.mp hb).2.2⟩⟩
        · simp only [hbF, hbaF, ↓reduceIte, and_true, and_false, false_or, Set.mem_inter_iff, Set.mem_ofPred_eq]
          exact ⟨fun ⟨hn, h0⟩ => hchar.2.2.2.2.1.mpr ⟨hnotall, hn, h0⟩, fun hba => ⟨(hchar.2.2.2.2.1.mp hba).2.1, (hchar.2.2.2.2.1.mp hba).2.2⟩⟩
        · simp [hbF, hbaF]
      rw [hy_Cpos, hy_Cneg]
      cases hval : (pureToProg W).eval (pairBits x₀ y) <;>
        simp [h0_not_Fbar, hne1] at hval ⊢
    -- Pick `p ∈ L_m \ C1`!
    have hex_p : ∃ p : Fin n → Bool, p ∈ Lm m hm ∧ p ∉ C1 := by
      by_cases h1F : BA2.one ∈ Fbar
      · refine ⟨ptU4 m, (lemma2_witnesses m hm).1 _ (Or.inl rfl), fun hC1 => ?_⟩
        have hnotLm := (hslice (ptU4 m)).mp (hC1 ▸ h1F)
        exact hnotLm ((lemma2_witnesses m hm).1 _ (Or.inl rfl))
      · have hC1_sub_Lm : C1 ⊆ Lm m hm := fun y hy => by
          by_contra hnot; exact h1F (hy ▸ (hslice y).mpr hnot)
        have hC1_ne_univ : C1 ≠ Set.univ := fun huniv =>
          (lemma2_witnesses m hm).2.1.1 (hC1_sub_Lm (huniv ▸ Set.mem_univ (yStar m)))
        have hnot_Xm : ¬ (Xm m ⊆ C1) := fun hsub => hC1_ne_univ (no_proper_subcube_contains_Xm hm hC1_sub hsub)
        rw [Set.not_subset] at hnot_Xm
        rcases hnot_Xm with ⟨p, hpX, hpnot⟩
        exact ⟨p, (lemma2_witnesses m hm).1 p hpX, hpnot⟩
    rcases hex_p with ⟨p, hpLm, hpnotC1⟩
    have hpnot_pos_neg : p ∉ Cpos ∧ p ∉ Cneg := by
      have := (hcover_not_C1 p hpnotC1).not.mp (not_not.mpr hpLm)
      exact not_or.mp this
    rcases avoid_subcube_exists_coord hC1_sub hpnotC1 with ⟨S1, hS1c, hS1⟩
    rcases avoid_subcube_exists_coord hCpos_sub hpnot_pos_neg.1 with ⟨S2, hS2c, hS2⟩
    rcases avoid_subcube_exists_coord hCneg_sub hpnot_pos_neg.2 with ⟨S3, hS3c, hS3⟩
    let S : Finset (Fin n) := S1 ∪ (S2 ∪ S3)
    have hScard : S.card ≤ 3 := by
      calc S.card ≤ S1.card + (S2 ∪ S3).card := Finset.card_union_le _ _
        _ ≤ S1.card + (S2.card + S3.card) := Nat.add_le_add_left (Finset.card_union_le _ _) _
        _ ≤ 3 := by omega
    have hK_sub : Finset.univ.filter (fun y : Fin n → Bool => ∀ i ∈ S, y i = p i) ⊆
        Finset.univ.filter (fun y : Fin n → Bool => y ∈ Lm m hm) := by
      intro y hy
      simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hy ⊢
      have hy1 : y ∉ C1 := hS1 y (fun i hi => hy i (Finset.mem_union_left _ hi))
      have hy2 : y ∉ Cpos := hS2 y (fun i hi => hy i (Finset.mem_union_right _ (Finset.mem_union_left _ hi)))
      have hy3 : y ∉ Cneg := hS3 y (fun i hi => hy i (Finset.mem_union_right _ (Finset.mem_union_right _ hi)))
      by_contra hnotLm
      rcases (hcover_not_C1 y hy1).mp hnotLm with h | h
      · exact hy2 h
      · exact hy3 h
    have hK_card : 2 ^ (n - 3) ≤ (Finset.univ.filter (fun y : Fin n → Bool => y ∈ Lm m hm)).card := by
      calc 2 ^ (n - 3)
          ≤ 2 ^ (n - S.card) := Nat.pow_le_pow_right (by decide) (by omega)
        _ = (Finset.univ.filter (fun y : Fin n → Bool => ∀ i ∈ S, y i = p i)).card :=
            (card_fix_finset_eq p S).symm
        _ ≤ (Finset.univ.filter (fun y : Fin n → Bool => y ∈ Lm m hm)).card :=
            Finset.card_le_card hK_sub
    have hK_lt : (Finset.univ.filter (fun y : Fin n → Bool => y ∈ Lm m hm)).card < 2 ^ (4 + 2 * m - 3) := by
      convert hLm_lt
    dsimp only [n] at hK_card
    omega
  · -- **CASE 1: `0 ∉ F₁`** (Affine Weight-Forcing Lemma 4 -> `4 * ψ.length ≥ 2^(m+2)`!)
    -- Pick `x* ∈ Xm m` with `x* j₁ = trgBit` (via `lemma2_witnesses` Part 3)!
    have hex_xstar : ∃ xstar ∈ Xm m, xstar j₁ = trgBit := by
      rcases (lemma2_witnesses m hm).2.2 j₁ with ⟨hF, hT⟩
      cases trgBit <;> assumption
    rcases hex_xstar with ⟨xstar, hxstarX, hxstar_bit⟩
    have hxstarLm : xstar ∈ Lm m hm := (lemma2_witnesses m hm).1 xstar hxstarX
    -- For every `y ∈ Xm m`, `(x*, y) ∈ M_m`, so `W(x*, y) ∈ F₁ ∩ {.a, .ab}` and all prefix sums lie in `[0, 1]`!
    have hX_eval : ∀ y ∈ Xm m,
        ((pureToProg W).eval (pairBits xstar y) = .a ∨ (pureToProg W).eval (pairBits xstar y) = .ab) ∧
        (pureToProg W).eval (pairBits xstar y) ∈ F₁ := by
      intro y hyX
      have hyLm : y ∈ Lm m hm := (lemma2_witnesses m hm).1 y hyX
      have hFmem : (pureToProg W).eval (pairBits xstar y) ∈ F₁ :=
        (hW_rec (pairBits xstar y)).mpr ⟨by simpa [leftHalf_pairBits] using hxstarLm,
          by simpa [rightHalf_pairBits] using hyLm⟩
      have hne0 : (pureToProg W).eval (pairBits xstar y) ≠ .zero := fun h => h0F (h ▸ hFmem)
      have hpb := heval_pos_branch xstar y hxstar_bit
      have haab : (pureToProg W).eval (pairBits xstar y) = .a ∨ (pureToProg W).eval (pairBits xstar y) = .ab := by
        cases hval : (pureToProg W).eval (pairBits xstar y) <;> simp_all
      exact ⟨haab, hFmem⟩
    have hX_pos : ∀ y ∈ Xm m, ∀ t ≤ W.length,
        0 ≤ prefixSum W t (pairBits xstar y) ∧ prefixSum W t (pairBits xstar y) ≤ 1 := by
      intro y hyX t ht
      have hchar := lemma1_prefix_sum_char W (pairBits xstar y)
      dsimp only at hchar
      rcases (hX_eval y hyX).1 with ha | hab
      · exact (hchar.2.1.mp ha).2.1 t ht
      · exact (hchar.2.2.1.mp hab).2.1 t ht
    -- Claim: `(pureToProg W).eval (pairBits xstar (yStar m)) = .zero`!
    have hystar_zero : (pureToProg W).eval (pairBits xstar (yStar m)) = .zero := by
      have hnotF : (pureToProg W).eval (pairBits xstar (yStar m)) ∉ F₁ := by
        intro hmem
        have hM : leftHalf (pairBits xstar (yStar m)) ∈ Lm m hm ∧
            rightHalf (pairBits xstar (yStar m)) ∈ Lm m hm := (hW_rec (pairBits xstar (yStar m))).mp hmem
        rw [rightHalf_pairBits] at hM
        exact (lemma2_witnesses m hm).2.1.1 hM.2
      have hpb := heval_pos_branch xstar (yStar m) hxstar_bit
      by_contra hne0
      have haab : (pureToProg W).eval (pairBits xstar (yStar m)) = .a ∨
          (pureToProg W).eval (pairBits xstar (yStar m)) = .ab := by
        cases hval : (pureToProg W).eval (pairBits xstar (yStar m)) <;> simp_all
      -- Let `QT y := prefixSum W W.length (pairBits xstar y)` (an affine form in `y`!)
      let wT : Fin n → ℤ := fun j => prefixWeight W W.length ⟨n + j.1, by omega⟩
      let cT : ℤ := (∑ i : Fin n, prefixWeight W W.length ⟨i.1, by omega⟩ * bitInt (xstar i)) + prefixConst W W.length
      have hQT : ∀ y, affEval wT cT y = prefixSum W W.length (pairBits xstar y) := fun y =>
        (prefixSum_pairBits_split W W.length xstar y).symm
      have hid := level0_affEval_identity m wT cT
      rcases haab with hya | hyab
      · -- `y* ↦ .a ∉ F₁`, so every `y ∈ Xm m` maps to `.ab`, giving `QT(y) = 0` on `X_m` vs `QT(y*) = 1`!
        have ha_notF : BA2.a ∉ F₁ := hya ▸ hnotF
        have hX0 : ∀ y ∈ Xm m, affEval wT cT y = 0 := fun y hyX => by
          rw [hQT y]
          have hab : (pureToProg W).eval (pairBits xstar y) = .ab := by
            rcases hX_eval y hyX with ⟨ha' | hab', hmem⟩
            · exact absurd (ha' ▸ hmem) ha_notF
            · exact hab'
          exact ((lemma1_prefix_sum_char W (pairBits xstar y)).2.2.1.mp hab).2.2
        have hy1 : affEval wT cT (yStar m) = 1 := by
          rw [hQT]; exact ((lemma1_prefix_sum_char W (pairBits xstar (yStar m))).2.1.mp hya).2.2
        have h4 := hX0 (ptU4 m) (Or.inl rfl)
        have h12 := hX0 (ptU12 m) (Or.inr (Or.inl rfl))
        have h13 := hX0 (ptU13 m) (Or.inr (Or.inr (Or.inl rfl)))
        have h24 := hX0 (ptU24 m) (Or.inr (Or.inr (Or.inr (Or.inl rfl))))
        have h34 := hX0 (ptU34 m) (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl rfl)))))
        linarith
      · -- `y* ↦ .ab ∉ F₁`, so every `y ∈ Xm m` maps to `.a`, giving `QT(y) = 1` on `X_m` vs `QT(y*) = 0`!
        have hab_notF : BA2.ab ∉ F₁ := hyab ▸ hnotF
        have hX1 : ∀ y ∈ Xm m, affEval wT cT y = 1 := fun y hyX => by
          rw [hQT y]
          have ha' : (pureToProg W).eval (pairBits xstar y) = .a := by
            rcases hX_eval y hyX with ⟨ha' | hab', hmem⟩
            · exact ha'
            · exact absurd (hab' ▸ hmem) hab_notF
          exact ((lemma1_prefix_sum_char W (pairBits xstar y)).2.1.mp ha').2.2
        have hy0 : affEval wT cT (yStar m) = 0 := by
          rw [hQT]; exact ((lemma1_prefix_sum_char W (pairBits xstar (yStar m))).2.2.1.mp hyab).2.2
        have h4 := hX1 (ptU4 m) (Or.inl rfl)
        have h12 := hX1 (ptU12 m) (Or.inr (Or.inl rfl))
        have h13 := hX1 (ptU13 m) (Or.inr (Or.inr (Or.inl rfl)))
        have h24 := hX1 (ptU24 m) (Or.inr (Or.inr (Or.inr (Or.inl rfl))))
        have h34 := hX1 (ptU34 m) (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl rfl)))))
        linarith
    -- Since `(pureToProg W).eval (pairBits xstar (yStar m)) = .zero`, some `t* ≤ W.length` leaves `[0, 1]`!
    have hnotPos := ((lemma1_prefix_sum_char W (pairBits xstar (yStar m))).2.2.2.2.2.mp hystar_zero).1
    push Not at hnotPos
    have hex_t : ∃ t ≤ W.length, ¬ (0 ≤ prefixSum W t (pairBits xstar (yStar m)) ∧
        prefixSum W t (pairBits xstar (yStar m)) ≤ 1) := by
      by_contra hall
      push Not at hall
      exact hnotPos |> fun ⟨t, ht, hbad⟩ =>
        let hok := hall t ht
        absurd hok.2 (not_le.mpr (hbad hok.1))
    rcases hex_t with ⟨tStar, htStar_le, htStar_bad⟩
    let vStar : Fin n → ℤ := fun j => prefixWeight W tStar ⟨n + j.1, by omega⟩
    let cStar : ℤ := (∑ i : Fin n, prefixWeight W tStar ⟨i.1, by omega⟩ * bitInt (xstar i)) + prefixConst W tStar
    have hQ_eq : ∀ y, affEval vStar cStar y = prefixSum W tStar (pairBits xstar y) := fun y =>
      (prefixSum_pairBits_split W tStar xstar y).symm
    have hwf : 2 ^ (m + 2) ≤ l1Norm vStar := by
      apply lemma4_weight_forcing m hm vStar cStar
      · intro y hyX; rw [hQ_eq y]; exact hX_pos y hyX tStar htStar_le
      · rw [hQ_eq]; exact htStar_bad
    have hl1_le : l1Norm vStar ≤ 4 * ψ.length :=
      (l1Norm_rightHalf_le (prefixWeight W tStar)).trans ((l1Norm_prefixWeight_le W tStar).trans (htStar_le.trans hW_len))
    have hpow : 2 ^ (m + 2) = 4 * 2 ^ m := by ring
    omega

-- Dummy-bit padding and folding for arbitrary `N ≥ 24` (`COUNTEREXAMPLE.md`, Lemma 5).
private def padFalse {d r : ℕ} (z : Fin d → Bool) : Fin (d + r) → Bool :=
  fun i => if h : i.1 < d then z ⟨i.1, h⟩ else false

private def liftPad {M : Type} {d r : ℕ} (φ : MProgram M Bool d) : MProgram M Bool (d + r) :=
  φ.map (fun ins => (⟨ins.1.1, by omega⟩, ins.2))

private lemma liftPad_length {M : Type} {d r : ℕ} (φ : MProgram M Bool d) :
    (liftPad (r := r) φ).length = φ.length := List.length_map _

private lemma liftPad_eval {M : Type} [Monoid M] {d r : ℕ}
    (φ : MProgram M Bool d) (z : Fin (d + r) → Bool) :
    (liftPad (r := r) φ).eval z = φ.eval (fun i => z ⟨i.1, by omega⟩) := by
  induction φ with
  | nil => rfl
  | cons ins rest ih =>
    change ins.2 (z ⟨ins.1.1, by omega⟩) * (liftPad (r := r) rest).eval z =
      ins.2 (z ⟨ins.1.1, by omega⟩) * MProgram.eval rest (fun i => z ⟨i.1, by omega⟩)
    rw [ih]

private lemma fold_dummy_bits {M : Type} [Monoid M] {d r : ℕ} (ψ : MProgram M Bool (d + r)) :
    (∃ c : M, ∀ z : Fin d → Bool, ψ.eval (padFalse (r := r) z) = c) ∨
    (∃ ψ' : MProgram M Bool d, 1 ≤ ψ'.length ∧ ψ'.length ≤ ψ.length ∧
      ∀ z : Fin d → Bool, ψ'.eval z = ψ.eval (padFalse (r := r) z)) := by
  induction ψ with
  | nil => exact Or.inl ⟨1, fun _ => rfl⟩
  | cons ins rest ih =>
    by_cases hact : ins.1.1 < d
    · rcases ih with ⟨c, hc⟩ | ⟨ψ', hlen1, hlenle, hev⟩
      · right
        refine ⟨[(⟨ins.1.1, hact⟩, fun b => ins.2 b * c)], by simp, by simp, fun z => ?_⟩
        simp only [MProgram.eval_cons, MProgram.eval_nil, mul_one, hc z, padFalse, hact, ↓reduceDIte]
      · right
        refine ⟨(⟨ins.1.1, hact⟩, ins.2) :: ψ', by simp, by simp; omega, fun z => ?_⟩
        simp only [MProgram.eval_cons, hev z, padFalse, hact, ↓reduceDIte]
    · let c0 : M := ins.2 false
      have hpad_c0 : ∀ z : Fin d → Bool, ins.2 (padFalse (r := r) z ins.1) = c0 := fun z => by
        simp [padFalse, hact, c0]
      rcases ih with ⟨c, hc⟩ | ⟨ψ', hlen1, hlenle, hev⟩
      · left
        exact ⟨c0 * c, fun z => by simp [MProgram.eval_cons, hpad_c0 z, hc z]⟩
      · cases hψ' : ψ' with
        | nil => simp [hψ'] at hlen1
        | cons hd tl =>
          right
          refine ⟨(hd.1, fun b => c0 * hd.2 b) :: tl, by simp, by simp [hψ'] at hlenle; simp; omega, fun z => ?_⟩
          rw [MProgram.eval_cons, MProgram.eval_cons, hpad_c0 z, ← hev z, hψ', MProgram.eval_cons, mul_assoc]

/-- **Theorem 1 (All `N ≥ 24`, `COUNTEREXAMPLE.md`):**
For EVERY `N ≥ 24`, there exists an explicit `N`-input `BA_2`-program `Φ` of length
`2 ^ ((N - 8) / 4 + 4)` (with accepting set `{1, ab}`) such that EVERY equivalent `N`-input
`BA_2`-program `ψ` (over any accepting set `F_ψ`) has length `ψ.length ≥ 2 ^ ((N - 8) / 4)`. -/
theorem theorem1_ba2_all_N_ge_24 (N : ℕ) (hN : 24 ≤ N) :
    ∃ (Φ : MProgram BA2 Bool N) (F : Set BA2),
      Φ.length = 2 ^ ((N - 8) / 4 + 4) ∧
      ∀ (ψ : MProgram BA2 Bool N) (F' : Set BA2),
        (∀ z : Fin N → Bool, ψ.eval z ∈ F' ↔ Φ.eval z ∈ F) →
        2 ^ ((N - 8) / 4) ≤ ψ.length := by
  let m := (N - 8) / 4
  have hm4 : 4 ≤ m := by omega
  have hm1 : 1 ≤ m := by omega
  let d := 2 * (4 + 2 * m)
  let r := N - d
  have hd_eq : d + r = N := by dsimp [d, r, m]; omega
  -- Cast `d + r = N` cleanly via `subst`!
  suffices h : ∃ (Φ : MProgram BA2 Bool (d + r)) (F : Set BA2),
      Φ.length = 2 ^ (m + 4) ∧
      ∀ (ψ : MProgram BA2 Bool (d + r)) (F' : Set BA2),
        (∀ z, ψ.eval z ∈ F' ↔ Φ.eval z ∈ F) → 2 ^ m ≤ ψ.length by
    rwa [hd_eq] at h
  refine ⟨liftPad (r := r) (PhiProg m hm1), {BA2.one, BA2.ab},
    by rw [liftPad_length]; exact (lemma2_walk_length_and_endpoint m hm1).2.2.1, ?_⟩
  intro ψ F' hequiv
  have hrec_pad : ∀ z : Fin d → Bool, ψ.eval (padFalse (r := r) z) ∈ F' ↔ z ∈ Mm m hm1 := by
    intro z
    rw [hequiv (padFalse (r := r) z), liftPad_eval]
    have hproj : (fun i : Fin d => padFalse (r := r) z ⟨i.1, by omega⟩) = z := by
      funext i; simp [padFalse, i.2]
    rw [hproj]
    exact lemma2_Phi_recognizes_Mm m hm1 z
  rcases fold_dummy_bits ψ with ⟨c, hc⟩ | ⟨ψ', _, hle, hev⟩
  · -- Contradiction: `M_m` is non-constant!
    have h1 : c ∈ F' := by
      rw [← hc (pairBits (ptU4 m) (ptU4 m)), hrec_pad]
      exact ⟨by rw [leftHalf_pairBits]; exact (lemma2_witnesses m hm1).1 _ (Or.inl rfl),
             by rw [rightHalf_pairBits]; exact (lemma2_witnesses m hm1).1 _ (Or.inl rfl)⟩
    have h2 : c ∉ F' := by
      rw [← hc (pairBits (ptU4 m) (yStar m)), hrec_pad]
      intro h
      exact (lemma2_witnesses m hm1).2.1.1 (by rw [← rightHalf_pairBits (ptU4 m) (yStar m)]; exact h.2)
    exact absurd h1 h2
  · have hrec' : Recognizes ψ' F' (Mm m hm1) := fun z => by rw [hev z]; exact hrec_pad z
    exact (theorem1_ba2_exp_lower_bound m hm4 ψ' F' hrec').trans hle

private lemma poly_lt_two_pow (k : ℕ) : ∃ m : ℕ, 4 ≤ m ∧ (2 * (4 + 2 * m)) ^ k < 2 ^ m := by
  -- Set `r := 4 * k + 4`, `m := 2 ^ r` (`m ≥ 16 ≥ 4`, `2*(4+2m) ≤ 8*m = 2^(r+3)`, `(r+3)*k < 2^r`)!
  have hquad : ∀ t : ℕ, (4 * t + 7) * t < 2 ^ (4 * t + 4) := by
    intro t
    induction t with
    | zero => decide
    | succ t ih =>
      have hpow : 2 ^ (4 * (t + 1) + 4) = 16 * 2 ^ (4 * t + 4) := by
        rw [show 4 * (t + 1) + 4 = (4 * t + 4) + 4 by omega, pow_add]; ring
      have hge16 : 16 ≤ 2 ^ (4 * t + 4) := by
        calc 16 = 2 ^ 4 := by norm_num
          _ ≤ 2 ^ (4 * t + 4) := Nat.pow_le_pow_right (by decide) (by omega)
      nlinarith
  let r := 4 * k + 4
  let m := 2 ^ r
  have hm4 : 4 ≤ m := by
    calc 4 = 2 ^ 2 := by norm_num
      _ ≤ 2 ^ r := Nat.pow_le_pow_right (by decide) (by omega)
  refine ⟨m, hm4, ?_⟩
  have hN_le : 2 * (4 + 2 * m) ≤ 2 ^ (r + 3) := by
    have : 2 ^ (r + 3) = 8 * m := by dsimp [m]; rw [pow_add]; ring
    omega
  calc (2 * (4 + 2 * m)) ^ k
      ≤ (2 ^ (r + 3)) ^ k := Nat.pow_le_pow_left hN_le k
    _ = 2 ^ ((r + 3) * k) := (pow_mul 2 (r + 3) k).symm
    _ < 2 ^ m := Nat.pow_lt_pow_right (by decide) (by
        dsimp [m, r]; exact hquad k)

/-- **Corollary 1 (`COUNTEREXAMPLE.md`):** `BA_2` does NOT have the Polynomial Length Property over `Bool`. -/
theorem corollary1_ba2_not_plp : ¬ HasPLP BA2 Bool := by
  rintro ⟨k, hk⟩
  rcases poly_lt_two_pow k with ⟨m, hm4, hlt⟩
  have hm1 : 1 ≤ m := by omega
  rcases hk (2 * (4 + 2 * m)) (PhiProg m hm1) {BA2.one, BA2.ab} with ⟨ψ, F', hlen, hequiv⟩
  have hrec : Recognizes ψ F' (Mm m hm1) := fun z =>
    (hequiv z).trans (lemma2_Phi_recognizes_Mm m hm1 z)
  have hlb := theorem1_ba2_exp_lower_bound m hm4 ψ F' hrec
  omega

/-- **Corollary 1 (General Finite Alphabet, `COUNTEREXAMPLE.md`):**
For EVERY alphabet `A` with two distinct letters `a₀ ≠ a₁` (in particular every finite alphabet
with `|A| ≥ 2`), `BA_2` does NOT have the Polynomial Length Property over `A`. -/
theorem corollary1_ba2_not_plp_any_alphabet {A : Type} [DecidableEq A]
    (a₀ a₁ : A) (hne : a₀ ≠ a₁) : ¬ HasPLP BA2 A := by
  intro hPLP
  apply corollary1_ba2_not_plp
  rcases hPLP with ⟨k, hk⟩
  refine ⟨k, fun N φ F => ?_⟩
  let liftA : MProgram BA2 A N :=
    φ.map (fun ins => (ins.1, fun c => if c = a₁ then ins.2 true else ins.2 false))
  rcases hk N liftA F with ⟨ψA, F', hlen, hequiv⟩
  let restB : MProgram BA2 Bool N :=
    ψA.map (fun ins => (ins.1, fun b => ins.2 (if b then a₁ else a₀)))
  refine ⟨restB, F', by simpa [restB] using hlen, fun z => ?_⟩
  let zA : Fin N → A := fun i => if z i then a₁ else a₀
  have hψ : restB.eval z = ψA.eval zA := by
    clear hequiv hlen hk
    induction ψA with
    | nil => rfl
    | cons ins rest ih =>
      simp only [restB, List.map_cons, MProgram.eval_cons] at ih ⊢
      rw [ih]
  have hφ : liftA.eval zA = φ.eval z := by
    clear hequiv hlen hk ψA restB hψ
    induction φ with
    | nil => rfl
    | cons ins rest ih =>
      simp only [liftA, List.map_cons, MProgram.eval_cons] at ih ⊢
      rw [ih]
      congr 1
      cases hzi : z ins.1 <;> simp [zA, hzi, hne]
  rw [hψ, hequiv zA, hφ]

end Lemma5AndTheorem1

/-! ## Section 7: Lemma 6 — Self-Contained Non-Universality of `BA_2` (`PARITY_n`, `n ≥ 5`) -/

section Lemma6

/-- `PARITY_n(x) = (∑ x_i mod 2 = 1)` on `{0, 1}^n` (`TR01-005` Lemma 13 / `COUNTEREXAMPLE.md` Lemma 6). -/
def parityLang (n : ℕ) : Set (Fin n → Bool) :=
  {x | (Finset.univ.filter (fun i : Fin n => x i = true)).card % 2 = 1}

private def LitKind.flipBit : LitKind → LitKind
  | .posVar => .posNot
  | .negVar => .negNot
  | .posNot => .posVar
  | .negNot => .negVar

private lemma LitKind.evalBA2_flipBit (k : LitKind) (b : Bool) :
    k.flipBit.evalBA2 b = k.evalBA2 (!b) := by
  cases k <;> cases b <;> rfl

/-- Flip a subset `mask : Fin n → Bool` of input variables inside a pure-literal walk. -/
private def pureFlip {n : ℕ} (mask : Fin n → Bool) (W : PureProg n) : PureProg n :=
  W.map (fun s => ⟨s.idx, if mask s.idx then s.kind.flipBit else s.kind⟩)

private lemma pureFlip_eval {n : ℕ} (mask : Fin n → Bool) (W : PureProg n) (x : Fin n → Bool) :
    (pureToProg (pureFlip mask W)).eval x = (pureToProg W).eval (fun i => xor (x i) (mask i)) := by
  induction W with
  | nil => rfl
  | cons s rest ih =>
    change (pureToProg (⟨s.idx, if mask s.idx then s.kind.flipBit else s.kind⟩ :: pureFlip mask rest)).eval x = _
    simp only [pureToProg_cons, MProgram.eval_cons, PureStep.toInstr, ih]
    congr 1
    cases hm : mask s.idx <;> simp [LitKind.evalBA2_flipBit]

private lemma parity_flip_single {n : ℕ} (x : Fin n → Bool) (r : Fin n) :
    (Finset.univ.filter (fun i : Fin n => (if i = r then !x r else x i) = true)).card % 2 ≠
    (Finset.univ.filter (fun i : Fin n => x i = true)).card % 2 := by
  let S := Finset.univ.filter (fun i : Fin n => x i = true)
  let S' := Finset.univ.filter (fun i : Fin n => (if i = r then !x r else x i) = true)
  change S'.card % 2 ≠ S.card % 2
  cases hxr : x r
  · have hrnot : r ∉ S := by simp [S, hxr]
    have hEq : S' = insert r S := by
      ext i; simp only [S', S, Finset.mem_insert, Finset.mem_filter, Finset.mem_univ, true_and]
      by_cases hi : i = r
      · subst hi; simp [hxr]
      · simp [hi]
    rw [hEq, Finset.card_insert_of_notMem hrnot]; omega
  · have hrin : r ∈ S := by simp [S, hxr]
    have hEq : S' = S.erase r := by
      ext i; simp only [S', S, Finset.mem_erase, Finset.mem_filter, Finset.mem_univ, true_and]
      by_cases hi : i = r
      · subst hi; simp [hxr]
      · simp [hi]
    have hcard : S'.card + 1 = S.card := by
      rw [hEq]; exact Finset.card_erase_add_one hrin
    omega

private lemma parity_xor_mask_iff {n : ℕ} (mask : Fin n → Bool) :
    ∃ flipPar : Bool, ∀ x : Fin n → Bool,
      ((fun i => xor (x i) (mask i)) ∈ parityLang n) ↔
        (if flipPar then x ∉ parityLang n else x ∈ parityLang n) := by
  -- Use `Finset.card` mod 2 of `xor x mask` = `(wt x + wt mask) % 2`!
  let wt (v : Fin n → Bool) : ℕ := (Finset.univ.filter (fun i : Fin n => v i = true)).card
  have hwt_xor : ∀ x : Fin n → Bool, wt (fun i => xor (x i) (mask i)) % 2 = (wt x + wt mask) % 2 := by
    intro x
    let A := Finset.univ.filter (fun i : Fin n => x i = true)
    let B := Finset.univ.filter (fun i : Fin n => mask i = true)
    let C := Finset.univ.filter (fun i : Fin n => xor (x i) (mask i) = true)
    have hC : C = (A \ B) ∪ (B \ A) := by
      ext i; simp only [C, A, B, Finset.mem_union, Finset.mem_sdiff, Finset.mem_filter, Finset.mem_univ, true_and]
      cases x i <;> cases mask i <;> decide
    have hdisj : Disjoint (A \ B) (B \ A) := Finset.disjoint_left.mpr fun i h1 h2 =>
      (Finset.mem_sdiff.mp h1).2 (Finset.mem_sdiff.mp h2).1
    have hcardC : C.card = (A \ B).card + (B \ A).card := by rw [hC, Finset.card_union_of_disjoint hdisj]
    have hA : (A \ B).card + (A ∩ B).card = A.card := Finset.card_sdiff_add_card_inter A B
    have hB : (B \ A).card + (B ∩ A).card = B.card := Finset.card_sdiff_add_card_inter B A
    have hAB : (A ∩ B).card = (B ∩ A).card := by rw [Finset.inter_comm]
    change C.card % 2 = (A.card + B.card) % 2
    omega
  refine ⟨decide (wt mask % 2 = 1), fun x => ?_⟩
  change wt (fun i => xor (x i) (mask i)) % 2 = 1 ↔
    (if decide (wt mask % 2 = 1) then ¬ (wt x % 2 = 1) else wt x % 2 = 1)
  rw [hwt_xor x]
  by_cases hm : wt mask % 2 = 1
  · simp [hm]; omega
  · simp [hm]; omega

private lemma ba2_mul_a_ne_b_ab : ∀ x : BA2, x * BA2.a ≠ BA2.b ∧ x * BA2.a ≠ BA2.ab := by decide
private lemma ba2_mul_b_ne_a_ba : ∀ x : BA2, x * BA2.b ≠ BA2.a ∧ x * BA2.b ≠ BA2.ba := by decide

-- In `{1, a, b}^*`, a word evaluates to `0` in `BA2` iff it contains two adjacent non-`1` letters that are equal!
private lemma ba2_zero_word_has_adj_pair (L : List BA2)
    (hgen : ∀ g ∈ L, g = .one ∨ g = .a ∨ g = .b) (hprod : L.prod = .zero) :
    ∃ (p q : ℕ) (hp : p < L.length) (hq : q < L.length),
      p < q ∧ (L[p]'hp = .a ∧ L[q]'hq = .a ∨ L[p]'hp = .b ∧ L[q]'hq = .b) ∧
      ∀ (t : ℕ) (ht : t < L.length), p < t → t < q → L[t]'ht = .one := by
  induction L using List.reverseRecOn with
  | nil => simp at hprod
  | append_singleton L g ih =>
    have hgenL : ∀ u ∈ L, u = .one ∨ u = .a ∨ u = .b := fun u hu => hgen u (List.mem_append_left _ hu)
    have hgg : g = .one ∨ g = .a ∨ g = .b := hgen g (by simp)
    rw [List.prod_append, List.prod_singleton] at hprod
    by_cases hL0 : L.prod = .zero
    · rcases ih hgenL hL0 with ⟨p, q, hp, hq, hpq, hab, hmid⟩
      refine ⟨p, q, by simp; omega, by simp; omega, hpq, ?_, fun t ht hpt htq => ?_⟩
      · simpa [List.getElem_append_left hp, List.getElem_append_left hq] using hab
      · have htL : t < L.length := by omega
        simpa [List.getElem_append_left htL] using hmid t htL hpt htq
    · -- `L.prod ≠ .zero` while `L.prod * g = .zero`: so `g ∈ {.a, .b}` and last non-`1` in `L` equals `g`!
      -- Helper: any word `L` over `{1, a, b}` with `L.prod ∈ {.a, .ba}` has a last non-`1` equal to `.a`,
      -- and with `L.prod ∈ {.b, .ab}` has a last non-`1` equal to `.b`!
      have hlast : ∀ (M : List BA2), (∀ u ∈ M, u = .one ∨ u = .a ∨ u = .b) →
          ((M.prod = .a ∨ M.prod = .ba) →
            ∃ (p : ℕ) (hp : p < M.length), M[p]'hp = .a ∧ ∀ (t : ℕ) (ht : t < M.length), p < t → M[t]'ht = .one) ∧
          ((M.prod = .b ∨ M.prod = .ab) →
            ∃ (p : ℕ) (hp : p < M.length), M[p]'hp = .b ∧ ∀ (t : ℕ) (ht : t < M.length), p < t → M[t]'ht = .one) := by
        intro M
        induction M using List.reverseRecOn with
        | nil =>
          intro _; constructor <;> (rintro (h | h) <;> cases h)
        | append_singleton M u ihM =>
          intro hMgen
          have hMg : ∀ v ∈ M, v = .one ∨ v = .a ∨ v = .b := fun v hv => hMgen v (List.mem_append_left _ hv)
          have hu : u = .one ∨ u = .a ∨ u = .b := hMgen u (by simp)
          rcases ihM hMg with ⟨ihA, ihB⟩
          rw [List.prod_append, List.prod_singleton]
          rcases hu with rfl | rfl | rfl
          · rw [ba2_mul_one_ctor]
            refine ⟨fun h => ?_, fun h => ?_⟩
            · rcases ihA h with ⟨p, hp, hpa, htail⟩
              refine ⟨p, by simp; omega, by simpa [List.getElem_append_left hp] using hpa, fun t ht hpt => ?_⟩
              by_cases htM : t < M.length
              · simpa [List.getElem_append_left htM] using htail t htM hpt
              · have htEq : t = M.length := by simp at ht; omega
                subst htEq; simp
            · rcases ihB h with ⟨p, hp, hpb, htail⟩
              refine ⟨p, by simp; omega, by simpa [List.getElem_append_left hp] using hpb, fun t ht hpt => ?_⟩
              by_cases htM : t < M.length
              · simpa [List.getElem_append_left htM] using htail t htM hpt
              · have htEq : t = M.length := by simp at ht; omega
                subst htEq; simp
          · refine ⟨fun _ => ⟨M.length, by simp, by simp, fun t ht hgt => by simp at ht; omega⟩,
              fun h => by rcases h with h | h; exact absurd h (ba2_mul_a_ne_b_ab M.prod).1; exact absurd h (ba2_mul_a_ne_b_ab M.prod).2⟩
          · refine ⟨fun h => by rcases h with h | h; exact absurd h (ba2_mul_b_ne_a_ba M.prod).1; exact absurd h (ba2_mul_b_ne_a_ba M.prod).2,
              fun _ => ⟨M.length, by simp, by simp, fun t ht hgt => by simp at ht; omega⟩⟩
      rcases hgg with rfl | rfl | rfl
      · rw [ba2_mul_one_ctor] at hprod; exact absurd hprod hL0
      · have hL_ab : L.prod = .a ∨ L.prod = .ba := by
          cases h : L.prod <;> simp_all [HMul.hMul, Mul.mul, BA2.mul]
        rcases (hlast L hgenL).1 hL_ab with ⟨p, hp, hpa, htail⟩
        refine ⟨p, L.length, by simp; omega, by simp, hp,
          Or.inl ⟨by simpa [List.getElem_append_left hp] using hpa, by simp⟩,
          fun t ht hpt htq => by simpa [List.getElem_append_left htq] using htail t htq hpt⟩
      · have hL_ba : L.prod = .b ∨ L.prod = .ab := by
          cases h : L.prod <;> simp_all [HMul.hMul, Mul.mul, BA2.mul]
        rcases (hlast L hgenL).2 hL_ba with ⟨p, hp, hpb, htail⟩
        refine ⟨p, L.length, by simp; omega, by simp, hp,
          Or.inr ⟨by simpa [List.getElem_append_left hp] using hpb, by simp⟩,
          fun t ht hpt htq => by simpa [List.getElem_append_left htq] using htail t htq hpt⟩

private lemma ba2_aua_ne_zero : ∀ u : BA2, BA2.a * u * BA2.a ≠ BA2.zero ↔ u = BA2.b := by decide

/-- **Lemma 6 (`TR01-005` Lemma 13 / `COUNTEREXAMPLE.md`):**
For every `n ≥ 5`, no `n`-input `BA_2`-program recognizes `PARITY_n` (or its complement). -/
theorem lemma6_ba2_not_parity (n : ℕ) (hn : 5 ≤ n)
    (ψ : MProgram BA2 Bool n) (F : Set BA2) :
    ¬ Recognizes ψ F (parityLang n) := by
  intro hrec
  -- Prove the slightly stronger statement handling both `parityLang n` and `(parityLang n)ᶜ`!
  suffices hboth : ∀ (W : PureProg n) (F₁ : Set BA2) (comp : Bool),
      Recognizes (pureToProg W) F₁ (if comp then (parityLang n)ᶜ else parityLang n) → False by
    have hL1 := lemma1_pure_literal_normal_form ψ
    exact hboth (toPureProg ψ) F false (fun z => by rw [hL1.2.1 z]; exact hrec z)
  intro W F₁ comp hW_rec
  -- Helper: flipping any bit `r` flips membership in `if comp then (parityLang n)ᶜ else parityLang n`!
  have hflip_mem : ∀ (x : Fin n → Bool) (r : Fin n),
      ((pureToProg W).eval (fun i => if i = r then !x r else x i) ∈ F₁) ↔
      ¬ ((pureToProg W).eval x ∈ F₁) := by
    intro x r
    rw [hW_rec, hW_rec]
    have hne := parity_flip_single x r
    cases comp <;> simp only [Bool.false_eq_true, ↓reduceIte, Set.mem_compl_iff, parityLang, Set.mem_ofPred_eq] <;> omega
  by_cases h0im : ∃ x₀ : Fin n → Bool, (pureToProg W).eval x₀ = .zero
  · -- **Subcase B: `0 ∈ im(W)`**
    rcases h0im with ⟨x₀, hx0⟩
    -- Flip inputs by `x₀` so WLOG `W'(0^n) = 0`!
    let W' := pureFlip x₀ W
    rcases parity_xor_mask_iff x₀ with ⟨fp, hfp⟩
    have hW'_rec : Recognizes (pureToProg W') F₁ (if xor comp fp then (parityLang n)ᶜ else parityLang n) := by
      intro x
      rw [pureFlip_eval, hW_rec]
      cases comp <;> simp only [Bool.false_eq_true, ↓reduceIte, Set.mem_compl_iff] <;>
        rw [hfp x] <;> cases fp <;> simp
    have hW'_zero : (pureToProg W').eval (fun _ => false) = .zero := by
      rw [pureFlip_eval]
      have : (fun i => xor false (x₀ i)) = x₀ := funext fun i => Bool.false_xor _
      rwa [this]
    -- Apply `ba2_zero_word_has_adj_pair` to `W'` on `0^n`!
    let L0 : List BA2 := W'.map (fun s => s.kind.evalBA2 false)
    have hL0_gen : ∀ g ∈ L0, g = .one ∨ g = .a ∨ g = .b := by
      intro g hg
      rcases List.mem_map.mp hg with ⟨s, _, rfl⟩
      cases s.kind <;> simp [LitKind.evalBA2]
    have hL0_prod : L0.prod = .zero := by
      have hL0_eq : L0 = (pureToProg W').map (fun ins => ins.2 false) := by
        simp [L0, pureToProg, PureStep.toInstr, List.map_map, Function.comp_def]
      rw [hL0_eq]; exact hW'_zero
    rcases ba2_zero_word_has_adj_pair L0 hL0_gen hL0_prod with ⟨p, q, hp, hq, hpq, hab, hmid1⟩
    have hpW : p < W'.length := by simpa [L0] using hp
    have hqW : q < W'.length := by simpa [L0] using hq
    -- WLOG `L0[p] = L0[q] = .a` (if `.b`, apply `pureSwap`!)
    suffices hCaseA : ∀ (W₂ : PureProg n) (F₂ : Set BA2) (comp₂ : Bool)
        (p q : ℕ) (hp : p < W₂.length) (hq : q < W₂.length),
        p < q →
        Recognizes (pureToProg W₂) F₂ (if comp₂ then (parityLang n)ᶜ else parityLang n) →
        (pureToProg W₂).eval (fun _ => false) = .zero →
        (W₂[p]'hp).kind.evalBA2 false = .a →
        (W₂[q]'hq).kind.evalBA2 false = .a →
        (∀ (t : ℕ) (ht : t < W₂.length), p < t → t < q → (W₂[t]'ht).kind.evalBA2 false = .one) →
        False by
      rcases hab with ⟨hpa, hqa⟩ | ⟨hpb, hqb⟩
      · exact hCaseA W' F₁ (xor comp fp) p q hpW hqW hpq hW'_rec hW'_zero
          (by simpa [L0] using hpa) (by simpa [L0] using hqa)
          (fun t ht hpt htq => by
            have h := hmid1 t (by simpa [L0] using ht) hpt htq
            simpa [L0, List.getElem_map] using h)
      · refine hCaseA (pureSwap W') (BA2.swap '' F₁) (xor comp fp) p q
          (by rw [pureSwap_length]; exact hpW) (by rw [pureSwap_length]; exact hqW) hpq ?_ ?_ ?_ ?_ ?_
        · intro x; rw [pureSwap_eval]
          constructor
          · rintro ⟨y, hyF, hyEq⟩
            have hEq : (pureToProg W').eval x = y := by
              have := congrArg BA2.swap hyEq; simpa [BA2.swap_invol] using this.symm
            exact (hW'_rec x).mp (hEq ▸ hyF)
          · intro hx; exact ⟨(pureToProg W').eval x, (hW'_rec x).mpr hx, rfl⟩
        · rw [pureSwap_eval, hW'_zero]; rfl
        · simp [pureSwap, LitKind.evalBA2_neg]; rw [show (W'[p]'hpW).kind.evalBA2 false = .b by simpa [L0] using hpb]; rfl
        · simp [pureSwap, LitKind.evalBA2_neg]; rw [show (W'[q]'hqW).kind.evalBA2 false = .b by simpa [L0] using hqb]; rfl
        · intro t ht hpt htq
          have ht' : t < W'.length := by simpa [pureSwap_length] using ht
          simp [pureSwap, LitKind.evalBA2_neg]
          have h := hmid1 t (by simpa [L0] using ht') hpt htq
          rw [show (W'[t]'ht').kind.evalBA2 false = .one by simpa [L0, List.getElem_map] using h]; rfl
    clear W' hW'_rec hW'_zero L0 hL0_gen hL0_prod p q hp hq hpq hab hmid1 hpW hqW
    intro W₂ F₂ comp₂ p q hp hq hpq hW2_rec hW2_0 hpa hqa hmid1
    -- Split `W₂ = pref ++ [W₂[p]] ++ mid ++ [W₂[q]] ++ suf`!
    let pref := W₂.take p
    let mid := (W₂.drop (p + 1)).take (q - p - 1)
    let suf := W₂.drop (q + 1)
    have hW2_split : W₂ = pref ++ [W₂[p]'hp] ++ mid ++ [W₂[q]'hq] ++ suf := by
      have h1 : W₂ = pref ++ W₂.drop p := (List.take_append_drop p W₂).symm
      have h2 : W₂.drop p = [W₂[p]'hp] ++ W₂.drop (p + 1) := by
        rw [List.singleton_append]; exact List.drop_eq_getElem_cons hp
      have h3 : W₂.drop (p + 1) = mid ++ (W₂.drop (p + 1)).drop (q - p - 1) :=
        (List.take_append_drop (q - p - 1) (W₂.drop (p + 1))).symm
      have h4 : (W₂.drop (p + 1)).drop (q - p - 1) = W₂.drop q := by
        rw [List.drop_drop, show p + 1 + (q - p - 1) = q by omega]
      have h5 : W₂.drop q = [W₂[q]'hq] ++ suf := by
        rw [List.singleton_append]; exact List.drop_eq_getElem_cons hq
      conv_lhs => rw [h1, h2, h3, h4, h5]
      simp [List.append_assoc]
    -- Every step in `mid` evaluates to `.one` on `0^n`, so `prefixSum mid mid.length (fun _ => false) = 0`!
    have hmid_const0 : prefixConst mid mid.length = 0 := by
      have h0 : prefixSum mid mid.length (fun _ => false) = 0 := by
        apply prefixSum_all_zero_steps mid (fun _ => false) _ mid.length le_rfl
        intro s hs
        rcases List.mem_iff_getElem.mp hs with ⟨k, hk, rfl⟩
        have hk_lt : k < q - p - 1 := by simp [mid] at hk; omega
        have ht_lt : p + 1 + k < W₂.length := by omega
        have heq : mid[k]'hk = W₂[p + 1 + k]'ht_lt := by
          simp [mid]
        rw [heq]
        have h1 := hmid1 (p + 1 + k) ht_lt (by omega) (by omega)
        simp [PureStep.delta, h1, ba2Sigma]
      rw [prefixSum_eq_affEval] at h0
      simpa [affEval, bitInt] using h0
    -- For every `r ∉ {W₂[p].idx, W₂[q].idx}`, weight-1 vector `e_r` forces `prefixWeight mid mid.length r = -1`!
    let jp := (W₂[p]'hp).idx
    let jq := (W₂[q]'hq).idx
    have halpha : ∀ r : Fin n, r ≠ jp → r ≠ jq → prefixWeight mid mid.length r = -1 := by
      intro r hrp hrq
      let er : Fin n → Bool := fun i => decide (i = r)
      -- `er` has odd parity (`wt = 1`), `0^n` has even parity (`wt = 0`), so `(pureToProg W₂).eval er ≠ .zero`!
      have her_par : er ∈ parityLang n := by
        have hfilt : Finset.univ.filter (fun i : Fin n => er i = true) = {r} := by
          ext i; simp [er]
        simp [parityLang, hfilt]
      have h0_par : (fun _ : Fin n => false) ∉ parityLang n := by
        simp [parityLang]
      have her_ne0 : (pureToProg W₂).eval er ≠ .zero := by
        intro heq
        have hiff : (er ∈ if comp₂ then (parityLang n)ᶜ else parityLang n) ↔
            ((fun _ : Fin n => false) ∈ if comp₂ then (parityLang n)ᶜ else parityLang n) := by
          rw [← hW2_rec er, ← hW2_rec (fun _ => false), heq, hW2_0]
        cases comp₂ <;> simp [her_par, h0_par] at hiff
      -- Expand `(pureToProg W₂).eval er` using `hW2_split`!
      have hsplit_ev : (pureToProg W₂).eval er =
          (pureToProg pref).eval er * BA2.a * (pureToProg mid).eval er * BA2.a * (pureToProg suf).eval er := by
        conv_lhs => rw [hW2_split]
        simp only [pureToProg_append, MProgram.eval_append, pureToProg_cons, pureToProg_nil,
          MProgram.eval_cons, MProgram.eval_nil, mul_one, PureStep.toInstr]
        have herp : er jp = false := by simp [er, Ne.symm hrp]
        have herq : er jq = false := by simp [er, Ne.symm hrq]
        change _ * (W₂[p]'hp).kind.evalBA2 (er jp) * _ * (W₂[q]'hq).kind.evalBA2 (er jq) * _ = _
        rw [herp, herq, hpa, hqa]
      have haua : BA2.a * (pureToProg mid).eval er * BA2.a ≠ .zero := by
        intro h0
        apply her_ne0
        rw [hsplit_ev]
        have : (pureToProg pref).eval er * BA2.a * (pureToProg mid).eval er * BA2.a =
            (pureToProg pref).eval er * (BA2.a * (pureToProg mid).eval er * BA2.a) := by
          simp [mul_assoc]
        rw [this, h0, ba2_mul_zero, ba2_zero_mul]
      have hmid_b : (pureToProg mid).eval er = .b := (ba2_aua_ne_zero _).mp haua
      have hPm1 : prefixSum mid mid.length er = -1 :=
        ((lemma1_prefix_sum_char mid er).2.2.2.1.mp hmid_b).2.2
      rw [prefixSum_eq_affEval, affEval, hmid_const0, add_zero] at hPm1
      have hsum : (∑ i : Fin n, prefixWeight mid mid.length i * bitInt (er i)) = prefixWeight mid mid.length r := by
        rw [Finset.sum_eq_single r]
        · simp [er, bitInt]
        · intro i _ hir; simp [er, hir, bitInt]
        · intro habs; exact absurd (Finset.mem_univ r) habs
      rwa [hsum] at hPm1
    -- Since `n ≥ 5`, `(Finset.univ \ {jp, jq}).card ≥ 3`, so pick 3 distinct `r1, r2, r3 ∉ {jp, jq}`!
    have hrem : 3 ≤ (Finset.univ \ ({jp, jq} : Finset (Fin n))).card := by
      have h1 : ({jp, jq} : Finset (Fin n)).card ≤ 2 := Finset.card_le_two
      have h2 := Finset.card_sdiff_add_card_inter Finset.univ ({jp, jq} : Finset (Fin n))
      simp at h2; omega
    rcases Finset.exists_subset_card_eq hrem with ⟨T3, hT3sub, hT3card⟩
    rcases Finset.card_eq_three.mp hT3card with ⟨r1, r2, r3, h12, h13, h23, rfl⟩
    have hr1 : r1 ≠ jp ∧ r1 ≠ jq := by
      have := hT3sub (by simp : r1 ∈ ({r1, r2, r3} : Finset (Fin n)))
      simp at this; exact this
    have hr2 : r2 ≠ jp ∧ r2 ≠ jq := by
      have := hT3sub (by simp : r2 ∈ ({r1, r2, r3} : Finset (Fin n)))
      simp at this; exact this
    have hr3 : r3 ≠ jp ∧ r3 ≠ jq := by
      have := hT3sub (by simp : r3 ∈ ({r1, r2, r3} : Finset (Fin n)))
      simp at this; exact this
    let z3 : Fin n → Bool := fun i => decide (i ∈ ({r1, r2, r3} : Finset (Fin n)))
    -- `z3` has odd parity (`wt = 3`), yet `ΔP(z3) = -3`, forcing `(pureToProg mid).eval z3 = .zero`!
    have hz3_par : z3 ∈ parityLang n := by
      have hfilt : Finset.univ.filter (fun i : Fin n => z3 i = true) = {r1, r2, r3} := by
        ext i; simp [z3]
      simp [parityLang, hfilt, hT3card]
    have hP3 : prefixSum mid mid.length z3 = -3 := by
      rw [prefixSum_eq_affEval, affEval, hmid_const0, add_zero]
      have hsum1 : (∑ i : Fin n, prefixWeight mid mid.length i * bitInt (z3 i)) =
          ∑ i ∈ ({r1, r2, r3} : Finset (Fin n)), prefixWeight mid mid.length i * bitInt (z3 i) := by
        symm
        refine Finset.sum_subset (Finset.subset_univ _) fun i _ hni => ?_
        dsimp only [z3]
        rw [decide_eq_false hni]
        simp [bitInt]
      have hsum2 : (∑ i ∈ ({r1, r2, r3} : Finset (Fin n)), prefixWeight mid mid.length i * bitInt (z3 i)) =
          ∑ i ∈ ({r1, r2, r3} : Finset (Fin n)), prefixWeight mid mid.length i :=
        Finset.sum_congr rfl fun i hi => by
          dsimp only [z3]
          rw [decide_eq_true hi]
          simp [bitInt]
      rw [hsum1, hsum2, Finset.sum_insert (by simp [h12, h13]), Finset.sum_pair h23,
        halpha r1 hr1.1 hr1.2, halpha r2 hr2.1 hr2.2, halpha r3 hr3.1 hr3.2]
      norm_num
    have hmid_z3_0 : (pureToProg mid).eval z3 = .zero := by
      have hchar := lemma1_prefix_sum_char mid z3
      dsimp only at hchar
      apply hchar.2.2.2.2.2.mpr
      exact ⟨fun hp => by have := (hp mid.length le_rfl).1; omega,
             fun hn => by have := (hn mid.length le_rfl).1; omega⟩
    have hW2_z3_0 : (pureToProg W₂).eval z3 = .zero := by
      conv_lhs => rw [hW2_split]
      simp only [pureToProg_append, MProgram.eval_append, hmid_z3_0, ba2_mul_zero, ba2_zero_mul]
    have h0_par : (fun _ : Fin n => false) ∉ parityLang n := by simp [parityLang]
    have hiff : (z3 ∈ if comp₂ then (parityLang n)ᶜ else parityLang n) ↔
        ((fun _ : Fin n => false) ∈ if comp₂ then (parityLang n)ᶜ else parityLang n) := by
      rw [← hW2_rec z3, ← hW2_rec (fun _ => false), hW2_z3_0, hW2_0]
    cases comp₂ <;> simp [hz3_par, h0_par] at hiff
  · -- **Subcase A: `0 ∉ im(W)`**
    push Not at h0im
    -- First `W` must be nonempty (otherwise constant, contradicting `hflip_mem`).
    cases hW : W with
    | nil =>
      have := hflip_mem (fun _ => false) ⟨0, by omega⟩
      simp [hW] at this
    | cons s₁ rest =>
      -- WLOG `s₁.kind = .posVar` (flip `s₁.idx` if `.posNot`/`.negNot`, swap `BA2` if `.negVar`/`.negNot`)!
      suffices hSubA : ∀ (W₂ : PureProg n) (F₂ : Set BA2) (comp₂ : Bool) (j₁ : Fin n) (rest₂ : PureProg n),
          W₂ = ⟨j₁, .posVar⟩ :: rest₂ →
          (∀ x, (pureToProg W₂).eval x ≠ .zero) →
          Recognizes (pureToProg W₂) F₂ (if comp₂ then (parityLang n)ᶜ else parityLang n) →
          False by
        -- Normalize `s₁.kind` in 4 cases:
        let flipj1 : Fin n → Bool := fun i => decide (i = s₁.idx)
        have hflip_W : ∀ (W' : PureProg n) (c' : Bool),
            (∀ x, (pureToProg W').eval x ≠ .zero) →
            Recognizes (pureToProg W') F₁ (if c' then (parityLang n)ᶜ else parityLang n) →
            (∃ r, W' = ⟨s₁.idx, .posVar⟩ :: r ∨ W' = ⟨s₁.idx, .negVar⟩ :: r) → False := by
          rintro W' c' hne0' hrec' ⟨r, hpos | hneg⟩
          · exact hSubA W' F₁ c' s₁.idx r hpos hne0' hrec'
          · refine hSubA (pureSwap W') (BA2.swap '' F₁) c' s₁.idx (pureSwap r)
              (by simp [hneg, pureSwap, LitKind.neg]) (fun x => by
                rw [pureSwap_eval]; intro h0
                apply hne0' x
                have h := congrArg BA2.swap h0
                rw [BA2.swap_invol] at h
                exact h) ?_
            intro x; rw [pureSwap_eval]
            constructor
            · rintro ⟨y, hyF, hyEq⟩
              have hEq : (pureToProg W').eval x = y := by
                have := congrArg BA2.swap hyEq; simpa [BA2.swap_invol] using this.symm
              exact (hrec' x).mp (hEq ▸ hyF)
            · intro hx; exact ⟨(pureToProg W').eval x, (hrec' x).mpr hx, rfl⟩
        cases hk : s₁.kind
        · exact hflip_W (s₁ :: rest) comp (by rwa [← hW]) (by rwa [← hW]) ⟨rest, Or.inl (by cases s₁; simp at hk; subst hk; rfl)⟩
        · exact hflip_W (s₁ :: rest) comp (by rwa [← hW]) (by rwa [← hW]) ⟨rest, Or.inr (by cases s₁; simp at hk; subst hk; rfl)⟩
        · rcases parity_xor_mask_iff flipj1 with ⟨fp, hfp⟩
          apply hflip_W (pureFlip flipj1 (s₁ :: rest)) (xor comp fp)
            (fun x => by rw [pureFlip_eval, ← hW]; exact h0im _)
            (fun x => by
              rw [pureFlip_eval, ← hW, hW_rec]
              cases comp <;> simp only [Bool.false_eq_true, ↓reduceIte, Set.mem_compl_iff] <;>
                rw [hfp x] <;> cases fp <;> simp)
          exact ⟨pureFlip flipj1 rest, Or.inl (by simp [pureFlip, flipj1, hk, LitKind.flipBit])⟩
        · rcases parity_xor_mask_iff flipj1 with ⟨fp, hfp⟩
          apply hflip_W (pureFlip flipj1 (s₁ :: rest)) (xor comp fp)
            (fun x => by rw [pureFlip_eval, ← hW]; exact h0im _)
            (fun x => by
              rw [pureFlip_eval, ← hW, hW_rec]
              cases comp <;> simp only [Bool.false_eq_true, ↓reduceIte, Set.mem_compl_iff] <;>
                rw [hfp x] <;> cases fp <;> simp)
          exact ⟨pureFlip flipj1 rest, Or.inr (by simp [pureFlip, flipj1, hk, LitKind.flipBit])⟩
      -- Prove `hSubA` on `H = {x | x j₁ = true}`!
      intro W₂ F₂ comp₂ j₁ rest₂ hW2_eq hne0 hW2_rec
      -- For every `x` with `x j₁ = true`, `W₂(x) ∈ {.a, .ab}` and `0 ≤ prefixSum W₂ W₂.length x ≤ 1`!
      have hH_eval : ∀ x : Fin n → Bool, x j₁ = true →
          ((pureToProg W₂).eval x = .a ↔ prefixSum W₂ W₂.length x = 1) ∧
          ((pureToProg W₂).eval x = .ab ↔ prefixSum W₂ W₂.length x = 0) ∧
          (0 ≤ prefixSum W₂ W₂.length x ∧ prefixSum W₂ W₂.length x ≤ 1) ∧
          ((pureToProg W₂).eval x = .a ∨ (pureToProg W₂).eval x = .ab) := by
        intro x hxj1
        have hchar := lemma1_prefix_sum_char W₂ x
        dsimp only at hchar
        have hP1 : prefixSum W₂ 1 x = 1 := by
          simp [hW2_eq, prefixSum, PureStep.delta, LitKind.evalBA2, hxj1, ba2Sigma]
        have h1le : 1 ≤ W₂.length := by simp [hW2_eq]
        have hne1 : (pureToProg W₂).eval x ≠ .one := fun h1 => by
          have := hchar.1.mp h1 ⟨j₁, .posVar⟩ (by simp [hW2_eq])
          simp [LitKind.evalBA2, hxj1] at this
        have hneb : (pureToProg W₂).eval x ≠ .b := fun hb => by
          have := (hchar.2.2.2.1.mp hb).2.1 1 h1le; omega
        have hneba : (pureToProg W₂).eval x ≠ .ba := fun hba => by
          have := (hchar.2.2.2.2.1.mp hba).2.1 1 h1le; omega
        have haab : (pureToProg W₂).eval x = .a ∨ (pureToProg W₂).eval x = .ab := by
          cases hv : (pureToProg W₂).eval x
          · exact absurd hv hne1
          · exact Or.inl rfl
          · exact absurd hv hneb
          · exact Or.inr rfl
          · exact absurd hv hneba
          · exact absurd hv (hne0 x)
        have hpos : ∀ t ≤ W₂.length, 0 ≤ prefixSum W₂ t x ∧ prefixSum W₂ t x ≤ 1 := by
          rcases haab with ha | hab
          · exact (hchar.2.1.mp ha).2.1
          · exact (hchar.2.2.1.mp hab).2.1
        have hnotall : ¬ (∀ s ∈ W₂, s.kind.evalBA2 (x s.idx) = .one) := fun h => hne1 (hchar.1.mpr h)
        exact ⟨⟨fun ha => (hchar.2.1.mp ha).2.2, fun h1 => hchar.2.1.mpr ⟨hnotall, hpos, h1⟩⟩,
               ⟨fun hab => (hchar.2.2.1.mp hab).2.2, fun h0 => hchar.2.2.1.mpr ⟨hnotall, hpos, h0⟩⟩,
               hpos W₂.length le_rfl, haab⟩
      -- Restrict `prefixWeight W₂ W₂.length` to coordinates `≠ j₁`: its `ℓ₁`-norm is `≤ 1`!
      let w0 : Fin n → ℤ := fun i => if i = j₁ then 0 else prefixWeight W₂ W₂.length i
      let c0 : ℤ := prefixWeight W₂ W₂.length j₁ + prefixConst W₂ W₂.length
      have haff_H : ∀ x : Fin n → Bool, x j₁ = true → prefixSum W₂ W₂.length x = affEval w0 c0 x := by
        intro x hxj1
        rw [prefixSum_eq_affEval]
        unfold affEval
        have hsplit : (∑ i : Fin n, prefixWeight W₂ W₂.length i * bitInt (x i)) =
            prefixWeight W₂ W₂.length j₁ + ∑ i : Fin n, w0 i * bitInt (x i) := by
          have hterm : (∑ i : Fin n, if i = j₁ then prefixWeight W₂ W₂.length j₁ else 0) =
              prefixWeight W₂ W₂.length j₁ := by simp
          rw [← hterm, ← Finset.sum_add_distrib]
          refine Finset.sum_congr rfl fun i _ => ?_
          by_cases hij : i = j₁
          · subst hij; simp [w0, hxj1, bitInt]
          · simp [w0, hij]
        rw [hsplit]; dsimp [c0]; ring
      have hl1_w0 : l1Norm w0 ≤ 1 := by
        apply affEval_range_le_one_imp_l1_le_one w0 c0
        intro y
        let y' : Fin n → Bool := fun i => if i = j₁ then true else y i
        have hy' : affEval w0 c0 y = affEval w0 c0 y' := by
          unfold affEval; congr 1
          refine Finset.sum_congr rfl fun i _ => ?_
          by_cases hij : i = j₁
          · subst hij; simp [w0]
          · simp [y', hij]
        rw [hy', ← haff_H y' (by simp [y'])]
        exact (hH_eval y' (by simp [y'])).2.2.1
      -- Since `l1Norm w0 ≤ 1` and `n ≥ 5`, there exists `r ≠ j₁` with `w0 r = 0`!
      have hex_r : ∃ r : Fin n, r ≠ j₁ ∧ w0 r = 0 := by
        by_contra hall
        push Not at hall
        have hge : n - 1 ≤ l1Norm w0 := by
          have hsub : (Finset.univ.erase j₁ : Finset (Fin n)) ⊆ Finset.univ := Finset.subset_univ _
          calc n - 1 = (Finset.univ.erase j₁ : Finset (Fin n)).card := by simp
            _ = ∑ _i ∈ Finset.univ.erase j₁, 1 := by simp
            _ ≤ ∑ i ∈ Finset.univ.erase j₁, (w0 i).natAbs := by
                refine Finset.sum_le_sum fun i hi => ?_
                exact Int.natAbs_pos.mpr (hall i (Finset.mem_erase.mp hi).1)
            _ ≤ l1Norm w0 := Finset.sum_le_sum_of_subset hsub
        omega
      rcases hex_r with ⟨r, hrne, hwr0⟩
      -- Flipping bit `r` on `x := fun i => decide (i = j₁)` leaves `prefixSum W₂ W₂.length` and hence `W₂(x)` unchanged!
      let x : Fin n → Bool := fun i => decide (i = j₁)
      let x' : Fin n → Bool := fun i => if i = r then !x r else x i
      have hxj1 : x j₁ = true := by simp [x]
      have hx'j1 : x' j₁ = true := by simp [x', Ne.symm hrne, hxj1]
      have hP_eq : prefixSum W₂ W₂.length x' = prefixSum W₂ W₂.length x := by
        rw [haff_H x' hx'j1, haff_H x hxj1]
        unfold affEval; congr 1
        refine Finset.sum_congr rfl fun i _ => ?_
        by_cases hir : i = r
        · subst hir; simp [hwr0]
        · simp [x', hir]
      have heval_eq : (pureToProg W₂).eval x' = (pureToProg W₂).eval x := by
        rcases (hH_eval x hxj1).2.2.2 with ha | hab
        · exact ((hH_eval x' hx'j1).1.mpr (hP_eq.trans ((hH_eval x hxj1).1.mp ha))).trans ha.symm
        · exact ((hH_eval x' hx'j1).2.1.mpr (hP_eq.trans ((hH_eval x hxj1).2.1.mp hab))).trans hab.symm
      have hne_par := parity_flip_single x r
      have h1 := hW2_rec x
      have h2 := hW2_rec x'
      rw [heval_eq] at h2
      have hiff := h1.symm.trans h2
      dsimp only [x'] at hiff
      cases comp₂ <;> simp only [Bool.false_eq_true, ↓reduceIte, Set.mem_compl_iff, parityLang, Set.mem_ofPred_eq] at hiff <;> omega

/-- **Lemma 6 Corollary (`TR01-005` Lemma 13):** `BA_2` is NOT universal over `Bool` (nor over any alphabet `|A| ≥ 2`). -/
theorem lemma6_ba2_not_universal : ¬ IsUniversal BA2 Bool := by
  intro huniv
  rcases huniv 5 (parityLang 5) with ⟨φ, F, hrec⟩
  exact lemma6_ba2_not_parity 5 le_rfl φ F hrec

theorem lemma6_ba2_not_universal_any_alphabet {A : Type} [DecidableEq A]
    (a₀ a₁ : A) (hne : a₀ ≠ a₁) : ¬ IsUniversal BA2 A := by
  intro huniv
  apply lemma6_ba2_not_universal
  intro N L
  let LA : Set (Fin N → A) := {zA | (fun i => decide (zA i = a₁)) ∈ L}
  rcases huniv N LA with ⟨φA, F, hrec⟩
  let φB : MProgram BA2 Bool N := φA.map (fun ins => (ins.1, fun b => ins.2 (if b then a₁ else a₀)))
  refine ⟨φB, F, fun z => ?_⟩
  let zA : Fin N → A := fun i => if z i then a₁ else a₀
  have hev : φB.eval z = φA.eval zA := by
    clear hrec
    induction φA with
    | nil => rfl
    | cons ins rest ih =>
      simp only [φB, List.map_cons, MProgram.eval_cons] at ih ⊢
      rw [ih]
  have hdec : (fun i => decide (zA i = a₁)) = z := by
    funext i; cases hzi : z i <;> simp [zA, hzi, hne]
  rw [hev, hrec zA]
  simp [LA, hdec]

end Lemma6

/-! ## Section 8: Unconditional `TR01-005` Theorem 14 (`HasPLP (U_1 ∘ C_2)`) and Corollaries 2–3 -/

section Theorem14AndCorollaries

/-- Binary GF(2) inner product on `Fin d → Bool`, defined by structural recursion on `d`. -/
private def dot2 : ∀ {d : ℕ}, (Fin d → Bool) → (Fin d → Bool) → Bool
  | 0, _, _ => false
  | _ + 1, v, x => xor (v 0 && x 0) (dot2 (fun j => v j.succ) (fun j => x j.succ))

private lemma xor_and_distrib5 :
    ∀ a b c d e : Bool,
      xor ((xor a b) && c) (xor d e) = xor (xor (a && c) d) (xor (b && c) e) := by
  decide

private lemma dot2_xor_left :
    ∀ {d : ℕ} (u v x : Fin d → Bool),
      dot2 (fun i => xor (u i) (v i)) x = xor (dot2 u x) (dot2 v x)
  | 0, _, _, _ => rfl
  | _ + 1, u, v, x => by
    simp only [dot2]
    rw [dot2_xor_left (fun j => u j.succ) (fun j => v j.succ) (fun j => x j.succ)]
    exact xor_and_distrib5 _ _ _ _ _

private lemma dot2_false_left :
    ∀ {d : ℕ} (x : Fin d → Bool), dot2 (fun _ => false) x = false
  | 0, _ => rfl
  | _ + 1, x => by simp [dot2, dot2_false_left]

private lemma dot2_eq_card_mod2 :
    ∀ {d : ℕ} (u x : Fin d → Bool),
      dot2 u x = decide ((Finset.univ.filter (fun k : Fin d => u k = true ∧ x k = true)).card % 2 = 1)
  | 0, _, _ => rfl
  | d + 1, u, x => by
    let S : Finset (Fin (d + 1)) := Finset.univ.filter (fun k => u k = true ∧ x k = true)
    let St : Finset (Fin d) := Finset.univ.filter (fun j => u j.succ = true ∧ x j.succ = true)
    have hsplit : S = (if u 0 = true ∧ x 0 = true then {0} else ∅) ∪ St.image Fin.succ := by
      ext k
      refine Fin.cases ?_ ?_ k
      · simp only [S, St, Finset.mem_union, Finset.mem_filter, Finset.mem_univ, true_and,
          Finset.mem_image, Fin.succ_ne_zero, and_false, exists_false, or_false]
        split_ifs with h <;> simp [h]
      · intro j
        simp only [S, St, Finset.mem_union, Finset.mem_filter, Finset.mem_univ, true_and,
          Finset.mem_image, Fin.succ_inj, exists_eq_right]
        split_ifs <;> simp [Fin.succ_ne_zero]
    have hdisj : Disjoint (if u 0 = true ∧ x 0 = true then ({0} : Finset (Fin (d + 1))) else ∅)
        (St.image Fin.succ) := by
      split_ifs
      · simp [Finset.disjoint_singleton_left]
      · exact Finset.disjoint_empty_left _
    have hcard : S.card = (if u 0 = true ∧ x 0 = true then 1 else 0) + St.card := by
      rw [hsplit, Finset.card_union_of_disjoint hdisj, Finset.card_image_of_injective _ (Fin.succ_injective d)]
      split_ifs <;> simp
    have ih := dot2_eq_card_mod2 (fun j => u j.succ) (fun j => x j.succ)
    change xor (u 0 && x 0) (dot2 (fun j => u j.succ) (fun j => x j.succ)) = decide (S.card % 2 = 1)
    rw [ih, hcard]
    cases hu0 : u 0 <;> cases hx0 : x 0
    · simp [St]
    · simp [St]
    · simp [St]
    · simp only [Bool.true_and, and_self, ↓reduceIte, Bool.true_xor]
      change (!decide (St.card % 2 = 1)) = decide ((1 + St.card) % 2 = 1)
      cases hmod : decide (St.card % 2 = 1)
      · have h1 : St.card % 2 ≠ 1 := by simpa using hmod
        have h2 : (1 + St.card) % 2 = 1 := by omega
        exact (decide_eq_true h2).symm
      · have h1 : St.card % 2 = 1 := by simpa using hmod
        have h2 : (1 + St.card) % 2 ≠ 1 := by omega
        exact (decide_eq_false h2).symm

private lemma dot2_eq_of_unique_support {d : ℕ} (u x : Fin d → Bool) (k₀ : Fin d)
    (hother : ∀ k : Fin d, k ≠ k₀ → (u k && x k) = false) :
    dot2 u x = (u k₀ && x k₀) := by
  rw [dot2_eq_card_mod2]
  by_cases hk : u k₀ = true ∧ x k₀ = true
  · have hfilt : Finset.univ.filter (fun k : Fin d => u k = true ∧ x k = true) = {k₀} := by
      ext k
      simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_singleton]
      constructor
      · intro ⟨hu, hx⟩
        by_contra hne
        have := hother k hne
        simp [hu, hx] at this
      · rintro rfl; exact hk
    rw [hfilt, Finset.card_singleton, hk.1, hk.2]; rfl
  · have hfilt : Finset.univ.filter (fun k : Fin d => u k = true ∧ x k = true) = ∅ := by
      ext k
      simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.notMem_empty, iff_false]
      intro ⟨hu, hx⟩
      by_cases heq : k = k₀
      · subst heq; exact hk ⟨hu, hx⟩
      · have := hother k heq; simp [hu, hx] at this
    rw [hfilt, Finset.card_empty]
    cases hu : u k₀ <;> cases hx : x k₀ <;> simp_all

/-- Elementary GF(2) Gaussian elimination: every finite set `D ⊆ GF(2)^d` contains a subset
`B ⊆ D` of size `|B| ≤ d` with the same orthogonal complement `{x | ∀ v ∈ D, ⟨v, x⟩ = 0}`. -/
private lemma gf2_spanning_subset :
    ∀ {d : ℕ} (D : Finset (Fin d → Bool)),
      ∃ B ⊆ D, B.card ≤ d ∧
        ∀ x : Fin d → Bool, (∀ v ∈ B, dot2 v x = false) → ∀ v ∈ D, dot2 v x = false
  | 0, _ => ⟨∅, Finset.empty_subset _, by simp, fun _ _ _ _ => rfl⟩
  | d + 1, D => by
    classical
    by_cases h0 : ∀ v ∈ D, v 0 = false
    · let tail (v : Fin (d + 1) → Bool) : Fin d → Bool := fun j => v j.succ
      rcases gf2_spanning_subset (D.image tail) with ⟨Bt, hBt_sub, hBt_card, hBt_span⟩
      have hpre : ∀ u ∈ Bt, ∃ v ∈ D, tail v = u := fun u hu => Finset.mem_image.mp (hBt_sub hu)
      let pick (u : Fin d → Bool) : Fin (d + 1) → Bool :=
        if h : u ∈ Bt then (hpre u h).choose else fun _ => false
      let B : Finset (Fin (d + 1) → Bool) := Bt.image pick
      refine ⟨B, ?_, ?_, ?_⟩
      · intro v hv
        rcases Finset.mem_image.mp hv with ⟨u, hu, rfl⟩
        simp only [pick, hu, ↓reduceDIte]
        exact (hpre u hu).choose_spec.1
      · calc B.card ≤ Bt.card := Finset.card_image_le
          _ ≤ d := hBt_card
          _ ≤ d + 1 := Nat.le_succ d
      · intro x hBx v hv
        have ht_x : ∀ u ∈ Bt, dot2 u (tail x) = false := by
          intro u hu
          have hmem : pick u ∈ B := Finset.mem_image_of_mem pick hu
          have hD : pick u ∈ D := by
            simp only [pick, hu, ↓reduceDIte]; exact (hpre u hu).choose_spec.1
          have htail_eq : tail (pick u) = u := by
            simp only [pick, hu, ↓reduceDIte]; exact (hpre u hu).choose_spec.2
          have hzero := hBx (pick u) hmem
          have hp0 := h0 (pick u) hD
          change xor (pick u 0 && x 0) (dot2 (tail (pick u)) (tail x)) = false at hzero
          simpa [hp0, htail_eq] using hzero
        have hdv := hBt_span (tail x) ht_x (tail v) (Finset.mem_image_of_mem tail hv)
        change xor (v 0 && x 0) (dot2 (tail v) (tail x)) = false
        simp [h0 v hv, hdv]
    · push Not at h0
      rcases h0 with ⟨p, hpD, hp0_ne⟩
      have hp0 : p 0 = true := by cases h : p 0 <;> simp_all
      let tail (v : Fin (d + 1) → Bool) : Fin d → Bool := fun j => v j.succ
      let elim (v : Fin (d + 1) → Bool) : Fin d → Bool :=
        fun j => if v 0 then xor (v j.succ) (p j.succ) else v j.succ
      rcases gf2_spanning_subset (D.image elim) with ⟨Bt, hBt_sub, hBt_card, hBt_span⟩
      have hpre : ∀ u ∈ Bt, ∃ v ∈ D, elim v = u := fun u hu => Finset.mem_image.mp (hBt_sub hu)
      let pick (u : Fin d → Bool) : Fin (d + 1) → Bool :=
        if h : u ∈ Bt then (hpre u h).choose else p
      let B : Finset (Fin (d + 1) → Bool) := insert p (Bt.image pick)
      refine ⟨B, ?_, ?_, ?_⟩
      · intro v hv
        rcases Finset.mem_insert.mp hv with rfl | hv'
        · exact hpD
        · rcases Finset.mem_image.mp hv' with ⟨u, hu, rfl⟩
          simp only [pick, hu, ↓reduceDIte]
          exact (hpre u hu).choose_spec.1
      · calc B.card ≤ (Bt.image pick).card + 1 := Finset.card_insert_le _ _
          _ ≤ Bt.card + 1 := Nat.add_le_add_right Finset.card_image_le 1
          _ ≤ d + 1 := Nat.add_le_add_right hBt_card 1
      · intro x hBx v hv
        have hpx : dot2 p x = false := hBx p (Finset.mem_insert_self _ _)
        have htp_eq : dot2 (tail p) (tail x) = x 0 := by
          change xor (p 0 && x 0) (dot2 (tail p) (tail x)) = false at hpx
          rw [hp0, Bool.true_and] at hpx
          cases hx0 : x 0 <;> cases hd : dot2 (tail p) (tail x) <;> simp_all
        have helim_eq : ∀ w : Fin (d + 1) → Bool, dot2 (elim w) (tail x) = dot2 w x := by
          intro w
          change dot2 (elim w) (tail x) = xor (w 0 && x 0) (dot2 (tail w) (tail x))
          cases hw0 : w 0
          · have : elim w = tail w := funext fun j => by simp [elim, hw0, tail]
            rw [this]; simp
          · have : elim w = fun j => xor (tail w j) (tail p j) := funext fun j => by simp [elim, hw0, tail]
            rw [this, dot2_xor_left, htp_eq, Bool.true_and, Bool.xor_comm]
        have ht_x : ∀ u ∈ Bt, dot2 u (tail x) = false := by
          intro u hu
          have hmem : pick u ∈ B := Finset.mem_insert_of_mem (Finset.mem_image_of_mem pick hu)
          have helim_u : elim (pick u) = u := by
            simp only [pick, hu, ↓reduceDIte]; exact (hpre u hu).choose_spec.2
          rw [← helim_u, helim_eq (pick u)]
          exact hBx (pick u) hmem
        rw [← helim_eq v]
        exact hBt_span (tail x) ht_x (elim v) (Finset.mem_image_of_mem elim hv)

/-- Affine GF(2) basis extraction: every `E ⊆ GF(2)^d` has a subset `B ⊆ E` with `|B| ≤ d + 1`
such that for BOTH `c = false` and `c = true`, `(∀ v ∈ B, ⟨v, x⟩ = c) → (∀ v ∈ E, ⟨v, x⟩ = c)`. -/
private lemma gf2_affine_basis {d : ℕ} (E : Finset (Fin d → Bool)) :
    ∃ B ⊆ E, B.card ≤ d + 1 ∧
      ∀ (x : Fin d → Bool) (c : Bool),
        (∀ v ∈ B, dot2 v x = c) → ∀ v ∈ E, dot2 v x = c := by
  classical
  by_cases hE : E.Nonempty
  · rcases hE with ⟨v₀, hv₀⟩
    let shift (v : Fin d → Bool) : Fin d → Bool := fun i => xor (v i) (v₀ i)
    rcases gf2_spanning_subset (E.image shift) with ⟨Bs, hBs_sub, hBs_card, hBs_span⟩
    have hpre : ∀ u ∈ Bs, ∃ v ∈ E, shift v = u := fun u hu => Finset.mem_image.mp (hBs_sub hu)
    let pick (u : Fin d → Bool) : Fin d → Bool := if h : u ∈ Bs then (hpre u h).choose else v₀
    let B : Finset (Fin d → Bool) := insert v₀ (Bs.image pick)
    refine ⟨B, ?_, ?_, ?_⟩
    · intro v hv
      rcases Finset.mem_insert.mp hv with rfl | hv'
      · exact hv₀
      · rcases Finset.mem_image.mp hv' with ⟨u, hu, rfl⟩
        simp only [pick, hu, ↓reduceDIte]
        exact (hpre u hu).choose_spec.1
    · calc B.card ≤ (Bs.image pick).card + 1 := Finset.card_insert_le _ _
        _ ≤ Bs.card + 1 := Nat.add_le_add_right Finset.card_image_le 1
        _ ≤ d + 1 := Nat.add_le_add_right hBs_card 1
    · intro x c hB v hv
      have hv0c : dot2 v₀ x = c := hB v₀ (Finset.mem_insert_self _ _)
      have hspan_c : ∀ u ∈ Bs, dot2 u x = false := by
        intro u hu
        have hp_mem : pick u ∈ B := Finset.mem_insert_of_mem (Finset.mem_image_of_mem pick hu)
        have hp_eq : shift (pick u) = u := by
          simp only [pick, hu, ↓reduceDIte]; exact (hpre u hu).choose_spec.2
        rw [← hp_eq]
        change dot2 (fun i => xor (pick u i) (v₀ i)) x = false
        rw [dot2_xor_left, hB (pick u) hp_mem, hv0c, Bool.xor_self]
      have hsv := hBs_span x hspan_c (shift v) (Finset.mem_image_of_mem shift hv)
      change dot2 (fun i => xor (v i) (v₀ i)) x = false at hsv
      rw [dot2_xor_left, hv0c] at hsv
      cases hvx : dot2 v x <;> cases c <;> simp_all
  · rw [Finset.not_nonempty_iff_eq_empty] at hE
    subst hE
    exact ⟨∅, Finset.Subset.refl _, by simp, fun _ _ _ _ hv => absurd hv (Finset.notMem_empty _)⟩

/-- Unified slot accessor on `WreathU1C2`: `slot false = f0`, `slot true = f1`. -/
private def WreathU1C2.slot (w : WreathU1C2) (b : Bool) : Bool :=
  if b then w.f1 else w.f0

private lemma wreath_slot_mul (x y : WreathU1C2) (b : Bool) :
    (x * y).slot b = (x.slot b && y.slot (xor b x.g)) := by
  change (WreathU1C2.mul x y).slot b = _
  cases x with | mk x0 x1 xg =>
  cases y with | mk y0 y1 yg =>
  cases xg <;> cases b <;> rfl

/-- Running `C_2`-parity of the first `t` instructions of a `WreathU1C2`-program `φ` on input `z`. -/
private def prefG {A : Type} {N : ℕ} : MProgram WreathU1C2 A N → ℕ → (Fin N → A) → Bool
  | [], _, _ => false
  | _ :: _, 0, _ => false
  | ins :: rest, t + 1, z => xor (ins.2 (z ins.1)).g (prefG rest t z)

/-- Exact characterization of `φ.eval z` in `U_1 ∘ C_2` via running parities `prefG φ t z`. -/
private lemma wreath_eval_char {A : Type} {N : ℕ} (φ : MProgram WreathU1C2 A N) (z : Fin N → A) :
    (φ.eval z).g = prefG φ φ.length z ∧
    ∀ b : Bool, (φ.eval z).slot b = true ↔
      ∀ (t : ℕ) (ht : t < φ.length),
        ((φ[t]'ht).2 (z (φ[t]'ht).1)).slot (xor b (prefG φ t z)) = true := by
  induction φ with
  | nil =>
    refine ⟨rfl, fun b => ?_⟩
    cases b <;> exact Iff.intro (fun _ _ ht => by simp at ht) (fun _ => rfl)
  | cons ins rest ih =>
    rcases ih with ⟨ihg, ihs⟩
    refine ⟨?_, fun b => ?_⟩
    · rw [MProgram.eval_cons]
      change xor (ins.2 (z ins.1)).g (MProgram.eval rest z).g = xor (ins.2 (z ins.1)).g (prefG rest rest.length z)
      rw [ihg]
    · rw [MProgram.eval_cons, wreath_slot_mul, Bool.and_eq_true, ihs (xor b (ins.2 (z ins.1)).g)]
      constructor
      · rintro ⟨h0, hrest⟩ t ht
        cases t with
        | zero => simpa [prefG, List.getElem_cons_zero] using h0
        | succ s =>
          have hs : s < rest.length := by simp at ht; omega
          have h := hrest s hs
          simpa [prefG, Bool.xor_assoc] using h
      · intro hall
        refine ⟨?_, fun s hs => ?_⟩
        · have h0 := hall 0 (Nat.zero_lt_succ _)
          simp only [List.getElem_cons_zero, prefG, Bool.xor_false] at h0
          exact h0
        · have h := hall (s + 1) (by simp; omega)
          simpa [prefG, Bool.xor_assoc] using h

-- Coordinate encoding `Fin (1 + N * q)` for one-hot input vectors over any `q`-letter alphabet.
private def coordIdx {N : ℕ} (q : ℕ) (j : Fin N) (α : Fin q) : Fin (1 + N * q) :=
  ⟨1 + j.1 * q + α.1, by
    have hj := j.2; have hα := α.2
    have hmul : (j.1 + 1) * q ≤ N * q := Nat.mul_le_mul_right q hj
    nlinarith⟩

private lemma coordIdx_ne_zero {N q : ℕ} (j : Fin N) (α : Fin q) :
    (coordIdx q j α).1 ≠ 0 := by
  simp [coordIdx]

private lemma coordIdx_inj {N q : ℕ} {j₁ j₂ : Fin N} {α₁ α₂ : Fin q}
    (h : coordIdx q j₁ α₁ = coordIdx q j₂ α₂) : j₁ = j₂ ∧ α₁ = α₂ := by
  have hv : 1 + j₁.1 * q + α₁.1 = 1 + j₂.1 * q + α₂.1 := congrArg Fin.val h
  have h1 := α₁.2; have h2 := α₂.2
  have hj : j₁.1 = j₂.1 := by
    by_contra hne
    rcases lt_or_gt_of_ne hne with hlt | hgt
    · have : (j₁.1 + 1) * q ≤ j₂.1 * q := Nat.mul_le_mul_right q hlt
      nlinarith
    · have : (j₂.1 + 1) * q ≤ j₁.1 * q := Nat.mul_le_mul_right q hgt
      nlinarith
  exact ⟨Fin.ext hj, Fin.ext (by nlinarith)⟩

private def encInput {A : Type} {N q : ℕ} (eA : A ≃ Fin q) (z : Fin N → A) :
    Fin (1 + N * q) → Bool :=
  fun k =>
    if k.1 = 0 then true
    else if 0 < q then
      if hdiv : (k.1 - 1) / q < N then
        decide ((eA (z ⟨(k.1 - 1) / q, hdiv⟩)).1 = (k.1 - 1) % q)
      else false
    else false

private lemma encInput_zero {A : Type} {N q : ℕ} (eA : A ≃ Fin q) (z : Fin N → A) :
    encInput eA z ⟨0, by omega⟩ = true := by
  simp [encInput]

private lemma encInput_coordIdx {A : Type} {N q : ℕ} (eA : A ≃ Fin q) (z : Fin N → A)
    (j : Fin N) (α : Fin q) :
    encInput eA z (coordIdx q j α) = decide (eA (z j) = α) := by
  have hq : 0 < q := lt_of_le_of_lt (Nat.zero_le _) α.2
  have hsub : (coordIdx q j α).1 - 1 = j.1 * q + α.1 := by simp [coordIdx]; omega
  have hdiv : (j.1 * q + α.1) / q = j.1 := by
    rw [add_comm, Nat.add_mul_div_right _ _ hq, Nat.div_eq_of_lt α.2, zero_add]
  have hmod : (j.1 * q + α.1) % q = α.1 := by
    rw [add_comm, Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt α.2]
  have hnz : (coordIdx q j α).1 ≠ 0 := coordIdx_ne_zero j α
  simp only [encInput, hnz, ↓reduceIte, hq, ↓reduceDIte, hsub, hdiv, hmod, j.2, Fin.eta]
  by_cases h : eA (z j) = α
  · simp [h]
  · have hv : (eA (z j)).1 ≠ α.1 := fun heq => h (Fin.ext heq)
    simp [h, hv]

private def instrGVec {A : Type} {N q : ℕ} (eA : A ≃ Fin q)
    (ins : Fin N × (A → WreathU1C2)) : Fin (1 + N * q) → Bool :=
  fun k =>
    if k.1 = 0 then false
    else if hq : 0 < q then
      if (k.1 - 1) / q = ins.1.1 then
        (ins.2 (eA.symm ⟨(k.1 - 1) % q, Nat.mod_lt _ hq⟩)).g
      else false
    else false

private lemma dot2_instrGVec {A : Type} {N q : ℕ} (eA : A ≃ Fin q)
    (ins : Fin N × (A → WreathU1C2)) (z : Fin N → A) :
    dot2 (instrGVec eA ins) (encInput eA z) = (ins.2 (z ins.1)).g := by
  let α₀ : Fin q := eA (z ins.1)
  have hq : 0 < q := lt_of_le_of_lt (Nat.zero_le _) α₀.2
  let k₀ : Fin (1 + N * q) := coordIdx q ins.1 α₀
  rw [dot2_eq_of_unique_support _ _ k₀]
  · have hsub : k₀.1 - 1 = ins.1.1 * q + α₀.1 := by simp [k₀, coordIdx]; omega
    have hdiv : (ins.1.1 * q + α₀.1) / q = ins.1.1 := by
      rw [add_comm, Nat.add_mul_div_right _ _ hq, Nat.div_eq_of_lt α₀.2, zero_add]
    have hmod : (ins.1.1 * q + α₀.1) % q = α₀.1 := by
      rw [add_comm, Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt α₀.2]
    have henc : encInput eA z k₀ = true := by
      rw [encInput_coordIdx]; simp [α₀]
    have hinstr : instrGVec eA ins k₀ = (ins.2 (z ins.1)).g := by
      have hnz : k₀.1 ≠ 0 := coordIdx_ne_zero ins.1 α₀
      simp only [instrGVec, hnz, ↓reduceIte, hq, ↓reduceDIte, hsub, hdiv, hmod, Fin.eta]
      simp [α₀]
    rw [henc, hinstr, Bool.and_true]
  · intro k hk
    by_cases hk0 : k.1 = 0
    · simp [instrGVec, hk0]
    · by_cases hd : (k.1 - 1) / q = ins.1.1
      · have hmod_ne : (k.1 - 1) % q ≠ α₀.1 := by
          intro hmod
          apply hk
          apply Fin.ext
          have hdivmod := Nat.div_add_mod (k.1 - 1) q
          have hk1 : 1 ≤ k.1 := Nat.pos_of_ne_zero hk0
          dsimp [k₀, coordIdx]
          rw [hd, hmod, Nat.mul_comm] at hdivmod
          omega
        have henc : encInput eA z k = false := by
          have hdiv_lt : (k.1 - 1) / q < N := by rw [hd]; exact ins.1.2
          simp only [encInput, hk0, ↓reduceIte, hq, ↓reduceDIte, hdiv_lt, decide_eq_false_iff_not]
          have hfin : (⟨(k.1 - 1) / q, hdiv_lt⟩ : Fin N) = ins.1 := Fin.ext hd
          rw [hfin]
          exact Ne.symm hmod_ne
        simp [henc]
      · simp [instrGVec, hk0, hq, hd]

private def prefVec {A : Type} {N q : ℕ} (eA : A ≃ Fin q) :
    MProgram WreathU1C2 A N → ℕ → (Fin (1 + N * q) → Bool)
  | [], _ => fun _ => false
  | _ :: _, 0 => fun _ => false
  | ins :: rest, t + 1 => fun k => xor (instrGVec eA ins k) (prefVec eA rest t k)

private lemma dot2_prefVec {A : Type} {N q : ℕ} (eA : A ≃ Fin q)
    (φ : MProgram WreathU1C2 A N) (t : ℕ) (z : Fin N → A) :
    dot2 (prefVec eA φ t) (encInput eA z) = prefG φ t z := by
  induction φ generalizing t with
  | nil => exact dot2_false_left _
  | cons ins rest ih =>
    cases t with
    | zero => exact dot2_false_left _
    | succ s =>
      simp only [prefVec, prefG]
      rw [dot2_xor_left, dot2_instrGVec, ih s]

private def flipConst {d : ℕ} (v : Fin d → Bool) : Fin d → Bool :=
  fun k => if k.1 = 0 then !v k else v k

private lemma dot2_flipConst {A : Type} {N q : ℕ} (eA : A ≃ Fin q)
    (v : Fin (1 + N * q) → Bool) (z : Fin N → A) :
    dot2 (flipConst v) (encInput eA z) = !(dot2 v (encInput eA z)) := by
  have heq : flipConst v = fun k => xor (v k) (decide (k.1 = 0)) := by
    funext k; unfold flipConst; by_cases h : k.1 = 0 <;> simp [h]
  rw [heq, dot2_xor_left]
  have hunit : dot2 (fun k : Fin (1 + N * q) => decide (k.1 = 0)) (encInput eA z) = true := by
    rw [dot2_eq_of_unique_support _ _ ⟨0, by omega⟩]
    · rw [encInput_zero]; rfl
    · intro k hk
      have hnz : k.1 ≠ 0 := fun h0 => hk (Fin.ext h0)
      simp [hnz]
  rw [hunit, Bool.xor_true]

/-- Pure-`C_2` linear-parity subprogram computing `g = ⊕_j u(coordIdx q j (eA (z j)))` in length `N`. -/
private def pureC2Prog {A : Type} {N q : ℕ} (eA : A ≃ Fin q)
    (u : Fin (1 + N * q) → Bool) : MProgram WreathU1C2 A N :=
  (List.finRange N).map (fun j => (j, fun a => ⟨true, true, u (coordIdx q j (eA a))⟩))

private lemma pureC2Prog_length {A : Type} {N q : ℕ} (eA : A ≃ Fin q)
    (u : Fin (1 + N * q) → Bool) : (pureC2Prog eA u).length = N := by
  simp [pureC2Prog]

private lemma pureC2List_eval {A : Type} {N : ℕ} (L : List (Fin N)) (hnd : L.Nodup)
    (f : Fin N → A → Bool) (z : Fin N → A) :
    MProgram.eval (L.map (fun j => (j, fun a => (⟨true, true, f j a⟩ : WreathU1C2)))) z =
      ⟨true, true, decide ((L.toFinset.filter (fun j => f j (z j) = true)).card % 2 = 1)⟩ := by
  induction L with
  | nil => rfl
  | cons hd tl ih =>
    rw [List.nodup_cons] at hnd
    rcases hnd with ⟨hnotmem, hnd_tl⟩
    rw [List.map_cons, MProgram.eval_cons, ih hnd_tl]
    change WreathU1C2.mul ⟨true, true, f hd (z hd)⟩
      ⟨true, true, decide ((tl.toFinset.filter (fun j => f j (z j) = true)).card % 2 = 1)⟩ = _
    have hfilt : (hd :: tl).toFinset.filter (fun j => f j (z j) = true) =
        if f hd (z hd) = true then insert hd (tl.toFinset.filter (fun j => f j (z j) = true))
        else tl.toFinset.filter (fun j => f j (z j) = true) := by
      ext j
      simp only [List.toFinset_cons, Finset.mem_filter, Finset.mem_insert]
      split_ifs with h
      · simp only [Finset.mem_insert, Finset.mem_filter]
        constructor
        · rintro ⟨rfl | htl, hfj⟩; exact Or.inl rfl; exact Or.inr ⟨htl, hfj⟩
        · rintro (rfl | ⟨htl, hfj⟩); exact ⟨Or.inl rfl, h⟩; exact ⟨Or.inr htl, hfj⟩
      · simp only [Finset.mem_filter]
        constructor
        · rintro ⟨rfl | htl, hfj⟩; exact absurd hfj h; exact ⟨htl, hfj⟩
        · rintro ⟨htl, hfj⟩; exact ⟨Or.inr htl, hfj⟩
    have hnot : hd ∉ tl.toFinset.filter (fun j => f j (z j) = true) := fun hmem =>
      hnotmem (List.mem_toFinset.mp (Finset.mem_filter.mp hmem).1)
    rw [hfilt]
    cases hf : f hd (z hd) <;> simp only [WreathU1C2.mul, Bool.true_and, Bool.false_eq_true, ↓reduceIte,
      Bool.false_xor, Bool.true_xor]
    rw [Finset.card_insert_of_notMem hnot]
    cases hmod : decide ((tl.toFinset.filter (fun j => f j (z j) = true)).card % 2 = 1)
    · have : (tl.toFinset.filter (fun j => f j (z j) = true)).card % 2 ≠ 1 := by simpa using hmod
      have : ((tl.toFinset.filter (fun j => f j (z j) = true)).card + 1) % 2 = 1 := by omega
      simp [this]
    · have : (tl.toFinset.filter (fun j => f j (z j) = true)).card % 2 = 1 := by simpa using hmod
      have : ((tl.toFinset.filter (fun j => f j (z j) = true)).card + 1) % 2 ≠ 1 := by omega
      simp [this]

private lemma pureC2Prog_eval {A : Type} {N q : ℕ} (eA : A ≃ Fin q)
    (u : Fin (1 + N * q) → Bool) (z : Fin N → A) :
    (pureC2Prog eA u).eval z =
      ⟨true, true, xor (u ⟨0, by omega⟩) (dot2 u (encInput eA z))⟩ := by
  have h1 := pureC2List_eval (List.finRange N) (List.nodup_finRange N)
    (fun j a => u (coordIdx q j (eA a))) z
  have htofin : (List.finRange N).toFinset = (Finset.univ : Finset (Fin N)) := by
    ext j; simp
  rw [htofin] at h1
  change (pureC2Prog eA u).eval z = _ at h1
  rw [h1]
  congr 1
  -- Show `dot2 u (encInput eA z) = xor (u 0) (decide (T.card % 2 = 1))`!
  rw [dot2_eq_card_mod2]
  let S : Finset (Fin (1 + N * q)) := Finset.univ.filter (fun k => u k = true ∧ encInput eA z k = true)
  let T : Finset (Fin N) := Finset.univ.filter (fun j => u (coordIdx q j (eA (z j))) = true)
  let gmap : Fin N → Fin (1 + N * q) := fun j => coordIdx q j (eA (z j))
  have hg_inj : Function.Injective gmap := fun j₁ j₂ h => (coordIdx_inj h).1
  let z0 : Fin (1 + N * q) := ⟨0, Nat.add_pos_left Nat.one_pos _⟩
  have hS_eq : S = (if u z0 = true then {z0} else ∅) ∪ T.image gmap := by
    ext k
    simp only [S, T, gmap, Finset.mem_union, Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_image]
    by_cases hk0 : k.1 = 0
    · have hk_eq : k = z0 := Fin.ext hk0
      rw [hk_eq]
      have hno : ¬ ∃ j : Fin N, u (coordIdx q j (eA (z j))) = true ∧ coordIdx q j (eA (z j)) = z0 := by
        rintro ⟨j, _, heq⟩; exact coordIdx_ne_zero j (eA (z j)) (congrArg Fin.val heq)
      simp only [hno, or_false]
      have henc0 : encInput eA z z0 = true := encInput_zero eA z
      rw [henc0]
      split_ifs with hu0 <;> simp [hu0]
    · have hneq : k ≠ z0 := fun h => hk0 (congrArg Fin.val h)
      have hleft : k ∉ (if u z0 = true then ({z0} : Finset (Fin (1 + N * q))) else ∅) := by
        split_ifs <;> simp [hneq]
      simp only [hleft, false_or]
      constructor
      · rintro ⟨huk, henc⟩
        have hq : 0 < q := by
          by_contra hq0
          simp [encInput, hk0, hq0] at henc
        have hdiv : (k.1 - 1) / q < N := by
          by_contra hdn
          simp [encInput, hk0, hq, hdn] at henc
        let j : Fin N := ⟨(k.1 - 1) / q, hdiv⟩
        have hmod : (eA (z j)).1 = (k.1 - 1) % q := by
          simpa [encInput, hk0, hq, hdiv, j] using henc
        have hk_eq : coordIdx q j (eA (z j)) = k := by
          apply Fin.ext
          have hdm := Nat.div_add_mod (k.1 - 1) q
          have hk1 : 1 ≤ k.1 := Nat.pos_of_ne_zero hk0
          rw [← hmod, Nat.mul_comm] at hdm
          dsimp [coordIdx, j] at hdm ⊢
          omega
        exact ⟨j, by rwa [hk_eq], hk_eq⟩
      · rintro ⟨j, huj, rfl⟩
        exact ⟨huj, by rw [encInput_coordIdx]; simp⟩
  have hdisj : Disjoint (if u z0 = true then ({z0} : Finset (Fin (1 + N * q))) else ∅)
      (T.image gmap) := by
    split_ifs
    · rw [Finset.disjoint_singleton_left, Finset.mem_image]
      rintro ⟨j, _, heq⟩
      exact coordIdx_ne_zero j (eA (z j)) (congrArg Fin.val heq)
    · exact Finset.disjoint_empty_left _
  have hcard : S.card = (if u z0 = true then 1 else 0) + T.card := by
    rw [hS_eq, Finset.card_union_of_disjoint hdisj, Finset.card_image_of_injective _ hg_inj]
    split_ifs <;> simp
  change decide (T.card % 2 = 1) = xor (u z0) (decide (S.card % 2 = 1))
  rw [hcard]
  cases hu0 : u z0 <;> simp only [Bool.false_eq_true, ↓reduceIte, zero_add, Bool.false_xor, Bool.true_xor]
  cases hT : decide (T.card % 2 = 1)
  · have h1 : T.card % 2 ≠ 1 := by simpa using hT
    have h2 : (1 + T.card) % 2 = 1 := by omega
    rw [decide_eq_true h2]; rfl
  · have h1 : T.card % 2 = 1 := by simpa using hT
    have h2 : (1 + T.card) % 2 ≠ 1 := by omega
    rw [decide_eq_false h2]; rfl

/-- Single-kill gadget of length `2N + 1` for `(i, a, u)`: always preserves `g = false`,
and kills `slot b` iff `z i = a ∧ dot2 u (encInput eA z) = !b`. -/
private def killGadget {A : Type} [DecidableEq A] {N q : ℕ} (eA : A ≃ Fin q)
    (i : Fin N) (a : A) (u : Fin (1 + N * q) → Bool) : MProgram WreathU1C2 A N :=
  pureC2Prog eA u ++
  [(i, fun x => if x = a then (if u ⟨0, by omega⟩ then ⟨false, true, false⟩ else ⟨true, false, false⟩) else 1)] ++
  pureC2Prog eA u

private lemma killGadget_length {A : Type} [DecidableEq A] {N q : ℕ} (eA : A ≃ Fin q)
    (i : Fin N) (a : A) (u : Fin (1 + N * q) → Bool) :
    (killGadget eA i a u).length = 2 * N + 1 := by
  simp only [killGadget, List.length_append, List.length_singleton, pureC2Prog_length]; omega

private lemma killGadget_eval {A : Type} [DecidableEq A] {N q : ℕ} (eA : A ≃ Fin q)
    (i : Fin N) (a : A) (u : Fin (1 + N * q) → Bool) (z : Fin N → A) :
    ((killGadget eA i a u).eval z).g = false ∧
    ∀ b : Bool, ((killGadget eA i a u).eval z).slot b = true ↔
      ¬ (z i = a ∧ dot2 u (encInput eA z) = !b) := by
  simp only [killGadget, MProgram.eval_append, MProgram.eval_cons, MProgram.eval_nil, mul_one,
    pureC2Prog_eval]
  set c0 := u ⟨0, by omega⟩
  set d := dot2 u (encInput eA z)
  by_cases hza : z i = a
  · simp only [hza, ↓reduceIte]
    refine ⟨?_, fun b => ?_⟩
    · cases c0 <;> cases d <;> decide
    · cases c0 <;> cases d <;> cases b <;> decide
  · simp only [hza, ↓reduceIte, false_and, not_false_eq_true, iff_true]
    refine ⟨?_, fun b => ?_⟩
    · cases c0 <;> cases d <;> decide
    · cases c0 <;> cases d <;> cases b <;> decide

-- Helper: concatenating `g = false` subprograms multiplies `slot b` pointwise and keeps `g = false`.
private lemma wreath_eval_flatMap_g_false {A α : Type} {N : ℕ}
    (L : List α) (f : α → MProgram WreathU1C2 A N) (z : Fin N → A)
    (hg : ∀ x ∈ L, ((f x).eval z).g = false) :
    (MProgram.eval (L.flatMap f) z).g = false ∧
    ∀ b : Bool, (MProgram.eval (L.flatMap f) z).slot b = true ↔ ∀ x ∈ L, ((f x).eval z).slot b = true := by
  induction L with
  | nil =>
    refine ⟨rfl, fun b => ?_⟩
    cases b <;> exact Iff.intro (fun _ _ hx => by simp at hx) (fun _ => rfl)
  | cons hd tl ih =>
    have hhd : ((f hd).eval z).g = false := hg hd (by simp)
    have htl := ih (fun x hx => hg x (by simp [hx]))
    rw [List.flatMap_cons, MProgram.eval_append]
    refine ⟨?_, fun b => ?_⟩
    · change xor ((f hd).eval z).g (MProgram.eval (tl.flatMap f) z).g = false
      rw [hhd, htl.1]; rfl
    · rw [wreath_slot_mul, hhd, Bool.xor_false, Bool.and_eq_true, htl.2 b]
      simp

private lemma wreath_length_flatMap_le {α β : Type} (L : List α) (f : α → List β) (B : ℕ)
    (hB : ∀ x ∈ L, (f x).length ≤ B) :
    (L.flatMap f).length ≤ L.length * B := by
  induction L with
  | nil => simp
  | cons hd tl ih =>
    simp only [List.flatMap_cons, List.length_append, List.length_cons]
    have h1 := hB hd (by simp)
    have h2 := ih (fun x hx => hB x (by simp [hx]))
    nlinarith

private lemma wreath_slot_single_iff :
    ∀ (f0 f1 b p : Bool), f0 ≠ f1 →
      ((if xor b p then f1 else f0) = true ↔ (if f0 then p else !p) = b) := by
  decide

private lemma wreath_slot_both_false :
    ∀ (b p : Bool), (if xor b p then false else false) = true → False := by
  decide

private lemma wreath_slot_both_true :
    ∀ (b p : Bool), (if xor b p then true else true) = true := by
  decide

/-- **Unconditional `TR01-005` Theorem 14 (Exact Output-Preserving Compression for `U_1 ∘ C_2`):**
For EVERY finite alphabet `A` (`q = |A|`), EVERY `N ≥ 1`, and EVERY `N`-input `(U_1 ∘ C_2)`-program
`φ`, there exists an `N`-input `(U_1 ∘ C_2)`-program `ψ` with EXACTLY THE SAME output on every
input (`∀ z, ψ.eval z = φ.eval z`) and cubic length
`ψ.length ≤ N * q * (1 + (N * q + 2) * (2 * N + 1)) + (N + 1)`. -/
theorem theorem_u1_wreath_c2_exact_plp {A : Type} [Fintype A] [DecidableEq A]
    (N : ℕ) (hN : 1 ≤ N) (φ : MProgram WreathU1C2 A N) :
    ∃ ψ : MProgram WreathU1C2 A N,
      ψ.length ≤ N * Fintype.card A * (1 + (N * Fintype.card A + 2) * (2 * N + 1)) + (N + 1) ∧
      ∀ z : Fin N → A, ψ.eval z = φ.eval z := by
  classical
  let q : ℕ := Fintype.card A
  let eA : A ≃ Fin q := Fintype.equivFin A
  let pairs : List (Fin N × A) :=
    (List.finRange N).flatMap (fun i => (Finset.univ : Finset A).toList.map (fun a => (i, a)))
  have hpairs_len : pairs.length = N * q := by
    simp only [pairs, List.length_flatMap]
    have hconst : List.map (fun i => ((Finset.univ : Finset A).toList.map (fun a => (i, a))).length) (List.finRange N) =
        List.replicate N q := by
      apply List.ext_getElem
      · simp
      · intro k hk1 hk2; simp [q]
    rw [hconst, List.sum_replicate, smul_eq_mul]
  have hpairs_mem : ∀ (i : Fin N) (a : A), (i, a) ∈ pairs := by
    intro i a; simp [pairs]
  -- For each `(i, a)`, define double-kill predicate and affine single-kill vector set `E i a`.
  let hasDouble (i : Fin N) (a : A) : Prop :=
    ∃ (t : ℕ) (ht : t < φ.length), (φ[t]'ht).1 = i ∧ ((φ[t]'ht).2 a).f0 = false ∧ ((φ[t]'ht).2 a).f1 = false
  let E (i : Fin N) (a : A) : Finset (Fin (1 + N * q) → Bool) :=
    ((Finset.univ : Finset (Fin φ.length)).filter (fun t =>
      (φ[t.1]'t.2).1 = i ∧ ((φ[t.1]'t.2).2 a).f0 ≠ ((φ[t.1]'t.2).2 a).f1)).image (fun t =>
        if ((φ[t.1]'t.2).2 a).f0 then prefVec eA φ t.1 else flipConst (prefVec eA φ t.1))
  -- Choose affine GF(2) basis `B i a ⊆ E i a` of size `≤ (1 + N * q) + 1 = N * q + 2` for every `(i, a)`.
  let B (i : Fin N) (a : A) : Finset (Fin (1 + N * q) → Bool) := (gf2_affine_basis (E i a)).choose
  have hB_spec : ∀ i a, B i a ⊆ E i a ∧ (B i a).card ≤ (1 + N * q) + 1 ∧
      ∀ (x : Fin (1 + N * q) → Bool) (c : Bool),
        (∀ v ∈ B i a, dot2 v x = c) → ∀ v ∈ E i a, dot2 v x = c :=
    fun i a => (gf2_affine_basis (E i a)).choose_spec
  let pairBlock (p : Fin N × A) : MProgram WreathU1C2 A N :=
    (if hasDouble p.1 p.2 then [(p.1, fun x => if x = p.2 then ⟨false, false, false⟩ else 1)] else []) ++
    (B p.1 p.2).toList.flatMap (fun u => killGadget eA p.1 p.2 u)
  let killPart : MProgram WreathU1C2 A N := pairs.flatMap pairBlock
  let vEnd : Fin (1 + N * q) → Bool := prefVec eA φ φ.length
  let endPart : MProgram WreathU1C2 A N :=
    pureC2Prog eA vEnd ++
    (if vEnd ⟨0, by omega⟩ then [(⟨0, hN⟩, fun _ => ⟨true, true, true⟩)] else [])
  let ψ : MProgram WreathU1C2 A N := killPart ++ endPart
  -- Bound `ψ.length`!
  have hpairBlock_len : ∀ p ∈ pairs, (pairBlock p).length ≤ 1 + (N * q + 2) * (2 * N + 1) := by
    intro p _
    simp only [pairBlock, List.length_append]
    have h1 : (if hasDouble p.1 p.2 then
        [(p.1, fun x => if x = p.2 then (⟨false, false, false⟩ : WreathU1C2) else 1)] else []).length ≤ 1 := by
      split_ifs <;> simp
    have h2 : ((B p.1 p.2).toList.flatMap (fun u => killGadget eA p.1 p.2 u)).length ≤
        (B p.1 p.2).toList.length * (2 * N + 1) :=
      wreath_length_flatMap_le _ _ (2 * N + 1) (fun u _ => le_of_eq (killGadget_length eA p.1 p.2 u))
    have h3 : (B p.1 p.2).toList.length ≤ N * q + 2 := by
      rw [Finset.length_toList]; have := (hB_spec p.1 p.2).2.1; omega
    have h4 : (B p.1 p.2).toList.length * (2 * N + 1) ≤ (N * q + 2) * (2 * N + 1) :=
      Nat.mul_le_mul_right _ h3
    omega
  have hkill_len : killPart.length ≤ N * q * (1 + (N * q + 2) * (2 * N + 1)) := by
    calc killPart.length ≤ pairs.length * (1 + (N * q + 2) * (2 * N + 1)) :=
          wreath_length_flatMap_le pairs pairBlock _ hpairBlock_len
      _ = N * q * (1 + (N * q + 2) * (2 * N + 1)) := by rw [hpairs_len]
  have hend_len : endPart.length ≤ N + 1 := by
    simp only [endPart, List.length_append, pureC2Prog_length]
    split_ifs <;> simp
  refine ⟨ψ, by change ψ.length ≤ N * q * (1 + (N * q + 2) * (2 * N + 1)) + (N + 1); simp only [ψ, List.length_append]; omega, fun z => ?_⟩
  -- Prove exact output preservation `ψ.eval z = φ.eval z`!
  have hpairBlock_eval : ∀ p : Fin N × A,
      ((pairBlock p).eval z).g = false ∧
      ∀ b : Bool, ((pairBlock p).eval z).slot b = true ↔
        (¬ (z p.1 = p.2 ∧ hasDouble p.1 p.2)) ∧
        (z p.1 = p.2 → ∀ u ∈ E p.1 p.2, dot2 u (encInput eA z) = b) := by
    intro ⟨i, a⟩
    let dbl : MProgram WreathU1C2 A N :=
      if hasDouble i a then [(i, fun x => if x = a then (⟨false, false, false⟩ : WreathU1C2) else 1)] else []
    let sgl : MProgram WreathU1C2 A N := (B i a).toList.flatMap (fun u => killGadget eA i a u)
    have hdbl : (dbl.eval z).g = false ∧
        ∀ b : Bool, (dbl.eval z).slot b = true ↔ ¬ (z i = a ∧ hasDouble i a) := by
      dsimp only [dbl]
      split_ifs with hd
      · simp only [MProgram.eval_cons, MProgram.eval_nil, mul_one]
        by_cases hza : z i = a
        · refine ⟨by simp [hza], fun b => by cases b <;> simp [hza, hd, WreathU1C2.slot]⟩
        · refine ⟨by simp [hza]; rfl, fun b => by cases b <;> simp [hza, WreathU1C2.slot]; rfl; rfl⟩
      · refine ⟨rfl, fun b => by cases b <;> exact Iff.intro (fun _ => by simp [hd]) (fun _ => rfl)⟩
    have hsgl := wreath_eval_flatMap_g_false (B i a).toList (fun u => killGadget eA i a u) z
      (fun u _ => (killGadget_eval eA i a u z).1)
    change (MProgram.eval (dbl ++ sgl) z).g = false ∧ _
    rw [MProgram.eval_append]
    refine ⟨?_, fun b => ?_⟩
    · change xor (dbl.eval z).g (sgl.eval z).g = false
      rw [hdbl.1, hsgl.1]; rfl
    · rw [wreath_slot_mul, hdbl.1, Bool.xor_false, Bool.and_eq_true, hdbl.2 b, hsgl.2 b]
      constructor
      · rintro ⟨hnd, hall⟩
        refine ⟨hnd, fun hza => (hB_spec i a).2.2 (encInput eA z) b (fun u huB => ?_)⟩
        have hok := (killGadget_eval eA i a u z).2 b |>.mp (hall u (Finset.mem_toList.mpr huB))
        have hne : dot2 u (encInput eA z) ≠ !b := fun heq => hok ⟨hza, heq⟩
        cases hdu : dot2 u (encInput eA z) <;> cases b <;>
          first | rfl | exact absurd hdu hne
      · rintro ⟨hnd, hallE⟩
        refine ⟨hnd, fun u huL => ?_⟩
        rw [(killGadget_eval eA i a u z).2 b]
        rintro ⟨hza, hbad⟩
        have hEq := hallE hza u ((hB_spec i a).1 (Finset.mem_toList.mp huL))
        rw [hEq] at hbad
        cases b <;> cases hbad
  have hkill_eval := wreath_eval_flatMap_g_false pairs pairBlock z (fun p _ => (hpairBlock_eval p).1)
  have hend_eval : endPart.eval z = ⟨true, true, (φ.eval z).g⟩ := by
    simp only [endPart, MProgram.eval_append, pureC2Prog_eval]
    have hdot : dot2 vEnd (encInput eA z) = (φ.eval z).g := by
      rw [dot2_prefVec, (wreath_eval_char φ z).1]
    rw [hdot]
    cases hv0 : vEnd ⟨0, by omega⟩
    · simp only [Bool.false_eq_true, ↓reduceIte, MProgram.eval_nil, mul_one, Bool.false_xor]
    · simp only [↓reduceIte, MProgram.eval_cons, MProgram.eval_nil, mul_one, Bool.true_xor]
      change WreathU1C2.mul ⟨true, true, !(φ.eval z).g⟩ ⟨true, true, true⟩ = _
      cases (φ.eval z).g <;> rfl
  -- Match `(ψ.eval z).f0`, `(ψ.eval z).f1`, `(ψ.eval z).g` with `(φ.eval z)`!
  have hψ_eq : ψ.eval z = ⟨(killPart.eval z).f0, (killPart.eval z).f1, (φ.eval z).g⟩ := by
    simp only [ψ, MProgram.eval_append, hend_eval]
    change WreathU1C2.mul (killPart.eval z) ⟨true, true, (φ.eval z).g⟩ = _
    have hk1 : (killPart.eval z).g = false := hkill_eval.1
    cases hkp : killPart.eval z with | mk kf0 kf1 kg =>
    rw [hkp] at hk1
    subst hk1
    simp [WreathU1C2.mul]
  have hslot_eq : ∀ b : Bool, (killPart.eval z).slot b = (φ.eval z).slot b := by
    intro b
    apply Bool.eq_iff_iff.mpr
    rw [hkill_eval.2 b, (wreath_eval_char φ z).2 b]
    constructor
    · intro hall t ht
      let i := (φ[t]'ht).1
      let a := z i
      let w := (φ[t]'ht).2 a
      rcases (hpairBlock_eval (i, a)).2 b |>.mp (hall (i, a) (hpairs_mem i a)) with ⟨hnd, hE⟩
      change (if xor b (prefG φ t z) then w.f1 else w.f0) = true
      by_cases hne : w.f0 ≠ w.f1
      · let u : Fin (1 + N * q) → Bool :=
          if w.f0 then prefVec eA φ t else flipConst (prefVec eA φ t)
        have hmemE : u ∈ E i a :=
          Finset.mem_image.mpr ⟨⟨t, ht⟩, Finset.mem_filter.mpr ⟨Finset.mem_univ _, rfl, hne⟩, rfl⟩
        have hdot : dot2 u (encInput eA z) = b := hE rfl u hmemE
        have hdot_eq : dot2 u (encInput eA z) = (if w.f0 then prefG φ t z else !prefG φ t z) := by
          dsimp only [u]
          cases hw0 : w.f0
          · simp only [Bool.false_eq_true, ↓reduceIte, dot2_flipConst, dot2_prefVec]
          · simp only [↓reduceIte, dot2_prefVec]
        rw [hdot_eq] at hdot
        exact (wreath_slot_single_iff w.f0 w.f1 b (prefG φ t z) hne).mpr hdot
      · have heq : w.f0 = w.f1 := not_ne_iff.mp hne
        cases hf0 : w.f0
        · exfalso; exact hnd ⟨rfl, t, ht, rfl, hf0, heq.symm.trans hf0⟩
        · have hf1 : w.f1 = true := heq.symm.trans hf0
          rw [hf1]; exact wreath_slot_both_true b (prefG φ t z)
    · intro hφ ⟨i, a⟩ _
      rw [(hpairBlock_eval (i, a)).2 b]
      refine ⟨?_, ?_⟩
      · rintro ⟨hza, t, ht, hi_eq, hf0, hf1⟩
        have hok := hφ t ht
        rw [hi_eq, hza] at hok
        change (if xor b (prefG φ t z) then ((φ[t]'ht).2 a).f1 else ((φ[t]'ht).2 a).f0) = true at hok
        rw [hf0, hf1] at hok
        exact wreath_slot_both_false b (prefG φ t z) hok
      · intro hza u huE
        rcases Finset.mem_image.mp huE with ⟨⟨t, ht⟩, hfilt, rfl⟩
        rcases (Finset.mem_filter.mp hfilt).2 with ⟨hi_eq, hne⟩
        have hok := hφ t ht
        rw [hi_eq, hza] at hok
        let w := (φ[t]'ht).2 a
        change (if xor b (prefG φ t z) then w.f1 else w.f0) = true at hok
        have hres : (if w.f0 then prefG φ t z else !prefG φ t z) = b :=
          (wreath_slot_single_iff w.f0 w.f1 b (prefG φ t z) hne).mp hok
        cases hw0 : w.f0
        · rw [hw0] at hres
          simp only [Bool.false_eq_true, ↓reduceIte] at hres
          simp only [Bool.false_eq_true, ↓reduceIte, dot2_flipConst, dot2_prefVec]
          exact hres
        · rw [hw0] at hres
          simp only [↓reduceIte] at hres
          simp only [↓reduceIte, dot2_prefVec]
          exact hres
  have hf0_eq : (killPart.eval z).f0 = (φ.eval z).f0 := hslot_eq false
  have hf1_eq : (killPart.eval z).f1 = (φ.eval z).f1 := hslot_eq true
  rw [hψ_eq, hf0_eq, hf1_eq]

/-- **Unconditional `TR01-005` Theorem 14 (on `Bool`, explicit exponent `k = 7`):**
`U_1 ∘ C_2` has the Polynomial Length Property over `Bool` with explicit bound `ψ.length ≤ N^7`
and exact output preservation `∀ z, ψ.eval z = φ.eval z`. -/
theorem theorem_u1_wreath_c2_has_plp_bool : HasPLP WreathU1C2 Bool := by
  refine ⟨7, fun N φ F => ?_⟩
  by_cases hN0 : N = 0
  · subst hN0
    have hnil : φ = [] := by
      cases φ with
      | nil => rfl
      | cons ins _ => exact Fin.elim0 ins.1
    subst hnil
    exact ⟨[], F, by simp, fun _ => Iff.rfl⟩
  · by_cases hN1 : N = 1
    · subst hN1
      refine ⟨[((0 : Fin 1), fun a => φ.eval (fun _ => a))], F, by simp, fun z => ?_⟩
      have hz : (fun _ : Fin 1 => z 0) = z := funext fun i => congrArg z (Fin.ext (by omega))
      simp [MProgram.eval_cons, MProgram.eval_nil, mul_one, hz]
    · have hN2 : 2 ≤ N := by omega
      rcases theorem_u1_wreath_c2_exact_plp N (by omega) φ with ⟨ψ, hlen, heval⟩
      refine ⟨ψ, F, ?_, fun z => by rw [heval z]⟩
      have hcard : Fintype.card Bool = 2 := Fintype.card_bool
      rw [hcard] at hlen
      have hexp : N * 2 * (1 + (N * 2 + 2) * (2 * N + 1)) + (N + 1) =
          8 * N ^ 3 + 12 * N ^ 2 + 7 * N + 1 := by ring
      rw [hexp] at hlen
      have hNsq : 4 ≤ N ^ 2 := by nlinarith
      have hcubic : 8 * N ^ 3 + 12 * N ^ 2 + 7 * N + 1 ≤ 16 * N ^ 3 := by nlinarith
      have hpow4 : 16 ≤ N ^ 4 := by
        calc 16 = 2 ^ 4 := by norm_num
          _ ≤ N ^ 4 := Nat.pow_le_pow_left hN2 4
      have hpow7 : 16 * N ^ 3 ≤ N ^ 7 := by
        calc 16 * N ^ 3 ≤ N ^ 4 * N ^ 3 := Nat.mul_le_mul_right _ hpow4
          _ = N ^ 7 := by ring
      omega

/-- **Unconditional `TR01-005` Theorem 14 (Arbitrary Finite Alphabet `A`):**
`U_1 ∘ C_2` has the Polynomial Length Property over EVERY finite alphabet `A`. -/
theorem theorem_u1_wreath_c2_has_plp_any_alphabet (A : Type) [Fintype A] [DecidableEq A] :
    HasPLP WreathU1C2 A := by
  let q := Fintype.card A
  let C := 3 * q ^ 2 + 4 * q + 1
  refine ⟨C + 3, fun N φ F => ?_⟩
  by_cases hN0 : N = 0
  · subst hN0
    have hnil : φ = [] := by
      cases φ with
      | nil => rfl
      | cons ins _ => exact Fin.elim0 ins.1
    subst hnil
    exact ⟨[], F, by simp, fun _ => Iff.rfl⟩
  · by_cases hN1 : N = 1
    · subst hN1
      refine ⟨[((0 : Fin 1), fun a => φ.eval (fun _ => a))], F, by simp, fun z => ?_⟩
      have hz : (fun _ : Fin 1 => z 0) = z := funext fun i => congrArg z (Fin.ext (by omega))
      simp [MProgram.eval_cons, MProgram.eval_nil, mul_one, hz]
    · have hN2 : 2 ≤ N := by omega
      rcases theorem_u1_wreath_c2_exact_plp N (by omega) φ with ⟨ψ, hlen, heval⟩
      refine ⟨ψ, F, ?_, fun z => by rw [heval z]⟩
      have hcubic : N * q * (1 + (N * q + 2) * (2 * N + 1)) + (N + 1) ≤ C * N ^ 3 := by
        dsimp only [C]
        have hNle3 : N ≤ N ^ 3 := by
          have : 1 ≤ N ^ 2 := by nlinarith
          nlinarith
        have h1 : N * q ≤ q * N ^ 3 := by rw [Nat.mul_comm]; exact Nat.mul_le_mul_left q hNle3
        have h2 : N + 1 ≤ N ^ 3 := by
          have : 4 ≤ N ^ 2 := by nlinarith
          nlinarith
        have h3 : N * q + 2 ≤ (q + 1) * N := by nlinarith
        have h4 : 2 * N + 1 ≤ 3 * N := by omega
        have h5 : (N * q + 2) * (2 * N + 1) ≤ ((q + 1) * N) * (3 * N) := Nat.mul_le_mul h3 h4
        have h6 : N * q * ((N * q + 2) * (2 * N + 1)) ≤ N * q * (((q + 1) * N) * (3 * N)) :=
          Nat.mul_le_mul_left _ h5
        have h7 : N * q * (((q + 1) * N) * (3 * N)) = (3 * q ^ 2 + 3 * q) * N ^ 3 := by ring
        rw [h7] at h6
        have h8 : N * q * (1 + (N * q + 2) * (2 * N + 1)) + (N + 1) =
            N * q + N * q * ((N * q + 2) * (2 * N + 1)) + (N + 1) := by ring
        rw [h8]
        calc N * q + N * q * ((N * q + 2) * (2 * N + 1)) + (N + 1)
            ≤ q * N ^ 3 + (3 * q ^ 2 + 3 * q) * N ^ 3 + N ^ 3 :=
              Nat.add_le_add (Nat.add_le_add h1 h6) h2
          _ = (3 * q ^ 2 + 4 * q + 1) * N ^ 3 := by ring
      have hC_le_pow : C ≤ N ^ C := by
        calc C ≤ 2 ^ C := Nat.le_of_lt Nat.lt_two_pow_self
          _ ≤ N ^ C := Nat.pow_le_pow_left hN2 C
      have hpow : C * N ^ 3 ≤ N ^ (C + 3) := by
        calc C * N ^ 3 ≤ N ^ C * N ^ 3 := Nat.mul_le_mul_right _ hC_le_pow
          _ = N ^ (C + 3) := (pow_add N C 3).symm
      exact hlen.trans (hcubic.trans hpow)

/-- **Corollary 2 (Unconditional Refutation of `TR01-005` Conjecture 4, p. 5):**
`BA_2` is a finite aperiodic monoid (all subgroups trivial) that is NEITHER universal NOR has the PLP
over `Bool` (and over every alphabet `|A| ≥ 2`). -/
theorem corollary2_refute_conjecture4 :
    (∀ x : BA2, x ^ 3 = x ^ 2) ∧ ¬ IsUniversal BA2 Bool ∧ ¬ HasPLP BA2 Bool :=
  ⟨ba2_aperiodic, lemma6_ba2_not_universal, corollary1_ba2_not_plp⟩

theorem corollary2_refute_conjecture4_any_alphabet {A : Type} [DecidableEq A]
    (a₀ a₁ : A) (hne : a₀ ≠ a₁) :
    (∀ x : BA2, x ^ 3 = x ^ 2) ∧ ¬ IsUniversal BA2 A ∧ ¬ HasPLP BA2 A :=
  ⟨ba2_aperiodic, lemma6_ba2_not_universal_any_alphabet a₀ a₁ hne,
   corollary1_ba2_not_plp_any_alphabet a₀ a₁ hne⟩

/-- **Corollary 3 (Unconditional Refutation of Division Closure and Variety Conjecture `TR01-005`, pp. 5, 6, 10, 12):**
`BA_2` divides `U_1 ∘ C_2`, `U_1 ∘ C_2` unconditionally HAS the PLP, and `BA_2` does NOT have the PLP!
Hence PLP is NOT closed under monoid division, NOT a pseudovariety, and strictly ≠ `(DA * G) ∩ M_nil`. -/
theorem corollary3_plp_not_closed_under_division :
    Divides BA2 WreathU1C2 ∧ HasPLP WreathU1C2 Bool ∧ ¬ HasPLP BA2 Bool :=
  ⟨lemma7_ba2_divides_u1_wreath_c2, theorem_u1_wreath_c2_has_plp_bool, corollary1_ba2_not_plp⟩

theorem corollary3_plp_not_closed_under_division_any_alphabet {A : Type} [Fintype A] [DecidableEq A]
    (a₀ a₁ : A) (hne : a₀ ≠ a₁) :
    Divides BA2 WreathU1C2 ∧ HasPLP WreathU1C2 A ∧ ¬ HasPLP BA2 A :=
  ⟨lemma7_ba2_divides_u1_wreath_c2, theorem_u1_wreath_c2_has_plp_any_alphabet A,
   corollary1_ba2_not_plp_any_alphabet a₀ a₁ hne⟩

/-- **Explicit Polynomial-vs-Exponential Separation on `M_m` (`U_1 ∘ C_2` vs. its divisor `BA_2`):**
For every `m ≥ 4` (`N = 4m + 8`), the exact same language `M_m = L_m × L_m` is recognized by a
`(U_1 ∘ C_2)`-program of cubic length `≤ 8N^3 + 12N^2 + 7N + 1 ≤ N^7`, while EVERY `BA_2`-program
recognizing `M_m` requires exponential length `≥ 2^m`. -/
theorem corollary3_explicit_poly_u1c2_vs_exp_ba2 (m : ℕ) (hm4 : 4 ≤ m) :
    let hm : 1 ≤ m := by omega
    let N := 2 * (4 + 2 * m)
    (∃ (ψW : MProgram WreathU1C2 Bool N) (FW : Set WreathU1C2),
      ψW.length ≤ 8 * N ^ 3 + 12 * N ^ 2 + 7 * N + 1 ∧
      ψW.length ≤ N ^ 7 ∧
      Recognizes ψW FW (Mm m hm)) ∧
    (∀ (ψB : MProgram BA2 Bool N) (FB : Set BA2),
      Recognizes ψB FB (Mm m hm) → 2 ^ m ≤ ψB.length) := by
  intro hm N
  refine ⟨?_, fun ψB FB hrec => theorem1_ba2_exp_lower_bound m hm4 ψB FB hrec⟩
  have hN1 : 1 ≤ N := by dsimp [N]; omega
  have hN2 : 2 ≤ N := by dsimp [N]; omega
  rcases theorem_u1_wreath_c2_exact_plp N hN1 (liftBA2ToWreath (PhiProg m hm)) with ⟨ψW, hlen, heval⟩
  have hcard : Fintype.card Bool = 2 := Fintype.card_bool
  rw [hcard] at hlen
  have hcubic_eq : N * 2 * (1 + (N * 2 + 2) * (2 * N + 1)) + (N + 1) =
      8 * N ^ 3 + 12 * N ^ 2 + 7 * N + 1 := by ring
  rw [hcubic_eq] at hlen
  have hle7 : 8 * N ^ 3 + 12 * N ^ 2 + 7 * N + 1 ≤ N ^ 7 := by
    have h16 : 8 * N ^ 3 + 12 * N ^ 2 + 7 * N + 1 ≤ 16 * N ^ 3 := by nlinarith
    have h4 : 16 ≤ N ^ 4 := by
      calc 16 = 2 ^ 4 := by norm_num
        _ ≤ N ^ 4 := Nat.pow_le_pow_left hN2 4
    have h7 : 16 * N ^ 3 ≤ N ^ 7 := by
      calc 16 * N ^ 3 ≤ N ^ 4 * N ^ 3 := Nat.mul_le_mul_right _ h4
        _ = N ^ 7 := by ring
    omega
  refine ⟨ψW, {w | ∃ h : w ∈ submonoidS, thetaHom ⟨w, h⟩ ∈ ({BA2.one, BA2.ab} : Set BA2)},
    hlen, hlen.trans hle7, fun z => ?_⟩
  rw [heval z]
  exact liftBA2ToWreath_recognizes (PhiProg m hm) {BA2.one, BA2.ab} (Mm m hm)
    (lemma2_Phi_recognizes_Mm m hm) z

end Theorem14AndCorollaries

/-! ## Section 9: Anti-Vacuity Concrete Witnesses & Axiom Checks -/

section AntiVacuityAndAxioms

/-- Concrete anti-vacuity check: `PhiProg 1` accepts `(ptU4 1, ptU4 1)` and rejects `(ptU4 1, yStar 1)`. -/
theorem sanity_Phi1_nonvacuous :
    (PhiProg 1 le_rfl).eval (pairBits (ptU4 1) (ptU4 1)) ∈ ({BA2.one, BA2.ab} : Set BA2) ∧
    (PhiProg 1 le_rfl).eval (pairBits (ptU4 1) (yStar 1)) ∉ ({BA2.one, BA2.ab} : Set BA2) := by
  constructor
  · rw [lemma2_Phi_recognizes_Mm 1 le_rfl]
    exact ⟨by rw [leftHalf_pairBits]; exact (lemma2_witnesses 1 le_rfl).1 _ (Or.inl rfl),
           by rw [rightHalf_pairBits]; exact (lemma2_witnesses 1 le_rfl).1 _ (Or.inl rfl)⟩
  · rw [lemma2_Phi_recognizes_Mm 1 le_rfl]
    intro h
    exact (lemma2_witnesses 1 le_rfl).2.1.1 (by rw [← rightHalf_pairBits (ptU4 1) (yStar 1)]; exact h.2)

/-- Concrete anti-vacuity check: `BA_2` DOES recognize `PARITY_2` in length 2 (`0↦1, 1↦a` then `0↦1, 1↦b`). -/
theorem sanity_ba2_recognizes_parity2 :
    ∃ (φ : MProgram BA2 Bool 2) (F : Set BA2), φ.length = 2 ∧ Recognizes φ F (parityLang 2) := by
  let φ : MProgram BA2 Bool 2 :=
    [((0 : Fin 2), fun b => if b then .a else .one),
     ((1 : Fin 2), fun b => if b then .b else .one)]
  refine ⟨φ, {BA2.a, BA2.b}, rfl, fun z => ?_⟩
  have h01 : (Finset.univ : Finset (Fin 2)) = {0, 1} := by decide
  have hne01 : (0 : Fin 2) ≠ 1 := by decide
  have hfilt : (Finset.univ.filter (fun i : Fin 2 => z i = true)).card =
      (if z 0 then 1 else 0) + (if z 1 then 1 else 0) := by
    rw [h01, Finset.filter_insert, Finset.filter_singleton]
    cases hz0 : z 0 <;> cases hz1 : z 1 <;> simp [hne01]
  simp only [φ, MProgram.eval_cons, MProgram.eval_nil, mul_one, Set.mem_insert_iff,
    Set.mem_singleton_iff, parityLang, Set.mem_ofPred_eq, hfilt]
  cases z 0 <;> cases z 1 <;> decide

end AntiVacuityAndAxioms

#print axioms ba2_aperiodic
#print axioms ba2_all_subgroups_trivial
#print axioms ba2_inverse_monoid
#print axioms lemma7_ba2_divides_u1_wreath_c2
#print axioms lemma1_pure_literal_normal_form
#print axioms lemma1_prefix_sum_char
#print axioms lemma2_walk_length_and_endpoint
#print axioms lemma2_witnesses
#print axioms lemma2_Phi_recognizes_Mm
#print axioms lemma3_Lm_card_bound
#print axioms lemma4_weight_forcing
#print axioms theorem1_ba2_exp_lower_bound
#print axioms theorem1_ba2_all_N_ge_24
#print axioms corollary1_ba2_not_plp
#print axioms corollary1_ba2_not_plp_any_alphabet
#print axioms lemma6_ba2_not_parity
#print axioms lemma6_ba2_not_universal
#print axioms lemma6_ba2_not_universal_any_alphabet
#print axioms theorem_u1_wreath_c2_exact_plp
#print axioms theorem_u1_wreath_c2_has_plp_bool
#print axioms theorem_u1_wreath_c2_has_plp_any_alphabet
#print axioms corollary2_refute_conjecture4
#print axioms corollary2_refute_conjecture4_any_alphabet
#print axioms corollary3_plp_not_closed_under_division
#print axioms corollary3_plp_not_closed_under_division_any_alphabet
#print axioms corollary3_explicit_poly_u1c2_vs_exp_ba2
#print axioms sanity_Phi1_nonvacuous
#print axioms sanity_ba2_recognizes_parity2

end OpenMath.Tesson2001PlpBa2
