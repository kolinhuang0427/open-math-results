import Mathlib.Algebra.MvPolynomial.Basic
import Mathlib.Algebra.MvPolynomial.Funext
import Mathlib.RingTheory.MvPolynomial.Homogeneous
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Data.Nat.Log
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Data.Fintype.Powerset
import Mathlib.Tactic

/-!
# Settling Jukna's Problem 3: Extending Schnorr's Criterion to Monotone Counting Circuits

This module formalizes the complete settlement of Problem 3 of Stasys Jukna
(*"Lower Bounds for Monotone Counting Circuits"*, ECCC TR14-169, Dec 2014;
`arXiv:1502.01865v1`, Section 10; *Discrete Applied Mathematics* 213:139–152, 2016),
as proved in `targets/jukna-1502.01865-schnorr-counting/PROOF.md`:

1. **Theorem A (Affirmative Extension for Support-Separated / Multilinear Polynomials and
   Approximating `{∪, *}`-Circuits):**
   Every `{∪, *}`-circuit (even with constant inputs `∅` and `{∅}`) producing a family
   `F ⊆ 2^[n]` has at least `sep(F)` union (`∪`) gates. By Jukna's Lemma 5 (`lem:monic`),
   every monotone `{+, ×}`-circuit (even with arbitrary `ℕ` constants) counting
   `f ∈ ℕ[x_0, ..., x_{n-1}]` on `{0, 1}^n` has at least `sep(sup(f))` addition gates.
   In particular, for every multilinear separated polynomial `f` (including `Clique_{n,r}`
   for all `r ≥ 2`), `C_{0/1}(f) ≥ C_{0/1}^+(f) ≥ |mon(f)| - 1`.

2. **Schnorr's Classical Lower Bound (`C(f) ≥ C^+(f) ≥ |mon(f)| - 1`):**
   Self-contained formal proof that every monotone `{+, ×}`-circuit (even with arbitrary
   `ℕ` constants) computing a separated polynomial `f ∈ ℕ[x_0, ..., x_{n-1}]` over `ℕ^n`
   has at least `|mon(f)| - 1` addition gates.

3. **Theorem B (Exponential Failure for General Non-Multilinear Separated Polynomials):**
   - **Proposition 1:** Lifting any nonempty separated (`2`-cover-free) family `A ⊆ 2^[n]`
     to `f_A(x) = ∑_{S ∈ A} (∏_{i ∈ S} x_i^3)(∏_{j ∉ S} x_j)` gives a separated polynomial
     with `|mon(f_A)| = |A|` (homogeneous of degree `n + 2k` if `A` is `k`-uniform),
     `C(f_A) ≥ |A| - 1`, and a constant-free counting circuit of size
     `(n - 1) + ⌊log_2 |A|⌋ + wt(|A|) - 1 ≤ n - 1 + 2⌊log_2 |A|⌋`.
   - **Corollary B1 (`n = 13` Steiner triple system `S(2, 3, 13)`):**
     Explicit homogeneous degree-19 separated polynomial `f` on `13` variables with
     `|mon(f)| = 26`, `C(f) ≥ 25`, and `C_{0/1}(f) ≤ 18` (`12` multiplications, `6` additions,
     zero constants).
   - **Corollary B2:** Explicit uniform `2^{Ω(√n)}` separation via `Clique_{2m, m}` and
     asymptotic `2^{Ω(n)}` vs `O(n)` separation (`|mon(f)| > (1/2) (27/23)^{n/2}` vs
     `C_{0/1}(f) ≤ 3n`) for every `n ≥ 25`.
-/

namespace OpenMath.Jukna2015SchnorrCounting

open scoped BigOperators
open MvPolynomial

/-! ## Section 1: Polynomials, Monomials, Supports, and Separatedness -/

/-- A family of subsets of `Fin n`. -/
abbrev SetFamily (n : ℕ) := Finset (Finset (Fin n))

/-- The support family `sup(f) ⊆ 2^[n]` of a polynomial `f ∈ ℕ[x_0, ..., x_{n-1}]`. -/
noncomputable def polySupport {n : ℕ} (f : MvPolynomial (Fin n) ℕ) : SetFamily n :=
  f.support.image Finsupp.support

/-- A polynomial in `ℕ[x_0, ..., x_{n-1}]` is multilinear if every exponent is in `{0, 1}`. -/
def IsMultilinear {n : ℕ} (f : MvPolynomial (Fin n) ℕ) : Prop :=
  ∀ e ∈ f.support, ∀ i : Fin n, e i ≤ 1

/-- A polynomial `f` is separated (Schnorr 1976 / Jukna 2015) if for all distinct monomials
`p ≠ q` of `f`, their product `p * q` (exponent vector `p + q`) is not divisible by any
third monomial `r ∉ {p, q}` of `f`. -/
def IsPolySeparated {n : ℕ} (f : MvPolynomial (Fin n) ℕ) : Prop :=
  ∀ p ∈ f.support, ∀ q ∈ f.support, p ≠ q → ∀ r ∈ f.support, r ≤ p + q → r = p ∨ r = q

/-- Divisibility of monic monomials in `ℕ[x_0, ..., x_{n-1}]` is coordinatewise `≤`. -/
lemma monomial_dvd_monomial_mul_iff {n : ℕ} (p q r : Fin n →₀ ℕ) :
    (MvPolynomial.monomial r (1 : ℕ) ∣
        MvPolynomial.monomial p 1 * MvPolynomial.monomial q 1) ↔ r ≤ p + q := by
  rw [MvPolynomial.monomial_mul_monomial, one_mul]
  constructor
  · rintro ⟨g, hg⟩
    have hcoeff : (MvPolynomial.monomial (p + q) (1 : ℕ)).coeff (p + q) = 1 := by simp
    rw [hg, MvPolynomial.coeff_monomial_mul'] at hcoeff
    by_cases hle : r ≤ p + q
    · exact hle
    · simp [hle] at hcoeff
  · intro hle
    refine ⟨MvPolynomial.monomial (p + q - r) 1, ?_⟩
    rw [MvPolynomial.monomial_mul_monomial, one_mul]
    have hadd : r + (p + q - r) = p + q := by
      ext i
      exact Nat.add_sub_cancel' (hle i)
    rw [hadd]

/-- A set family `F ⊆ 2^[n]` is separated (`2`-cover-free) if no `Z ∈ F \ {X, Y}` is
contained in `X ∪ Y` for distinct `X, Y ∈ F`. -/
def IsFamilySeparated {n : ℕ} (F : SetFamily n) : Prop :=
  ∀ X ∈ F, ∀ Y ∈ F, X ≠ Y → ∀ Z ∈ F, Z ⊆ X ∪ Y → Z = X ∨ Z = Y

/-- Definition 1 (`PROOF.md`): `P ⊆ F` is separated inside `F` if for all distinct `X, Y ∈ P`
and every `Z ∈ F`, `Z ⊆ X ∪ Y → Z ∈ {X, Y}`. -/
def IsSeparatedInside {n : ℕ} (P F : SetFamily n) : Prop :=
  P ⊆ F ∧ ∀ X ∈ P, ∀ Y ∈ P, X ≠ Y → ∀ Z ∈ F, Z ⊆ X ∪ Y → Z = X ∨ Z = Y

/-- Definition 1 (`PROOF.md`): `sep(F) := max { |P| - 1 : P ⊆ F separated inside F }`,
with `sep(∅) = 0`. -/
noncomputable def sepNum {n : ℕ} (F : SetFamily n) : ℕ :=
  letI := Classical.decPred (fun P : SetFamily n => IsSeparatedInside P F)
  (F.powerset.filter (fun P => IsSeparatedInside P F)).sup (fun P => P.card - 1)

lemma isSeparatedInside_empty {n : ℕ} (F : SetFamily n) : IsSeparatedInside ∅ F :=
  ⟨Finset.empty_subset F, by intro X hX; exact absurd hX (Finset.notMem_empty X)⟩

lemma sepNum_empty {n : ℕ} : sepNum (∅ : SetFamily n) = 0 := by
  unfold sepNum
  apply Nat.eq_zero_of_le_zero
  apply Finset.sup_le
  intro P hP
  simp only [Finset.mem_filter, Finset.mem_powerset] at hP
  have hPe : P = ∅ := Finset.subset_empty.mp hP.1
  simp [hPe]

lemma card_sub_one_le_sepNum {n : ℕ} {P F : SetFamily n} (hP : IsSeparatedInside P F) :
    P.card - 1 ≤ sepNum F := by
  unfold sepNum
  let _ := Classical.decPred (fun Q : SetFamily n => IsSeparatedInside Q F)
  have hmem : P ∈ F.powerset.filter (fun Q => IsSeparatedInside Q F) := by
    rw [Finset.mem_filter, Finset.mem_powerset]
    exact ⟨hP.1, hP⟩
  exact Finset.le_sup (f := fun Q : SetFamily n => Q.card - 1) hmem

lemma exists_sepInside_eq_sepNum {n : ℕ} (F : SetFamily n) :
    ∃ P : SetFamily n, IsSeparatedInside P F ∧ P.card - 1 = sepNum F := by
  classical
  let S := F.powerset.filter (fun P => IsSeparatedInside P F)
  have hne : S.Nonempty := ⟨∅, by simp [S, isSeparatedInside_empty]⟩
  obtain ⟨P, hPmem, hPeq⟩ := Finset.exists_mem_eq_sup S hne (fun P => P.card - 1)
  have hPsep : IsSeparatedInside P F := (Finset.mem_filter.mp hPmem).2
  refine ⟨P, hPsep, ?_⟩
  have hEq : sepNum F = S.sup (fun Q => Q.card - 1) := by
    unfold sepNum
    congr 1
  rw [hEq, hPeq]

lemma sepNum_le_card_sub_one {n : ℕ} (F : SetFamily n) : sepNum F ≤ F.card - 1 := by
  unfold sepNum
  apply Finset.sup_le
  intro P hP
  simp only [Finset.mem_filter, Finset.mem_powerset] at hP
  exact Nat.sub_le_sub_right (Finset.card_le_card hP.1) 1

lemma sepNum_of_isFamilySeparated {n : ℕ} {F : SetFamily n} (hF : IsFamilySeparated F) :
    sepNum F = F.card - 1 :=
  le_antisymm (sepNum_le_card_sub_one F) (card_sub_one_le_sepNum ⟨Finset.Subset.rfl, hF⟩)

lemma sepNum_eq_zero_of_card_le_one {n : ℕ} {F : SetFamily n} (hF : F.card ≤ 1) :
    sepNum F = 0 := by
  have := sepNum_le_card_sub_one F
  omega

lemma isSeparatedInside_inter {n : ℕ} {P F F' : SetFamily n}
    (hP : IsSeparatedInside P F) (hF' : F' ⊆ F) :
    IsSeparatedInside (P ∩ F') F' := by
  refine ⟨Finset.inter_subset_right, ?_⟩
  intro X hX Y hY hXY Z hZ hsub
  exact hP.2 X (Finset.mem_of_mem_inter_left hX) Y (Finset.mem_of_mem_inter_left hY) hXY
    Z (hF' hZ) hsub

/-- For multilinear polynomials, the exponent-vector map `e ↦ e.support` is injective on `f.support`. -/
lemma multilinear_support_injOn {n : ℕ} {f : MvPolynomial (Fin n) ℕ} (hf : IsMultilinear f) :
    Set.InjOn Finsupp.support (f.support : Set (Fin n →₀ ℕ)) := by
  intro e₁ he₁ e₂ he₂ heq
  ext i
  have h1 : e₁ i ≤ 1 := hf e₁ he₁ i
  have h2 : e₂ i ≤ 1 := hf e₂ he₂ i
  have hiff : e₁ i ≠ 0 ↔ e₂ i ≠ 0 := by
    simp only [← Finsupp.mem_support_iff, heq]
  omega

lemma multilinear_card_polySupport {n : ℕ} {f : MvPolynomial (Fin n) ℕ} (hf : IsMultilinear f) :
    (polySupport f).card = f.support.card :=
  Finset.card_image_of_injOn (multilinear_support_injOn hf)

/-- For a multilinear polynomial `f`, polynomial separatedness is equivalent to set-family
separatedness of `sup(f)`. -/
lemma multilinear_isPolySeparated_iff {n : ℕ} {f : MvPolynomial (Fin n) ℕ} (hf : IsMultilinear f) :
    IsPolySeparated f ↔ IsFamilySeparated (polySupport f) := by
  have hinj := multilinear_support_injOn hf
  have hle_iff : ∀ p ∈ f.support, ∀ q ∈ f.support, ∀ r ∈ f.support,
      r ≤ p + q ↔ r.support ⊆ p.support ∪ q.support := by
    intro p hp q hq r hr
    constructor
    · intro hle i hi
      rw [Finset.mem_union, Finsupp.mem_support_iff, Finsupp.mem_support_iff]
      rw [Finsupp.mem_support_iff] at hi
      have h := hle i
      rw [Finsupp.add_apply] at h
      omega
    · intro hsub i
      rw [Finsupp.add_apply]
      by_cases hr0 : r i = 0
      · omega
      · have hri : i ∈ r.support := Finsupp.mem_support_iff.mpr hr0
        have hi := hsub hri
        rw [Finset.mem_union, Finsupp.mem_support_iff, Finsupp.mem_support_iff] at hi
        have hr1 : r i ≤ 1 := hf r hr i
        omega
  constructor
  · intro hsep X hX Y hY hXY Z hZ hsub
    obtain ⟨p, hp, rfl⟩ := Finset.mem_image.mp hX
    obtain ⟨q, hq, rfl⟩ := Finset.mem_image.mp hY
    obtain ⟨r, hr, rfl⟩ := Finset.mem_image.mp hZ
    have hpq : p ≠ q := fun h => hXY (congrArg Finsupp.support h)
    have hrle : r ≤ p + q := (hle_iff p hp q hq r hr).mpr hsub
    rcases hsep p hp q hq hpq r hr hrle with rfl | rfl
    · exact Or.inl rfl
    · exact Or.inr rfl
  · intro hsep p hp q hq hpq r hr hrle
    have hX : p.support ∈ polySupport f := Finset.mem_image_of_mem _ hp
    have hY : q.support ∈ polySupport f := Finset.mem_image_of_mem _ hq
    have hZ : r.support ∈ polySupport f := Finset.mem_image_of_mem _ hr
    have hXY : p.support ≠ q.support := fun h => hpq (hinj hp hq h)
    have hsub : r.support ⊆ p.support ∪ q.support := (hle_iff p hp q hq r hr).mp hrle
    rcases hsep p.support hX q.support hY hXY r.support hZ hsub with h | h
    · exact Or.inl (hinj hr hp h)
    · exact Or.inr (hinj hr hq h)

/-! ## Section 2: Monotone `{+, ×}`-Circuits, Counting vs Computing, and Jukna Lemma 5 -/

/-- A wire in an arithmetic circuit on `n` variables at gate depth `m`. -/
inductive ArithWire (n m : ℕ) where
  | var (i : Fin n)
  | const (c : ℕ)
  | gate (g : Fin m)
  deriving DecidableEq

/-- Binary monotone arithmetic operations. -/
inductive ArithOp where
  | add
  | mul
  deriving DecidableEq

/-- A fanin-2 gate at topological index `m` in a monotone `{+, ×}`-circuit. -/
structure ArithGate (n m : ℕ) where
  op : ArithOp
  lhs : ArithWire n m
  rhs : ArithWire n m

/-- A monotone `{+, ×}`-circuit DAG on `n` variables (optionally allowing `ℕ` constants). -/
structure ArithCircuit (n : ℕ) where
  size : ℕ
  gates : (g : Fin size) → ArithGate n g.val
  output : ArithWire n size

/-- Predicate that a wire uses no constant input. -/
def ArithWire.IsConstFree {n m : ℕ} : ArithWire n m → Prop
  | .var _ => True
  | .const _ => False
  | .gate _ => True

/-- Predicate that a gate uses no constant input. -/
def ArithGate.IsConstFree {n m : ℕ} (G : ArithGate n m) : Prop :=
  G.lhs.IsConstFree ∧ G.rhs.IsConstFree

/-- Predicate that a `{+, ×}`-circuit uses only variable inputs `x_0, ..., x_{n-1}`
(Jukna's primary constant-free model). -/
def ArithCircuit.IsConstFree {n : ℕ} (C : ArithCircuit n) : Prop :=
  (∀ g : Fin C.size, (C.gates g).IsConstFree) ∧ C.output.IsConstFree

/-- Number of addition (`+`) gates in a `{+, ×}`-circuit. -/
def ArithCircuit.addGateCount {n : ℕ} (C : ArithCircuit n) : ℕ :=
  (Finset.univ.filter (fun g : Fin C.size => (C.gates g).op = .add)).card

/-- Number of multiplication (`×`) gates in a `{+, ×}`-circuit. -/
def ArithCircuit.mulGateCount {n : ℕ} (C : ArithCircuit n) : ℕ :=
  (Finset.univ.filter (fun g : Fin C.size => (C.gates g).op = .mul)).card

lemma ArithCircuit.addGateCount_add_mulGateCount {n : ℕ} (C : ArithCircuit n) :
    C.addGateCount + C.mulGateCount = C.size := by
  unfold addGateCount mulGateCount
  have hdisj : Disjoint
      (Finset.univ.filter (fun g : Fin C.size => (C.gates g).op = .add))
      (Finset.univ.filter (fun g : Fin C.size => (C.gates g).op = .mul)) := by
    rw [Finset.disjoint_left]
    intro g h1 h2
    simp only [Finset.mem_filter, Finset.mem_univ, true_and] at h1 h2
    rw [h1] at h2; cases h2
  have hunion :
      (Finset.univ.filter (fun g : Fin C.size => (C.gates g).op = .add)) ∪
      (Finset.univ.filter (fun g : Fin C.size => (C.gates g).op = .mul)) = Finset.univ := by
    ext g
    simp only [Finset.mem_union, Finset.mem_filter, Finset.mem_univ, true_and, iff_true]
    cases (C.gates g).op <;> simp
  rw [← Finset.card_union_of_disjoint hdisj, hunion, Finset.card_univ, Fintype.card_fin]

lemma ArithCircuit.addGateCount_le_size {n : ℕ} (C : ArithCircuit n) :
    C.addGateCount ≤ C.size := by
  have := C.addGateCount_add_mulGateCount
  omega

/-- Syntactic evaluation of a wire given gate values up to `m`. -/
noncomputable def evalArithWire {n m : ℕ} (vals : Fin m → MvPolynomial (Fin n) ℕ) :
    ArithWire n m → MvPolynomial (Fin n) ℕ
  | .var i => MvPolynomial.X i
  | .const c => MvPolynomial.C c
  | .gate g => vals g

/-- Syntactic polynomial produced at gate `g` of `C`. -/
noncomputable def ArithCircuit.evalGate {n : ℕ} (C : ArithCircuit n) (g : Fin C.size) :
    MvPolynomial (Fin n) ℕ :=
  let G := C.gates g
  let l := evalArithWire (fun h : Fin g.val => C.evalGate ⟨h.val, lt_trans h.isLt g.isLt⟩) G.lhs
  let r := evalArithWire (fun h : Fin g.val => C.evalGate ⟨h.val, lt_trans h.isLt g.isLt⟩) G.rhs
  match G.op with
  | .add => l + r
  | .mul => l * r
termination_by g.val

/-- Syntactic polynomial produced at a wire of `C` at depth `m ≤ C.size`. -/
noncomputable def ArithCircuit.evalWire {n m : ℕ} (C : ArithCircuit n) (hm : m ≤ C.size) :
    ArithWire n m → MvPolynomial (Fin n) ℕ
  | .var i => MvPolynomial.X i
  | .const c => MvPolynomial.C c
  | .gate g => C.evalGate ⟨g.val, lt_of_lt_of_le g.isLt hm⟩

/-- Syntactic polynomial produced at the output wire of `C`. -/
noncomputable def ArithCircuit.evalPoly {n : ℕ} (C : ArithCircuit n) : MvPolynomial (Fin n) ℕ :=
  C.evalWire le_rfl C.output

lemma ArithCircuit.evalGate_eq {n : ℕ} (C : ArithCircuit n) (g : Fin C.size) :
    C.evalGate g =
      match (C.gates g).op with
      | .add => C.evalWire (le_of_lt g.isLt) (C.gates g).lhs +
                C.evalWire (le_of_lt g.isLt) (C.gates g).rhs
      | .mul => C.evalWire (le_of_lt g.isLt) (C.gates g).lhs *
                C.evalWire (le_of_lt g.isLt) (C.gates g).rhs := by
  rw [ArithCircuit.evalGate]
  have hwire : ∀ (w : ArithWire n g.val),
      evalArithWire (fun h : Fin g.val => C.evalGate ⟨h.val, lt_trans h.isLt g.isLt⟩) w =
      C.evalWire (le_of_lt g.isLt) w := by
    intro w
    cases w <;> rfl
  rw [hwire, hwire]

/-- `C` *computes* `f` if `F(a) = f(a)` for all `a ∈ ℕ^n` (Jukna `1502.01865` §1). -/
def ComputesPoly {n : ℕ} (C : ArithCircuit n) (f : MvPolynomial (Fin n) ℕ) : Prop :=
  ∀ a : Fin n → ℕ, MvPolynomial.eval a C.evalPoly = MvPolynomial.eval a f

/-- `C` *counts* `f` if `F(a) = f(a)` for all `a ∈ {0, 1}^n` (Jukna `1502.01865` §1). -/
def CountsPoly {n : ℕ} (C : ArithCircuit n) (f : MvPolynomial (Fin n) ℕ) : Prop :=
  ∀ a : Fin n → Bool,
    MvPolynomial.eval (fun i => if a i then 1 else 0) C.evalPoly =
    MvPolynomial.eval (fun i => if a i then 1 else 0) f

/-- Two polynomials in `ℕ[x_0, ..., x_{n-1}]` agreeing on `ℕ^n` are syntactically identical. -/
theorem mvPoly_nat_funext {n : ℕ} {F f : MvPolynomial (Fin n) ℕ}
    (h : ∀ a : Fin n → ℕ, MvPolynomial.eval a F = MvPolynomial.eval a f) : F = f := by
  apply MvPolynomial.map_injective (Nat.castRingHom ℤ) Nat.cast_injective
  let s : Fin n → Set ℤ := fun _ => Set.range (Nat.cast : ℕ → ℤ)
  have hs : ∀ i, (s i).Infinite := fun _ => Set.infinite_range_of_injective Nat.cast_injective
  refine MvPolynomial.funext_set s hs ?_
  intro x hx
  have hx' : ∀ i : Fin n, ∃ a : ℕ, (a : ℤ) = x i := fun i => hx i (Set.mem_univ i)
  choose a ha using hx'
  have hax : x = fun i => ((a i : ℕ) : ℤ) := funext fun i => (ha i).symm
  rw [hax]
  have heval_cast : ∀ (g : MvPolynomial (Fin n) ℕ) (a : Fin n → ℕ),
      MvPolynomial.eval (fun i => ((a i : ℕ) : ℤ))
        (MvPolynomial.map (Nat.castRingHom ℤ) g) =
      ((MvPolynomial.eval a g : ℕ) : ℤ) := by
    intro g a
    induction g using MvPolynomial.induction_on with
    | C c => simp
    | add p q hp hq => simp [hp, hq]
    | mul_X p i hp => simp [hp]
  rw [heval_cast F a, heval_cast f a, h a]

theorem computesPoly_iff_eq {n : ℕ} (C : ArithCircuit n) (f : MvPolynomial (Fin n) ℕ) :
    ComputesPoly C f ↔ C.evalPoly = f :=
  ⟨mvPoly_nat_funext, fun h a => by rw [h]⟩

/-- Evaluation of `g ∈ ℕ[x_0, ..., x_{n-1}]` at the indicator vector of `S ⊆ Fin n`. -/
noncomputable def evalBool {n : ℕ} (g : MvPolynomial (Fin n) ℕ) (S : Finset (Fin n)) : ℕ :=
  MvPolynomial.eval (fun i => if i ∈ S then (1 : ℕ) else 0) g

/-- Coefficient of subset `T` in the multilinearization `ḡ` of `g`. -/
noncomputable def mlCoeff {n : ℕ} (g : MvPolynomial (Fin n) ℕ) (T : Finset (Fin n)) : ℕ :=
  ∑ e ∈ g.support.filter (fun e => e.support = T), g.coeff e

lemma prod_indicator_eq_ite {n : ℕ} (e : Fin n →₀ ℕ) (S : Finset (Fin n)) :
    (∏ i : Fin n, (if i ∈ S then (1 : ℕ) else 0) ^ e i) =
      if e.support ⊆ S then 1 else 0 := by
  by_cases hsub : e.support ⊆ S
  · rw [ite_eq_left hsub]
    apply Finset.prod_eq_one
    intro i _
    by_cases hi : i ∈ S
    · simp [hi]
    · have he0 : e i = 0 := by
        by_contra hne
        exact hi (hsub (Finsupp.mem_support_iff.mpr hne))
      simp [hi, he0]
  · rw [ite_eq_right hsub]
    obtain ⟨i, hi, hiS⟩ := Finset.not_subset.mp hsub
    apply Finset.prod_eq_zero (Finset.mem_univ i)
    rw [ite_eq_right hiS]
    exact zero_pow (Finsupp.mem_support_iff.mp hi)

lemma evalBool_eq_sum_mlCoeff {n : ℕ} (g : MvPolynomial (Fin n) ℕ) (S : Finset (Fin n)) :
    evalBool g S = ∑ T ∈ S.powerset, mlCoeff g T := by
  unfold evalBool mlCoeff
  rw [MvPolynomial.eval_eq']
  have h1 :
      ∑ e ∈ g.support, g.coeff e * (∏ i : Fin n, (if i ∈ S then (1 : ℕ) else 0) ^ e i) =
      ∑ e ∈ g.support.filter (fun e => e.support ⊆ S), g.coeff e := by
    rw [Finset.sum_filter]
    apply Finset.sum_congr rfl
    intro e _
    rw [prod_indicator_eq_ite]
    split_ifs <;> simp
  rw [h1]
  rw [← Finset.sum_fiberwise_of_maps_to (g := Finsupp.support)
      (t := S.powerset) (s := g.support.filter (fun e => e.support ⊆ S))]
  · apply Finset.sum_congr rfl
    intro T hT
    have hTS : T ⊆ S := Finset.mem_powerset.mp hT
    congr 1
    ext e
    simp only [Finset.mem_filter]
    constructor
    · rintro ⟨⟨he, _⟩, rfl⟩; exact ⟨he, rfl⟩
    · rintro ⟨he, rfl⟩; exact ⟨⟨he, hTS⟩, rfl⟩
  · intro e he
    rw [Finset.mem_powerset]
    exact (Finset.mem_filter.mp he).2

lemma mem_polySupport_iff_mlCoeff_pos {n : ℕ} (g : MvPolynomial (Fin n) ℕ) (T : Finset (Fin n)) :
    T ∈ polySupport g ↔ 0 < mlCoeff g T := by
  unfold polySupport mlCoeff
  constructor
  · intro hT
    obtain ⟨e, he, rfl⟩ := Finset.mem_image.mp hT
    have hpos : 0 < g.coeff e := Nat.pos_of_ne_zero (MvPolynomial.mem_support_iff.mp he)
    have hmem : e ∈ g.support.filter (fun e' => e'.support = e.support) := by
      simp [he]
    exact lt_of_lt_of_le hpos (Finset.single_le_sum (fun _ _ => Nat.zero_le _) hmem)
  · intro hpos
    by_contra hnot
    have hempty : g.support.filter (fun e => e.support = T) = ∅ := by
      rw [Finset.filter_eq_empty_iff]
      intro e he hEq
      exact hnot (Finset.mem_image.mpr ⟨e, he, hEq⟩)
    rw [hempty, Finset.sum_empty] at hpos
    exact lt_irrefl 0 hpos

/-- **Jukna Lemma 5 (`lem:monic`):** If `F, f ∈ ℕ[x_0, ..., x_{n-1}]` agree on `{0, 1}^n`,
then their multilinearizations coincide (`mlCoeff F = mlCoeff f`), and hence
`sup(F) = sup(f)`. -/
theorem mlCoeff_eq_of_evalBool_eq {n : ℕ} {F f : MvPolynomial (Fin n) ℕ}
    (h : ∀ S : Finset (Fin n), evalBool F S = evalBool f S) :
    ∀ T : Finset (Fin n), mlCoeff F T = mlCoeff f T := by
  intro T
  induction hcard : T.card using Nat.strong_induction_on generalizing T with
  | _ k ih =>
    have hev := h T
    rw [evalBool_eq_sum_mlCoeff, evalBool_eq_sum_mlCoeff] at hev
    have hTmem : T ∈ T.powerset := Finset.mem_powerset_self T
    rw [← Finset.add_sum_erase _ _ hTmem, ← Finset.add_sum_erase _ _ hTmem] at hev
    have hrest :
        ∑ U ∈ T.powerset.erase T, mlCoeff F U = ∑ U ∈ T.powerset.erase T, mlCoeff f U := by
      apply Finset.sum_congr rfl
      intro U hU
      have hUmem := Finset.mem_erase.mp hU
      have hUss : U ⊂ T := Finset.ssubset_iff_subset_ne.mpr ⟨Finset.mem_powerset.mp hUmem.2, hUmem.1⟩
      have hlt : U.card < k := hcard ▸ Finset.card_lt_card hUss
      exact ih U.card hlt U rfl
    rw [hrest] at hev
    exact Nat.add_right_cancel hev

theorem polySupport_eq_of_counts {n : ℕ} {C : ArithCircuit n} {f : MvPolynomial (Fin n) ℕ}
    (h : CountsPoly C f) : polySupport C.evalPoly = polySupport f := by
  have hev : ∀ S : Finset (Fin n), evalBool C.evalPoly S = evalBool f S := by
    intro S
    have hS := h (fun i => decide (i ∈ S))
    simpa [evalBool] using hS
  have hml := mlCoeff_eq_of_evalBool_eq hev
  ext T
  rw [mem_polySupport_iff_mlCoeff_pos, mem_polySupport_iff_mlCoeff_pos, hml T]

/-! ## Section 3: Approximating `{∪, *}`-Circuits and Proof of Theorem A -/

/-- Set-theoretic join `A * B := { X ∪ Y : X ∈ A, Y ∈ B }`. -/
def setJoin {n : ℕ} (A B : SetFamily n) : SetFamily n :=
  (A ×ˢ B).image fun p => p.1 ∪ p.2

lemma mem_setJoin {n : ℕ} {A B : SetFamily n} {S : Finset (Fin n)} :
    S ∈ setJoin A B ↔ ∃ X ∈ A, ∃ Y ∈ B, X ∪ Y = S := by
  unfold setJoin
  simp only [Finset.mem_image, Finset.mem_product, Prod.exists]
  constructor
  · rintro ⟨X, Y, ⟨hX, hY⟩, rfl⟩; exact ⟨X, hX, Y, hY, rfl⟩
  · rintro ⟨X, hX, Y, hY, rfl⟩; exact ⟨X, Y, ⟨hX, hY⟩, rfl⟩

@[simp] lemma setJoin_empty_left {n : ℕ} (B : SetFamily n) : setJoin ∅ B = ∅ := by
  ext S; simp [mem_setJoin]

@[simp] lemma setJoin_empty_right {n : ℕ} (A : SetFamily n) : setJoin A ∅ = ∅ := by
  ext S; simp [mem_setJoin]

@[simp] lemma setJoin_unit_left {n : ℕ} (B : SetFamily n) : setJoin {∅} B = B := by
  ext S; simp [mem_setJoin]

@[simp] lemma setJoin_unit_right {n : ℕ} (A : SetFamily n) : setJoin A {∅} = A := by
  ext S; simp [mem_setJoin]

lemma setJoin_comm {n : ℕ} (A B : SetFamily n) : setJoin A B = setJoin B A := by
  ext S
  simp only [mem_setJoin]
  constructor
  · rintro ⟨X, hX, Y, hY, rfl⟩; exact ⟨Y, hY, X, hX, Finset.union_comm Y X⟩
  · rintro ⟨Y, hY, X, hX, rfl⟩; exact ⟨X, hX, Y, hY, Finset.union_comm X Y⟩

lemma setJoin_assoc {n : ℕ} (A B C : SetFamily n) :
    setJoin (setJoin A B) C = setJoin A (setJoin B C) := by
  ext S
  simp only [mem_setJoin]
  constructor
  · rintro ⟨XY, ⟨X, hX, Y, hY, rfl⟩, Z, hZ, rfl⟩
    exact ⟨X, hX, Y ∪ Z, ⟨Y, hY, Z, hZ, rfl⟩, (Finset.union_assoc X Y Z).symm⟩
  · rintro ⟨X, hX, YZ, ⟨Y, hY, Z, hZ, rfl⟩, rfl⟩
    exact ⟨X ∪ Y, ⟨X, hX, Y, hY, rfl⟩, Z, hZ, Finset.union_assoc X Y Z⟩

lemma setJoin_union_left {n : ℕ} (A B C : SetFamily n) :
    setJoin (A ∪ B) C = setJoin A C ∪ setJoin B C := by
  ext S
  simp only [mem_setJoin, Finset.mem_union]
  constructor
  · rintro ⟨X, hX | hX, Z, hZ, rfl⟩
    · exact Or.inl ⟨X, hX, Z, hZ, rfl⟩
    · exact Or.inr ⟨X, hX, Z, hZ, rfl⟩
  · rintro (⟨X, hX, Z, hZ, rfl⟩ | ⟨X, hX, Z, hZ, rfl⟩)
    · exact ⟨X, Or.inl hX, Z, hZ, rfl⟩
    · exact ⟨X, Or.inr hX, Z, hZ, rfl⟩

lemma setJoin_union_right {n : ℕ} (A B C : SetFamily n) :
    setJoin A (B ∪ C) = setJoin A B ∪ setJoin A C := by
  rw [setJoin_comm, setJoin_union_left, setJoin_comm, setJoin_comm C A]

lemma setJoin_singleton {n : ℕ} (S₁ S₂ : Finset (Fin n)) :
    setJoin ({S₁} : SetFamily n) {S₂} = {S₁ ∪ S₂} := by
  ext S; simp [mem_setJoin, eq_comm]

lemma setJoin_eq_empty_iff {n : ℕ} {A B : SetFamily n} :
    setJoin A B = ∅ ↔ A = ∅ ∨ B = ∅ := by
  constructor
  · intro h
    by_contra hne
    push Not at hne
    obtain ⟨X, hX⟩ := hne.1
    obtain ⟨Y, hY⟩ := hne.2
    have hmem : X ∪ Y ∈ setJoin A B := mem_setJoin.mpr ⟨X, hX, Y, hY, rfl⟩
    rw [h] at hmem
    exact Finset.notMem_empty _ hmem
  · rintro (rfl | rfl) <;> simp

lemma setJoin_mono {n : ℕ} {A A' B B' : SetFamily n} (hA : A ⊆ A') (hB : B ⊆ B') :
    setJoin A B ⊆ setJoin A' B' := by
  intro S hS
  obtain ⟨X, hX, Y, hY, rfl⟩ := mem_setJoin.mp hS
  exact mem_setJoin.mpr ⟨X, hA hX, Y, hB hY, rfl⟩

/-! ### Support-Homomorphism Properties over `ℕ[x_0, ..., x_{n-1}]` -/

lemma support_add_nat {n : ℕ} (f g : MvPolynomial (Fin n) ℕ) :
    (f + g).support = f.support ∪ g.support := by
  ext e
  have hc : (f + g).coeff e = f.coeff e + g.coeff e := map_add (MvPolynomial.lcoeff ℕ e) f g
  simp only [Finset.mem_union, MvPolynomial.mem_support_iff, hc]
  omega

lemma support_mul_nat {n : ℕ} (f g : MvPolynomial (Fin n) ℕ) :
    (f * g).support = (f.support ×ˢ g.support).image (fun p => p.1 + p.2) := by
  ext e
  simp only [Finset.mem_image, Finset.mem_product, MvPolynomial.mem_support_iff]
  rw [MvPolynomial.coeff_mul]
  constructor
  · intro hne
    obtain ⟨⟨a, b⟩, hab, hprod⟩ := Finset.exists_ne_zero_of_sum_ne_zero hne
    rw [Finset.mem_antidiagonal] at hab
    have ha : f.coeff a ≠ 0 := left_ne_zero_of_mul hprod
    have hb : g.coeff b ≠ 0 := right_ne_zero_of_mul hprod
    exact ⟨(a, b), ⟨ha, hb⟩, hab⟩
  · rintro ⟨⟨a, b⟩, ⟨ha, hb⟩, rfl⟩
    have hpos : 0 < f.coeff a * g.coeff b := Nat.mul_pos (Nat.pos_of_ne_zero ha) (Nat.pos_of_ne_zero hb)
    have hmem : (a, b) ∈ Finset.antidiagonal (a + b) := Finset.mem_antidiagonal.mpr rfl
    have hle : f.coeff a * g.coeff b ≤
        ∑ x ∈ Finset.antidiagonal (a + b), f.coeff x.1 * g.coeff x.2 :=
      Finset.single_le_sum (f := fun x : (Fin n →₀ ℕ) × (Fin n →₀ ℕ) => f.coeff x.1 * g.coeff x.2)
        (fun _ _ => Nat.zero_le _) hmem
    exact Nat.ne_of_gt (lt_of_lt_of_le hpos hle)

lemma finsupp_support_add_nat {n : ℕ} (a b : Fin n →₀ ℕ) :
    (a + b).support = a.support ∪ b.support := by
  ext i
  simp only [Finset.mem_union, Finsupp.mem_support_iff, Finsupp.add_apply]
  omega

lemma support_monomial_ne_zero {n : ℕ} {e : Fin n →₀ ℕ} {c : ℕ} (hc : c ≠ 0) :
    (MvPolynomial.monomial e c).support = {e} := by
  ext d
  simp only [MvPolynomial.mem_support_iff, MvPolynomial.coeff_monomial, Finset.mem_singleton]
  by_cases h : e = d
  · subst h; simp [hc]
  · simp [h, Ne.symm h]

lemma polySupport_C {n : ℕ} (c : ℕ) :
    polySupport (MvPolynomial.C c : MvPolynomial (Fin n) ℕ) = if c = 0 then ∅ else {∅} := by
  unfold polySupport
  by_cases hc : c = 0
  · subst hc; simp
  · rw [ite_eq_right hc]
    have hsup : (MvPolynomial.C c : MvPolynomial (Fin n) ℕ).support = {0} := by
      rw [MvPolynomial.C_apply]
      exact support_monomial_ne_zero hc
    rw [hsup]
    simp

lemma polySupport_X {n : ℕ} (i : Fin n) :
    polySupport (MvPolynomial.X i : MvPolynomial (Fin n) ℕ) = {{i}} := by
  unfold polySupport
  rw [MvPolynomial.support_X]
  simp

lemma polySupport_add {n : ℕ} (f g : MvPolynomial (Fin n) ℕ) :
    polySupport (f + g) = polySupport f ∪ polySupport g := by
  unfold polySupport
  rw [support_add_nat, Finset.image_union]

lemma polySupport_mul {n : ℕ} (f g : MvPolynomial (Fin n) ℕ) :
    polySupport (f * g) = setJoin (polySupport f) (polySupport g) := by
  ext S
  simp only [polySupport, mem_setJoin, Finset.mem_image, support_mul_nat, Finset.mem_product]
  constructor
  · rintro ⟨e, ⟨⟨a, b⟩, ⟨ha, hb⟩, rfl⟩, rfl⟩
    exact ⟨a.support, ⟨a, ha, rfl⟩, b.support, ⟨b, hb, rfl⟩, (finsupp_support_add_nat a b).symm⟩
  · rintro ⟨X, ⟨a, ha, rfl⟩, Y, ⟨b, hb, rfl⟩, rfl⟩
    exact ⟨a + b, ⟨(a, b), ⟨ha, hb⟩, rfl⟩, finsupp_support_add_nat a b⟩

/-! ### Approximating `{∪, *}`-Circuits -/

/-- A wire in an approximating `{∪, *}`-circuit on `n` variables (allowing constants `∅` and `{∅}`). -/
inductive SetWire (n m : ℕ) where
  | var (i : Fin n)
  | empty
  | unit
  | gate (g : Fin m)
  deriving DecidableEq

/-- Binary operations of an approximating `{∪, *}`-circuit. -/
inductive SetOp where
  | union
  | join
  deriving DecidableEq

/-- A fanin-2 gate at topological index `m` in a `{∪, *}`-circuit. -/
structure SetGate (n m : ℕ) where
  op : SetOp
  lhs : SetWire n m
  rhs : SetWire n m

/-- An approximating `{∪, *}`-circuit DAG on `n` variables (Jukna `1502.01865` §10). -/
structure SetCircuit (n : ℕ) where
  size : ℕ
  gates : (g : Fin size) → SetGate n g.val
  output : SetWire n size

/-- Number of union (`∪`) gates in a `{∪, *}`-circuit. -/
def SetCircuit.unionGateCount {n : ℕ} (C : SetCircuit n) : ℕ :=
  (Finset.univ.filter (fun g : Fin C.size => (C.gates g).op = .union)).card

/-- Predicate that a wire is not the empty-family constant `∅`. -/
def SetWire.IsNonemptyInput {n m : ℕ} : SetWire n m → Prop
  | .var _ => True
  | .empty => False
  | .unit => True
  | .gate _ => True

/-- Predicate that no wire in `C` uses the `∅` constant (every input is `{i}` or `{∅}`). -/
def SetCircuit.HasNoEmptyWire {n : ℕ} (C : SetCircuit n) : Prop :=
  (∀ g : Fin C.size, (C.gates g).lhs.IsNonemptyInput ∧ (C.gates g).rhs.IsNonemptyInput) ∧
  C.output.IsNonemptyInput

/-- Evaluate a `SetWire` given gate values up to `m`. -/
def evalSetWire {n m : ℕ} (vals : Fin m → SetFamily n) : SetWire n m → SetFamily n
  | .var i => {{i}}
  | .empty => ∅
  | .unit => {∅}
  | .gate g => vals g

/-- Family computed at gate `g` of `C`. -/
def SetCircuit.evalGate {n : ℕ} (C : SetCircuit n) (g : Fin C.size) : SetFamily n :=
  let G := C.gates g
  let l := evalSetWire (fun h : Fin g.val => C.evalGate ⟨h.val, lt_trans h.isLt g.isLt⟩) G.lhs
  let r := evalSetWire (fun h : Fin g.val => C.evalGate ⟨h.val, lt_trans h.isLt g.isLt⟩) G.rhs
  match G.op with
  | .union => l ∪ r
  | .join => setJoin l r
termination_by g.val

/-- Family computed at a wire of `C` at depth `m ≤ C.size`. -/
def SetCircuit.evalWire {n m : ℕ} (C : SetCircuit n) (hm : m ≤ C.size) :
    SetWire n m → SetFamily n
  | .var i => {{i}}
  | .empty => ∅
  | .unit => {∅}
  | .gate g => C.evalGate ⟨g.val, lt_of_lt_of_le g.isLt hm⟩

/-- Family produced at the output wire of `C`. -/
def SetCircuit.evalSet {n : ℕ} (C : SetCircuit n) : SetFamily n :=
  C.evalWire le_rfl C.output

lemma SetCircuit.evalGate_eq {n : ℕ} (C : SetCircuit n) (g : Fin C.size) :
    C.evalGate g =
      match (C.gates g).op with
      | .union => C.evalWire (le_of_lt g.isLt) (C.gates g).lhs ∪
                  C.evalWire (le_of_lt g.isLt) (C.gates g).rhs
      | .join => setJoin (C.evalWire (le_of_lt g.isLt) (C.gates g).lhs)
                         (C.evalWire (le_of_lt g.isLt) (C.gates g).rhs) := by
  rw [SetCircuit.evalGate]
  have hwire : ∀ (w : SetWire n g.val),
      evalSetWire (fun h : Fin g.val => C.evalGate ⟨h.val, lt_trans h.isLt g.isLt⟩) w =
      C.evalWire (le_of_lt g.isLt) w := by
    intro w
    cases w <;> rfl
  rw [hwire, hwire]

/-! ### Circuit-to-Set Reduction (`ArithCircuit` -> `SetCircuit`) -/

def ArithWire.toSetWire {n m : ℕ} : ArithWire n m → SetWire n m
  | .var i => .var i
  | .const 0 => .empty
  | .const (_ + 1) => .unit
  | .gate g => .gate g

def ArithOp.toSetOp : ArithOp → SetOp
  | .add => .union
  | .mul => .join

def ArithGate.toSetGate {n m : ℕ} (G : ArithGate n m) : SetGate n m :=
  ⟨G.op.toSetOp, G.lhs.toSetWire, G.rhs.toSetWire⟩

/-- Replace `x_i ↦ {{i}}`, `0 ↦ ∅`, `c ≥ 1 ↦ {∅}`, `+ ↦ ∪`, `× ↦ *`. -/
def ArithCircuit.toSetCircuit {n : ℕ} (C : ArithCircuit n) : SetCircuit n where
  size := C.size
  gates := fun g => (C.gates g).toSetGate
  output := C.output.toSetWire

lemma ArithCircuit.toSetCircuit_unionGateCount {n : ℕ} (C : ArithCircuit n) :
    C.toSetCircuit.unionGateCount = C.addGateCount := by
  unfold SetCircuit.unionGateCount ArithCircuit.addGateCount
  change (Finset.univ.filter (fun g : Fin C.size => ((C.gates g).op.toSetOp) = .union)).card =
    (Finset.univ.filter (fun g : Fin C.size => (C.gates g).op = .add)).card
  congr 1
  ext g
  rw [Finset.mem_filter, Finset.mem_filter]
  cases h : (C.gates g).op <;> simp [ArithOp.toSetOp]

lemma ArithCircuit.toSetCircuit_evalGate {n : ℕ} (C : ArithCircuit n) :
    ∀ g : Fin C.size, C.toSetCircuit.evalGate g = polySupport (C.evalGate g) := by
  intro g
  induction hidx : g.val using Nat.strong_induction_on generalizing g with
  | _ k ih =>
    have hwire : ∀ (w : ArithWire n g.val),
        C.toSetCircuit.evalWire (le_of_lt g.isLt) w.toSetWire =
        polySupport (C.evalWire (le_of_lt g.isLt) w) := by
      intro w
      cases w with
      | var i => simp [ArithWire.toSetWire, SetCircuit.evalWire, ArithCircuit.evalWire, polySupport_X]
      | const c =>
        cases c with
        | zero =>
          dsimp only [ArithWire.toSetWire, SetCircuit.evalWire, ArithCircuit.evalWire]
          rw [polySupport_C]; simp
        | succ c' =>
          dsimp only [ArithWire.toSetWire, SetCircuit.evalWire, ArithCircuit.evalWire]
          rw [polySupport_C]; simp
      | gate h =>
        simp only [ArithWire.toSetWire, SetCircuit.evalWire, ArithCircuit.evalWire]
        exact ih h.val (hidx ▸ h.isLt) ⟨h.val, lt_trans h.isLt g.isLt⟩ rfl
    rw [C.toSetCircuit.evalGate_eq g, C.evalGate_eq g]
    change (match (C.gates g).op.toSetOp with
      | .union => C.toSetCircuit.evalWire (le_of_lt g.isLt) (C.gates g).lhs.toSetWire ∪
                  C.toSetCircuit.evalWire (le_of_lt g.isLt) (C.gates g).rhs.toSetWire
      | .join => setJoin (C.toSetCircuit.evalWire (le_of_lt g.isLt) (C.gates g).lhs.toSetWire)
                         (C.toSetCircuit.evalWire (le_of_lt g.isLt) (C.gates g).rhs.toSetWire)) = _
    cases (C.gates g).op with
    | add =>
      simp only [ArithOp.toSetOp, hwire, polySupport_add]
    | mul =>
      simp only [ArithOp.toSetOp, hwire, polySupport_mul]

lemma ArithCircuit.toSetCircuit_evalSet {n : ℕ} (C : ArithCircuit n) :
    C.toSetCircuit.evalSet = polySupport C.evalPoly := by
  unfold SetCircuit.evalSet ArithCircuit.evalPoly
  change C.toSetCircuit.evalWire le_rfl C.output.toSetWire = polySupport (C.evalWire le_rfl C.output)
  cases hw : C.output with
  | var i => simp [ArithWire.toSetWire, SetCircuit.evalWire, ArithCircuit.evalWire, polySupport_X]
  | const c =>
    cases c with
    | zero =>
      dsimp only [ArithWire.toSetWire, SetCircuit.evalWire, ArithCircuit.evalWire]
      rw [polySupport_C]; simp
    | succ c' =>
      dsimp only [ArithWire.toSetWire, SetCircuit.evalWire, ArithCircuit.evalWire]
      rw [polySupport_C]; simp
  | gate g =>
    exact C.toSetCircuit_evalGate g

/-! ### Propagating Out `∅`-Valued Gates Without Re-Indexing -/

/-- Eliminate all `∅`-valued gates/inputs from a `{∪, *}`-circuit with nonempty output,
preserving gate indices and never increasing the number of `∪`-gates. -/
def SetCircuit.pruneEmpty {n : ℕ} (C : SetCircuit n) : SetCircuit n where
  size := C.size
  gates := fun g =>
    if C.evalGate g = ∅ then
      ⟨.join, .unit, .unit⟩
    else
      let G := C.gates g
      match G.op with
      | .join => G
      | .union =>
        if C.evalWire (le_of_lt g.isLt) G.lhs = ∅ then
          ⟨.join, .unit, G.rhs⟩
        else if C.evalWire (le_of_lt g.isLt) G.rhs = ∅ then
          ⟨.join, G.lhs, .unit⟩
        else
          G
  output := C.output

lemma SetCircuit.pruneEmpty_hasNoEmptyWire {n : ℕ} (C : SetCircuit n) (hne : C.evalSet ≠ ∅) :
    C.pruneEmpty.HasNoEmptyWire := by
  have hwire_ne : ∀ {m : ℕ} (hm : m ≤ C.size) (w : SetWire n m),
      C.evalWire hm w ≠ ∅ → w.IsNonemptyInput := by
    intro m hm w hw
    cases w with
    | empty => exact absurd rfl hw
    | var _ => trivial
    | unit => trivial
    | gate _ => trivial
  constructor
  · intro g
    unfold pruneEmpty
    dsimp only
    by_cases hg : C.evalGate g = ∅
    · rw [ite_eq_left hg]; exact ⟨trivial, trivial⟩
    · rw [ite_eq_right hg]
      have hge := C.evalGate_eq g
      cases hop : (C.gates g).op with
      | join =>
        rw [hop] at hge
        dsimp only at hge ⊢
        have hne' : setJoin (C.evalWire (le_of_lt g.isLt) (C.gates g).lhs)
            (C.evalWire (le_of_lt g.isLt) (C.gates g).rhs) ≠ ∅ := by rw [← hge]; exact hg
        have hl : C.evalWire (le_of_lt g.isLt) (C.gates g).lhs ≠ ∅ := fun h =>
          hne' (setJoin_eq_empty_iff.mpr (Or.inl h))
        have hr : C.evalWire (le_of_lt g.isLt) (C.gates g).rhs ≠ ∅ := fun h =>
          hne' (setJoin_eq_empty_iff.mpr (Or.inr h))
        exact ⟨hwire_ne _ _ hl, hwire_ne _ _ hr⟩
      | union =>
        rw [hop] at hge
        dsimp only at hge ⊢
        by_cases hl : C.evalWire (le_of_lt g.isLt) (C.gates g).lhs = ∅
        · rw [ite_eq_left hl]
          have hr : C.evalWire (le_of_lt g.isLt) (C.gates g).rhs ≠ ∅ := by
            intro hr0; apply hg; rw [hge, hl, hr0, Finset.empty_union]
          exact ⟨trivial, hwire_ne _ _ hr⟩
        · rw [ite_eq_right hl]
          by_cases hr : C.evalWire (le_of_lt g.isLt) (C.gates g).rhs = ∅
          · rw [ite_eq_left hr]
            exact ⟨hwire_ne _ _ hl, trivial⟩
          · rw [ite_eq_right hr]
            exact ⟨hwire_ne _ _ hl, hwire_ne _ _ hr⟩
  · exact hwire_ne le_rfl C.output hne

lemma SetCircuit.pruneEmpty_unionGateCount_le {n : ℕ} (C : SetCircuit n) :
    C.pruneEmpty.unionGateCount ≤ C.unionGateCount := by
  unfold unionGateCount
  change (Finset.univ.filter (fun g : Fin C.size => (C.pruneEmpty.gates g).op = .union)).card ≤
    (Finset.univ.filter (fun g : Fin C.size => (C.gates g).op = .union)).card
  apply Finset.card_le_card
  intro g hg
  rw [Finset.mem_filter] at hg ⊢
  refine ⟨Finset.mem_univ g, ?_⟩
  have hg' := hg.2
  unfold pruneEmpty at hg'
  dsimp only at hg'
  by_cases h0 : C.evalGate g = ∅
  · rw [ite_eq_left h0] at hg'; cases hg'
  · rw [ite_eq_right h0] at hg'
    cases hop : (C.gates g).op with
    | join => rw [hop] at hg'; dsimp only at hg'; rw [hop] at hg'; cases hg'
    | union => rfl

lemma SetCircuit.pruneEmpty_evalGate {n : ℕ} (C : SetCircuit n) :
    ∀ g : Fin C.size, C.evalGate g ≠ ∅ → C.pruneEmpty.evalGate g = C.evalGate g := by
  intro g
  induction hidx : g.val using Nat.strong_induction_on generalizing g with
  | _ k ih =>
    intro hgne
    have hwire : ∀ (w : SetWire n g.val),
        C.evalWire (le_of_lt g.isLt) w ≠ ∅ →
        C.pruneEmpty.evalWire (le_of_lt g.isLt) w = C.evalWire (le_of_lt g.isLt) w := by
      intro w hwne
      cases w with
      | var _ => rfl
      | empty => exact absurd rfl hwne
      | unit => rfl
      | gate h =>
        exact ih h.val (hidx ▸ h.isLt) ⟨h.val, lt_trans h.isLt g.isLt⟩ rfl hwne
    rw [C.pruneEmpty.evalGate_eq g]
    have hCeq := C.evalGate_eq g
    have hgates : C.pruneEmpty.gates g =
        match (C.gates g).op with
        | .join => C.gates g
        | .union =>
          if C.evalWire (le_of_lt g.isLt) (C.gates g).lhs = ∅ then
            ⟨.join, .unit, (C.gates g).rhs⟩
          else if C.evalWire (le_of_lt g.isLt) (C.gates g).rhs = ∅ then
            ⟨.join, (C.gates g).lhs, .unit⟩
          else
            C.gates g := by
      unfold pruneEmpty
      dsimp only
      rw [ite_eq_right hgne]
    rw [hgates]
    cases hop : (C.gates g).op with
    | join =>
      rw [hop] at hCeq
      dsimp only at hCeq ⊢
      have hne' : setJoin (C.evalWire (le_of_lt g.isLt) (C.gates g).lhs)
          (C.evalWire (le_of_lt g.isLt) (C.gates g).rhs) ≠ ∅ := by rw [← hCeq]; exact hgne
      have hl : C.evalWire (le_of_lt g.isLt) (C.gates g).lhs ≠ ∅ := fun h =>
        hne' (setJoin_eq_empty_iff.mpr (Or.inl h))
      have hr : C.evalWire (le_of_lt g.isLt) (C.gates g).rhs ≠ ∅ := fun h =>
        hne' (setJoin_eq_empty_iff.mpr (Or.inr h))
      rw [hop]
      dsimp only
      rw [hwire _ hl, hwire _ hr, hCeq]
    | union =>
      rw [hop] at hCeq
      dsimp only at hCeq ⊢
      by_cases hl : C.evalWire (le_of_lt g.isLt) (C.gates g).lhs = ∅
      · rw [ite_eq_left hl]
        have hr : C.evalWire (le_of_lt g.isLt) (C.gates g).rhs ≠ ∅ := by
          intro hr0; apply hgne; rw [hCeq, hl, hr0, Finset.empty_union]
        dsimp only
        change setJoin {∅} (C.pruneEmpty.evalWire (le_of_lt g.isLt) (C.gates g).rhs) = C.evalGate g
        rw [setJoin_unit_left, hwire _ hr, hCeq, hl, Finset.empty_union]
      · rw [ite_eq_right hl]
        by_cases hr : C.evalWire (le_of_lt g.isLt) (C.gates g).rhs = ∅
        · rw [ite_eq_left hr]
          dsimp only
          change setJoin (C.pruneEmpty.evalWire (le_of_lt g.isLt) (C.gates g).lhs) {∅} = C.evalGate g
          rw [setJoin_unit_right, hwire _ hl, hCeq, hr, Finset.union_empty]
        · rw [ite_eq_right hr, hop]
          dsimp only
          rw [hwire _ hl, hwire _ hr, hCeq]

lemma SetCircuit.pruneEmpty_evalSet {n : ℕ} (C : SetCircuit n) (hne : C.evalSet ≠ ∅) :
    C.pruneEmpty.evalSet = C.evalSet := by
  unfold evalSet
  change C.pruneEmpty.evalWire le_rfl C.output = C.evalWire le_rfl C.output
  cases hw : C.output with
  | var _ => rfl
  | empty => exact absurd (by simp [evalSet, hw, evalWire]) hne
  | unit => rfl
  | gate g =>
    have hgne : C.evalGate g ≠ ∅ := by simpa [evalSet, hw, evalWire] using hne
    exact C.pruneEmpty_evalGate g hgne

/-! ### Polynomial Semiring `S[y]` Representation for Lowest-Union-Gate Expansion -/

/-- Elements of the polynomial semiring `S[y]` represented as finite sets of pairs `(k, S)`
standing for `y^k * {S}`. -/
abbrev SetPoly (n : ℕ) := Finset (ℕ × Finset (Fin n))

/-- Iterated set join `Y^k` (`Y^0 = {∅}`, `Y^{k+1} = Y * Y^k`). -/
def iterJoin {n : ℕ} (Y : SetFamily n) : ℕ → SetFamily n
  | 0 => {∅}
  | k + 1 => setJoin Y (iterJoin Y k)

lemma iterJoin_add {n : ℕ} (Y : SetFamily n) (k₁ k₂ : ℕ) :
    iterJoin Y (k₁ + k₂) = setJoin (iterJoin Y k₁) (iterJoin Y k₂) := by
  induction k₁ with
  | zero => simp [iterJoin]
  | succ k₁ ih =>
    rw [Nat.succ_add, iterJoin, iterJoin, ih, setJoin_assoc]

lemma iterJoin_singleton {n : ℕ} (A : Finset (Fin n)) :
    ∀ k : ℕ, 1 ≤ k → iterJoin ({A} : SetFamily n) k = {A}
  | 0, hk => absurd hk (by omega)
  | 1, _ => by simp [iterJoin]
  | k + 2, _ => by
    rw [iterJoin, iterJoin_singleton A (k + 1) (by omega), setJoin_singleton, Finset.union_idempotent]

lemma iterJoin_pair_one {n : ℕ} (A₁ A₂ : Finset (Fin n)) :
    iterJoin ({A₁, A₂} : SetFamily n) 1 = {A₁, A₂} := by
  simp [iterJoin]

lemma iterJoin_pair_two {n : ℕ} (A₁ A₂ : Finset (Fin n)) :
    iterJoin ({A₁, A₂} : SetFamily n) 2 = {A₁, A₂, A₁ ∪ A₂} := by
  ext S
  simp only [iterJoin, setJoin_unit_right, mem_setJoin, Finset.mem_insert, Finset.mem_singleton]
  constructor
  · rintro ⟨X, hX, Y, hY, rfl⟩
    rcases hX with hX | hX <;> rcases hY with hY | hY
    · left; rw [hX, hY, Finset.union_idempotent]
    · right; right; rw [hX, hY]
    · right; right; rw [hX, hY, Finset.union_comm]
    · right; left; rw [hX, hY, Finset.union_idempotent]
  · intro hS
    rcases hS with hS | hS | hS
    · exact ⟨A₁, Or.inl rfl, A₁, Or.inl rfl, by rw [hS, Finset.union_idempotent]⟩
    · exact ⟨A₂, Or.inr rfl, A₂, Or.inr rfl, by rw [hS, Finset.union_idempotent]⟩
    · exact ⟨A₁, Or.inl rfl, A₂, Or.inr rfl, hS.symm⟩

lemma iterJoin_pair_ge_two {n : ℕ} (A₁ A₂ : Finset (Fin n)) :
    ∀ k : ℕ, 2 ≤ k → iterJoin ({A₁, A₂} : SetFamily n) k = {A₁, A₂, A₁ ∪ A₂}
  | 0, hk => absurd hk (by omega)
  | 1, hk => absurd hk (by omega)
  | 2, _ => iterJoin_pair_two A₁ A₂
  | k + 3, _ => by
    rw [iterJoin, iterJoin_pair_ge_two A₁ A₂ (k + 2) (by omega)]
    ext S
    simp only [mem_setJoin, Finset.mem_insert, Finset.mem_singleton]
    constructor
    · rintro ⟨X, hX, Y, hY, rfl⟩
      rcases hX with hX | hX <;> rcases hY with hY | hY | hY
      · left; rw [hX, hY, Finset.union_idempotent]
      · right; right; rw [hX, hY]
      · right; right; rw [hX, hY, ← Finset.union_assoc, Finset.union_idempotent]
      · right; right; rw [hX, hY, Finset.union_comm]
      · right; left; rw [hX, hY, Finset.union_idempotent]
      · right; right; rw [hX, hY, Finset.union_comm A₂ (A₁ ∪ A₂), Finset.union_assoc, Finset.union_idempotent]
    · intro hS
      rcases hS with hS | hS | hS
      · exact ⟨A₁, Or.inl rfl, A₁, Or.inl rfl, by rw [hS, Finset.union_idempotent]⟩
      · exact ⟨A₂, Or.inr rfl, A₂, Or.inr (Or.inl rfl), by rw [hS, Finset.union_idempotent]⟩
      · exact ⟨A₁, Or.inl rfl, A₂, Or.inr (Or.inl rfl), hS.symm⟩

/-- Multiplication in `S[y]`. -/
def mulSetPoly {n : ℕ} (P Q : SetPoly n) : SetPoly n :=
  (P ×ˢ Q).image fun x => (x.1.1 + x.2.1, x.1.2 ∪ x.2.2)

/-- Evaluation `y ↦ Y` from `S[y]` to `S`. -/
def evalSetPoly {n : ℕ} (Y : SetFamily n) (P : SetPoly n) : SetFamily n :=
  P.biUnion fun p => setJoin (iterJoin Y p.1) {p.2}

lemma evalSetPoly_union {n : ℕ} (Y : SetFamily n) (P Q : SetPoly n) :
    evalSetPoly Y (P ∪ Q) = evalSetPoly Y P ∪ evalSetPoly Y Q :=
  Finset.union_biUnion

lemma evalSetPoly_mul {n : ℕ} (Y : SetFamily n) (P Q : SetPoly n) :
    evalSetPoly Y (mulSetPoly P Q) = setJoin (evalSetPoly Y P) (evalSetPoly Y Q) := by
  ext S
  simp only [evalSetPoly, mulSetPoly, Finset.mem_biUnion, Finset.mem_image, Finset.mem_product,
    mem_setJoin, Finset.mem_singleton]
  constructor
  · rintro ⟨⟨k, T⟩, ⟨⟨⟨k₁, T₁⟩, ⟨k₂, T₂⟩⟩, ⟨h1, h2⟩, hEq⟩, X, hX, Z, hZT, hXZ⟩
    cases hEq
    dsimp only at hX hZT
    rw [iterJoin_add, mem_setJoin] at hX
    obtain ⟨U₁, hU₁, U₂, hU₂, hU⟩ := hX
    refine ⟨U₁ ∪ T₁, ⟨(k₁, T₁), h1, U₁, hU₁, T₁, rfl, rfl⟩,
            U₂ ∪ T₂, ⟨(k₂, T₂), h2, U₂, hU₂, T₂, rfl, rfl⟩, ?_⟩
    rw [← hXZ, ← hU, hZT]
    ext i; simp only [Finset.mem_union]; tauto
  · rintro ⟨S₁, ⟨⟨k₁, T₁⟩, h1, U₁, hU₁, Z₁, hZ₁, hS₁⟩,
            S₂, ⟨⟨k₂, T₂⟩, h2, U₂, hU₂, Z₂, hZ₂, hS₂⟩, hS⟩
    dsimp only at hU₁ hZ₁ hU₂ hZ₂
    refine ⟨(k₁ + k₂, T₁ ∪ T₂), ⟨((k₁, T₁), (k₂, T₂)), ⟨h1, h2⟩, rfl⟩,
            U₁ ∪ U₂, ?_, T₁ ∪ T₂, rfl, ?_⟩
    · rw [iterJoin_add]; exact mem_setJoin.mpr ⟨U₁, hU₁, U₂, hU₂, rfl⟩
    · rw [← hS, ← hS₁, ← hS₂, hZ₁, hZ₂]
      ext i; simp only [Finset.mem_union]; tauto

lemma evalSetPoly_const {n : ℕ} (Y : SetFamily n) (S : Finset (Fin n)) :
    evalSetPoly Y {(0, S)} = {S} := by
  simp [evalSetPoly, iterJoin]

lemma evalSetPoly_var {n : ℕ} (Y : SetFamily n) :
    evalSetPoly Y {(1, ∅)} = Y := by
  simp [evalSetPoly, iterJoin]

/-- Decomposition of `evalSetPoly` at `{A₁}`, `{A₂}`, and `{A₁, A₂}` (`PROOF.md` L59–66). -/
lemma evalSetPoly_singleton_decomp {n : ℕ} (A : Finset (Fin n)) (P : SetPoly n) :
    evalSetPoly {A} P =
      ((P.filter (fun p => p.1 = 0)).image Prod.snd) ∪
      setJoin {A} ((P.filter (fun p => 1 ≤ p.1)).image Prod.snd) := by
  ext S
  simp only [evalSetPoly, Finset.mem_biUnion, Finset.mem_union, Finset.mem_image,
    Finset.mem_filter, mem_setJoin, Finset.mem_singleton]
  constructor
  · rintro ⟨⟨k, T⟩, hmem, U, hU, Z, hZT, hS⟩
    dsimp only at hU hZT
    rw [hZT] at hS
    cases k with
    | zero =>
      simp only [iterJoin, Finset.mem_singleton] at hU
      left
      exact ⟨(0, T), ⟨hmem, rfl⟩, by simpa [hU] using hS⟩
    | succ k' =>
      rw [iterJoin_singleton A (k' + 1) (by omega), Finset.mem_singleton] at hU
      right
      exact ⟨A, rfl, T, ⟨(k' + 1, T), ⟨hmem, by omega⟩, rfl⟩, by simpa [hU] using hS⟩
  · rintro (⟨⟨k, T⟩, ⟨hmem, hk⟩, hT⟩ | ⟨X, hXA, T, ⟨⟨k, T'⟩, ⟨hmem, hk⟩, hT⟩, hS⟩)
    · dsimp only at hk hT
      subst hk
      exact ⟨(0, T), hmem, ∅, by simp [iterJoin], T, rfl, by simpa using hT⟩
    · dsimp only at hk hT
      exact ⟨(k, T'), hmem, A, by rw [iterJoin_singleton A k hk]; simp, T', rfl, by
        rw [← hS, hXA, ← hT]⟩

lemma evalSetPoly_pair_decomp {n : ℕ} (A₁ A₂ : Finset (Fin n)) (P : SetPoly n) :
    evalSetPoly {A₁, A₂} P =
      ((P.filter (fun p => p.1 = 0)).image Prod.snd) ∪
      setJoin {A₁} ((P.filter (fun p => 1 ≤ p.1)).image Prod.snd) ∪
      setJoin {A₂} ((P.filter (fun p => 1 ≤ p.1)).image Prod.snd) ∪
      setJoin {A₁ ∪ A₂} ((P.filter (fun p => 2 ≤ p.1)).image Prod.snd) := by
  ext S
  simp only [evalSetPoly, Finset.mem_biUnion, Finset.mem_union, Finset.mem_image,
    Finset.mem_filter, mem_setJoin, Finset.mem_singleton]
  constructor
  · rintro ⟨⟨k, T⟩, hmem, U, hU, Z, hZT, hS⟩
    dsimp only at hU hZT
    rw [hZT] at hS
    match k with
    | 0 =>
      simp only [iterJoin, Finset.mem_singleton] at hU
      left; left; left
      exact ⟨(0, T), ⟨hmem, rfl⟩, by simpa [hU] using hS⟩
    | 1 =>
      rw [iterJoin_pair_one, Finset.mem_insert, Finset.mem_singleton] at hU
      rcases hU with hU | hU
      · left; left; right
        exact ⟨A₁, rfl, T, ⟨(1, T), ⟨hmem, by omega⟩, rfl⟩, by simpa [hU] using hS⟩
      · left; right
        exact ⟨A₂, rfl, T, ⟨(1, T), ⟨hmem, by omega⟩, rfl⟩, by simpa [hU] using hS⟩
    | k' + 2 =>
      rw [iterJoin_pair_ge_two A₁ A₂ (k' + 2) (by omega), Finset.mem_insert,
        Finset.mem_insert, Finset.mem_singleton] at hU
      rcases hU with hU | hU | hU
      · left; left; right
        exact ⟨A₁, rfl, T, ⟨(k' + 2, T), ⟨hmem, by omega⟩, rfl⟩, by simpa [hU] using hS⟩
      · left; right
        exact ⟨A₂, rfl, T, ⟨(k' + 2, T), ⟨hmem, by omega⟩, rfl⟩, by simpa [hU] using hS⟩
      · right
        exact ⟨A₁ ∪ A₂, rfl, T, ⟨(k' + 2, T), ⟨hmem, by omega⟩, rfl⟩, by simpa [hU] using hS⟩
  · rintro (((⟨⟨k, T⟩, ⟨hmem, hk⟩, hT⟩ | ⟨X, hX, T, ⟨⟨k, T'⟩, ⟨hmem, hk⟩, hT⟩, hS⟩) |
        ⟨X, hX, T, ⟨⟨k, T'⟩, ⟨hmem, hk⟩, hT⟩, hS⟩) |
        ⟨X, hX, T, ⟨⟨k, T'⟩, ⟨hmem, hk⟩, hT⟩, hS⟩)
    · dsimp only at hk hT; subst hk
      exact ⟨(0, T), hmem, ∅, by simp [iterJoin], T, rfl, by simpa using hT⟩
    · dsimp only at hk hT
      refine ⟨(k, T'), hmem, A₁, ?_, T', rfl, by rw [← hS, hX, ← hT]⟩
      by_cases hk1 : k = 1
      · subst hk1; simp [iterJoin_pair_one]
      · rw [iterJoin_pair_ge_two A₁ A₂ k (by omega)]; simp
    · dsimp only at hk hT
      refine ⟨(k, T'), hmem, A₂, ?_, T', rfl, by rw [← hS, hX, ← hT]⟩
      by_cases hk1 : k = 1
      · subst hk1; simp [iterJoin_pair_one]
      · rw [iterJoin_pair_ge_two A₁ A₂ k (by omega)]; simp
    · dsimp only at hk hT
      refine ⟨(k, T'), hmem, A₁ ∪ A₂, ?_, T', rfl, by rw [← hS, hX, ← hT]⟩
      rw [iterJoin_pair_ge_two A₁ A₂ k hk]; simp

/-! ### Base Case & Lowest-Union-Gate Bypassing for `SetCircuit` -/

/-- If a `SetCircuit` has no `∅` wires and no `∪` gates at index `< k`, every gate `< k`
evaluates to a singleton family `{S}`. -/
lemma SetCircuit.evalGate_singleton_of_no_union_below {n : ℕ} (C : SetCircuit n)
    (hne : C.HasNoEmptyWire) (k : ℕ)
    (hno : ∀ g : Fin C.size, g.val < k → (C.gates g).op = .join) :
    ∀ g : Fin C.size, g.val < k → ∃ S : Finset (Fin n), C.evalGate g = {S} := by
  intro g hg
  induction hidx : g.val using Nat.strong_induction_on generalizing g with
  | _ m ih =>
    have hwire : ∀ (w : SetWire n g.val), w.IsNonemptyInput →
        ∃ S : Finset (Fin n), C.evalWire (le_of_lt g.isLt) w = {S} := by
      intro w hw
      cases w with
      | var i => exact ⟨{i}, rfl⟩
      | empty => exact absurd hw (by simp [SetWire.IsNonemptyInput])
      | unit => exact ⟨∅, rfl⟩
      | gate h =>
        exact ih h.val (hidx ▸ h.isLt) ⟨h.val, lt_trans h.isLt g.isLt⟩ (lt_trans h.isLt hg) rfl
    obtain ⟨Sl, hSl⟩ := hwire (C.gates g).lhs (hne.1 g).1
    obtain ⟨Sr, hSr⟩ := hwire (C.gates g).rhs (hne.1 g).2
    refine ⟨Sl ∪ Sr, ?_⟩
    rw [C.evalGate_eq g, hno g hg, hSl, hSr, setJoin_singleton]

lemma SetCircuit.evalWire_singleton_of_no_union_below {n m : ℕ} (C : SetCircuit n)
    (hne : C.HasNoEmptyWire) (hm : m ≤ C.size)
    (hno : ∀ g : Fin C.size, g.val < m → (C.gates g).op = .join)
    (w : SetWire n m) (hw : w.IsNonemptyInput) :
    ∃ S : Finset (Fin n), C.evalWire hm w = {S} := by
  cases w with
  | var i => exact ⟨{i}, rfl⟩
  | empty => exact absurd hw (by simp [SetWire.IsNonemptyInput])
  | unit => exact ⟨∅, rfl⟩
  | gate h =>
    exact C.evalGate_singleton_of_no_union_below hne m hno ⟨h.val, lt_of_lt_of_le h.isLt hm⟩ h.isLt

/-- Evaluate a `SetCircuit` in `S[y]` treating a chosen gate `u₀` as formal indeterminate `y`. -/
def SetCircuit.evalGatePoly {n : ℕ} (C : SetCircuit n) (u₀ : Fin C.size) (g : Fin C.size) :
    SetPoly n :=
  if g = u₀ then
    {(1, ∅)}
  else
    let G := C.gates g
    let evalW : SetWire n g.val → SetPoly n
      | .var i => {(0, {i})}
      | .empty => ∅
      | .unit => {(0, ∅)}
      | .gate h => C.evalGatePoly u₀ ⟨h.val, lt_trans h.isLt g.isLt⟩
    let l := evalW G.lhs
    let r := evalW G.rhs
    match G.op with
    | .union => l ∪ r
    | .join => mulSetPoly l r
termination_by g.val

def SetCircuit.evalWirePoly {n m : ℕ} (C : SetCircuit n) (u₀ : Fin C.size) (hm : m ≤ C.size) :
    SetWire n m → SetPoly n
  | .var i => {(0, {i})}
  | .empty => ∅
  | .unit => {(0, ∅)}
  | .gate h => C.evalGatePoly u₀ ⟨h.val, lt_of_lt_of_le h.isLt hm⟩

def SetCircuit.evalSetPolyOut {n : ℕ} (C : SetCircuit n) (u₀ : Fin C.size) : SetPoly n :=
  C.evalWirePoly u₀ le_rfl C.output

lemma SetCircuit.evalGatePoly_eq {n : ℕ} (C : SetCircuit n) (u₀ g : Fin C.size) :
    C.evalGatePoly u₀ g =
      if g = u₀ then
        {(1, ∅)}
      else
        match (C.gates g).op with
        | .union => C.evalWirePoly u₀ (le_of_lt g.isLt) (C.gates g).lhs ∪
                    C.evalWirePoly u₀ (le_of_lt g.isLt) (C.gates g).rhs
        | .join => mulSetPoly (C.evalWirePoly u₀ (le_of_lt g.isLt) (C.gates g).lhs)
                              (C.evalWirePoly u₀ (le_of_lt g.isLt) (C.gates g).rhs) := by
  rw [SetCircuit.evalGatePoly]
  split_ifs with h
  · rfl
  · have hwire : ∀ (w : SetWire n g.val),
        (match w with
          | .var i => ({(0, {i})} : SetPoly n)
          | .empty => ∅
          | .unit => {(0, ∅)}
          | .gate h => C.evalGatePoly u₀ ⟨h.val, lt_trans h.isLt g.isLt⟩) =
        C.evalWirePoly u₀ (le_of_lt g.isLt) w := by
      intro w
      cases w <;> rfl
    dsimp only
    rw [hwire, hwire]

/-- Bypassing a gate `u₀` by replacing it with `join lhs unit` (if `useRhs = false`) or
`join rhs unit` (if `useRhs = true`), keeping all gate indices unchanged. -/
def SetCircuit.bypassUnion {n : ℕ} (C : SetCircuit n) (u₀ : Fin C.size) (useRhs : Bool) :
    SetCircuit n where
  size := C.size
  gates := fun g =>
    if h : g = u₀ then
      if useRhs then ⟨.join, h ▸ (C.gates u₀).rhs, .unit⟩
      else ⟨.join, h ▸ (C.gates u₀).lhs, .unit⟩
    else
      C.gates g
  output := C.output

lemma SetCircuit.bypassUnion_hasNoEmptyWire {n : ℕ} (C : SetCircuit n) (hne : C.HasNoEmptyWire)
    (u₀ : Fin C.size) (useRhs : Bool) : (C.bypassUnion u₀ useRhs).HasNoEmptyWire := by
  constructor
  · change ∀ g : Fin C.size,
      ((C.bypassUnion u₀ useRhs).gates g).lhs.IsNonemptyInput ∧
      ((C.bypassUnion u₀ useRhs).gates g).rhs.IsNonemptyInput
    intro g
    rcases eq_or_ne g u₀ with rfl | hne_g
    · unfold bypassUnion
      cases useRhs with
      | false => simp only [↓reduceDIte, Bool.false_eq_true, ↓reduceIte]; exact ⟨(hne.1 g).1, trivial⟩
      | true => simp only [↓reduceDIte, ↓reduceIte]; exact ⟨(hne.1 g).2, trivial⟩
    · unfold bypassUnion
      simp [hne_g, hne.1 g]
  · exact hne.2

lemma SetCircuit.bypassUnion_unionGateCount {n : ℕ} (C : SetCircuit n) (u₀ : Fin C.size)
    (hu₀ : (C.gates u₀).op = .union) (useRhs : Bool) :
    (C.bypassUnion u₀ useRhs).unionGateCount = C.unionGateCount - 1 := by
  unfold unionGateCount
  have hsub :
      (Finset.univ.filter (fun g : Fin C.size => ((C.bypassUnion u₀ useRhs).gates g).op = .union)) =
      (Finset.univ.filter (fun g : Fin C.size => (C.gates g).op = .union)).erase u₀ := by
    ext g
    rw [Finset.mem_filter, Finset.mem_erase, Finset.mem_filter]
    rcases eq_or_ne g u₀ with rfl | hne_g
    · cases useRhs <;> simp [bypassUnion]
    · simp [bypassUnion, hne_g]
  change (Finset.univ.filter (fun g : Fin C.size =>
      ((C.bypassUnion u₀ useRhs).gates g).op = .union)).card = _
  rw [hsub, Finset.card_erase_of_mem]
  simp [hu₀]

/-- For ANY circuit `C'` of the same size agreeing with `C` at all gates `g ≠ u₀`,
evaluating `C'` at gate `g` equals `evalSetPoly (C'.evalGate u₀) (C.evalGatePoly u₀ g)`. -/
lemma SetCircuit.evalGate_eq_evalSetPoly {n : ℕ} (C : SetCircuit n) (u₀ : Fin C.size)
    (gates' : (g : Fin C.size) → SetGate n g.val) (out' : SetWire n C.size)
    (hgates : ∀ g : Fin C.size, g ≠ u₀ → gates' g = C.gates g) :
    let C' : SetCircuit n := ⟨C.size, gates', out'⟩
    ∀ g : Fin C.size, C'.evalGate g = evalSetPoly (C'.evalGate u₀) (C.evalGatePoly u₀ g) := by
  intro C' g
  induction hidx : g.val using Nat.strong_induction_on generalizing g with
  | _ k ih =>
    by_cases hgu : g = u₀
    · subst hgu
      rw [C.evalGatePoly_eq g g, ite_eq_left rfl, evalSetPoly_var]
    · have hwire : ∀ (w : SetWire n g.val),
          C'.evalWire (le_of_lt g.isLt) w =
            evalSetPoly (C'.evalGate u₀) (C.evalWirePoly u₀ (le_of_lt g.isLt) w) := by
        intro w
        cases w with
        | var i => simp [SetCircuit.evalWire, SetCircuit.evalWirePoly, evalSetPoly_const]
        | empty => simp [SetCircuit.evalWire, SetCircuit.evalWirePoly, evalSetPoly]
        | unit => simp [SetCircuit.evalWire, SetCircuit.evalWirePoly, evalSetPoly_const]
        | gate h =>
          simp only [SetCircuit.evalWire, SetCircuit.evalWirePoly]
          exact ih h.val (hidx ▸ h.isLt) ⟨h.val, lt_trans h.isLt g.isLt⟩ rfl
      rw [C'.evalGate_eq g, C.evalGatePoly_eq u₀ g, ite_eq_right hgu]
      have hgEq : C'.gates g = C.gates g := hgates g hgu
      rw [hgEq]
      cases (C.gates g).op with
      | union =>
        simp only [evalSetPoly_union, hwire]
      | join =>
        simp only [evalSetPoly_mul, hwire]

lemma SetCircuit.evalSet_eq_evalSetPoly {n : ℕ} (C : SetCircuit n) (u₀ : Fin C.size)
    (gates' : (g : Fin C.size) → SetGate n g.val)
    (hgates : ∀ g : Fin C.size, g ≠ u₀ → gates' g = C.gates g) :
    let C' : SetCircuit n := ⟨C.size, gates', C.output⟩
    C'.evalSet = evalSetPoly (C'.evalGate u₀) (C.evalSetPolyOut u₀) := by
  intro C'
  unfold evalSet evalSetPolyOut
  change C'.evalWire le_rfl C.output = evalSetPoly (C'.evalGate u₀) (C.evalWirePoly u₀ le_rfl C.output)
  cases hw : C.output with
  | var i => simp [evalWire, evalWirePoly, evalSetPoly_const]
  | empty => simp [evalWire, evalWirePoly, evalSetPoly]
  | unit => simp [evalWire, evalWirePoly, evalSetPoly_const]
  | gate g =>
    exact C.evalGate_eq_evalSetPoly u₀ gates' C.output hgates g

/-- Core combinatorial step of Lemma A (`PROOF.md` Cases 1, 2, 3, L75–96). -/
lemma loss_min_le_one {n : ℕ} {R H Hge2 P : SetFamily n} {A₁ A₂ : Finset (Fin n)}
    (hHsub : Hge2 ⊆ H)
    (hP : IsSeparatedInside P
      (R ∪ setJoin {A₁} H ∪ setJoin {A₂} H ∪ setJoin {A₁ ∪ A₂} Hge2)) :
    (P ∩ ((R ∪ setJoin {A₁} H ∪ setJoin {A₂} H ∪ setJoin {A₁ ∪ A₂} Hge2) \
        (R ∪ setJoin {A₁} H))).card ≤ 1 ∨
    (P ∩ ((R ∪ setJoin {A₁} H ∪ setJoin {A₂} H ∪ setJoin {A₁ ∪ A₂} Hge2) \
        (R ∪ setJoin {A₂} H))).card ≤ 1 := by
  set F₁ : SetFamily n := R ∪ setJoin {A₁} H
  set F₂ : SetFamily n := R ∪ setJoin {A₂} H
  set F : SetFamily n := R ∪ setJoin {A₁} H ∪ setJoin {A₂} H ∪ setJoin {A₁ ∪ A₂} Hge2
  have hF₁sub : F₁ ⊆ F := by
    intro X hX; simp only [F, F₁, Finset.mem_union] at hX ⊢; tauto
  have hF₂sub : F₂ ⊆ F := by
    intro X hX; simp only [F, F₂, Finset.mem_union] at hX ⊢; tauto
  have hJ₁sub : setJoin {A₁} H ⊆ F₁ := Finset.subset_union_right
  have hJ₂sub : setJoin {A₂} H ⊆ F₂ := Finset.subset_union_right
  set L₁ : SetFamily n := F \ F₁
  set L₂ : SetFamily n := F \ F₂
  set Lcross : SetFamily n := setJoin {A₁ ∪ A₂} Hge2 \ (F₁ ∪ F₂)
  set L₁pure : SetFamily n := L₁ \ Lcross
  set L₂pure : SetFamily n := L₂ \ Lcross
  have hL₁pure_sub : L₁pure ⊆ setJoin {A₂} H := by
    intro X hX
    simp only [L₁pure, L₁, Lcross, F, F₁, F₂, Finset.mem_sdiff, Finset.mem_union] at hX
    tauto
  have hL₂pure_sub : L₂pure ⊆ setJoin {A₁} H := by
    intro X hX
    simp only [L₂pure, L₂, Lcross, F, F₁, F₂, Finset.mem_sdiff, Finset.mem_union] at hX
    tauto
  have hL₁_union : P ∩ L₁ ⊆ (P ∩ L₁pure) ∪ (P ∩ Lcross) := by
    intro X hX
    simp only [L₁pure, Finset.mem_inter, Finset.mem_union, Finset.mem_sdiff] at hX ⊢
    tauto
  have hL₂_union : P ∩ L₂ ⊆ (P ∩ L₂pure) ∪ (P ∩ Lcross) := by
    intro X hX
    simp only [L₂pure, Finset.mem_inter, Finset.mem_union, Finset.mem_sdiff] at hX ⊢
    tauto
  by_contra hcontra
  push Not at hcontra
  obtain ⟨hcard₁, hcard₂⟩ := hcontra
  -- Case split on |(P ∩ Lcross)|: ≥ 2, = 1, or = 0
  by_cases hc2 : 2 ≤ (P ∩ Lcross).card
  · -- Case 1: |P ∩ Lcross| ≥ 2
    obtain ⟨Z₁, hZ₁, Z₂, hZ₂, hne⟩ := Finset.one_lt_card.mp (by omega : 1 < (P ∩ Lcross).card)
    have hZ₁P : Z₁ ∈ P := (Finset.mem_inter.mp hZ₁).1
    have hZ₂P : Z₂ ∈ P := (Finset.mem_inter.mp hZ₂).1
    have hZ₁c := Finset.mem_sdiff.mp (Finset.mem_inter.mp hZ₁).2
    obtain ⟨_, hA12, C₁, hC₁, hZ₁eq⟩ := mem_setJoin.mp hZ₁c.1
    rw [Finset.mem_singleton] at hA12
    subst hA12
    set U₁ := A₁ ∪ C₁
    set U₂ := A₂ ∪ C₁
    have hU₁F₁ : U₁ ∈ F₁ := hJ₁sub (mem_setJoin.mpr ⟨A₁, Finset.mem_singleton_self _, C₁, hHsub hC₁, rfl⟩)
    have hU₂F₂ : U₂ ∈ F₂ := hJ₂sub (mem_setJoin.mpr ⟨A₂, Finset.mem_singleton_self _, C₁, hHsub hC₁, rfl⟩)
    have hU₁sub : U₁ ⊆ Z₁ ∪ Z₂ := by
      intro x hx; rw [Finset.mem_union, ← hZ₁eq]; left
      simp only [U₁, Finset.mem_union] at hx ⊢; tauto
    have hU₂sub : U₂ ⊆ Z₁ ∪ Z₂ := by
      intro x hx; rw [Finset.mem_union, ← hZ₁eq]; left
      simp only [U₂, Finset.mem_union] at hx ⊢; tauto
    have hU₁ne : U₁ ≠ Z₁ := fun h => hZ₁c.2 (Finset.mem_union_left _ (h ▸ hU₁F₁))
    have hU₂ne : U₂ ≠ Z₁ := fun h => hZ₁c.2 (Finset.mem_union_right _ (h ▸ hU₂F₂))
    have hU₁eq : U₁ = Z₂ := (hP.2 Z₁ hZ₁P Z₂ hZ₂P hne U₁ (hF₁sub hU₁F₁) hU₁sub).resolve_left hU₁ne
    have hU₂eq : U₂ = Z₂ := (hP.2 Z₁ hZ₁P Z₂ hZ₂P hne U₂ (hF₂sub hU₂F₂) hU₂sub).resolve_left hU₂ne
    have hZeq : Z₁ = Z₂ := by
      rw [← hZ₁eq]
      calc (A₁ ∪ A₂) ∪ C₁ = U₁ ∪ U₂ := by ext x; simp only [U₁, U₂, Finset.mem_union]; tauto
        _ = Z₂ ∪ Z₂ := by rw [hU₁eq, hU₂eq]
        _ = Z₂ := Finset.union_idempotent Z₂
    exact hne hZeq
  · by_cases hc1 : (P ∩ Lcross).card = 1
    · -- Case 2: |P ∩ Lcross| = 1
      obtain ⟨Z, hZ⟩ := Finset.card_eq_one.mp hc1
      have hZmem : Z ∈ P ∩ Lcross := by rw [hZ]; exact Finset.mem_singleton_self Z
      have hZP : Z ∈ P := (Finset.mem_inter.mp hZmem).1
      have hZc := Finset.mem_sdiff.mp (Finset.mem_inter.mp hZmem).2
      obtain ⟨_, hA12, C₀, hC₀, hZeq⟩ := mem_setJoin.mp hZc.1
      rw [Finset.mem_singleton] at hA12
      subst hA12
      have hcard_p1 : 1 ≤ (P ∩ L₁pure).card := by
        have h := Finset.card_le_card hL₁_union
        have h2 := Finset.card_union_le (P ∩ L₁pure) (P ∩ Lcross)
        omega
      have hcard_p2 : 1 ≤ (P ∩ L₂pure).card := by
        have h := Finset.card_le_card hL₂_union
        have h2 := Finset.card_union_le (P ∩ L₂pure) (P ∩ Lcross)
        omega
      obtain ⟨Y, hY⟩ := Finset.card_pos.mp (by omega : 0 < (P ∩ L₁pure).card)
      obtain ⟨X, hX⟩ := Finset.card_pos.mp (by omega : 0 < (P ∩ L₂pure).card)
      have hYP : Y ∈ P := (Finset.mem_inter.mp hY).1
      have hXP : X ∈ P := (Finset.mem_inter.mp hX).1
      have hY_L₁ : Y ∈ L₁ := (Finset.mem_sdiff.mp (Finset.mem_inter.mp hY).2).1
      have hX_L₂ : X ∈ L₂ := (Finset.mem_sdiff.mp (Finset.mem_inter.mp hX).2).1
      have hY_F₂ : Y ∈ F₂ := hJ₂sub (hL₁pure_sub (Finset.mem_inter.mp hY).2)
      have hX_F₁ : X ∈ F₁ := hJ₁sub (hL₂pure_sub (Finset.mem_inter.mp hX).2)
      have hY_notF₁ : Y ∉ F₁ := (Finset.mem_sdiff.mp hY_L₁).2
      have hX_notF₂ : X ∉ F₂ := (Finset.mem_sdiff.mp hX_L₂).2
      have hZY : Z ≠ Y := fun h => hZc.2 (Finset.mem_union_right _ (h ▸ hY_F₂))
      have hZX : Z ≠ X := fun h => hZc.2 (Finset.mem_union_left _ (h ▸ hX_F₁))
      have hXY : X ≠ Y := fun h => hY_notF₁ (h ▸ hX_F₁)
      have hU₂F₂ : A₂ ∪ C₀ ∈ F₂ :=
        hJ₂sub (mem_setJoin.mpr ⟨A₂, Finset.mem_singleton_self _, C₀, hHsub hC₀, rfl⟩)
      have hU₁F₁ : A₁ ∪ C₀ ∈ F₁ :=
        hJ₁sub (mem_setJoin.mpr ⟨A₁, Finset.mem_singleton_self _, C₀, hHsub hC₀, rfl⟩)
      have hU₂sub : A₂ ∪ C₀ ⊆ Z ∪ Y := by
        intro x hx; rw [Finset.mem_union, ← hZeq]; left
        simp only [Finset.mem_union] at hx ⊢; tauto
      have hU₁sub : A₁ ∪ C₀ ⊆ Z ∪ X := by
        intro x hx; rw [Finset.mem_union, ← hZeq]; left
        simp only [Finset.mem_union] at hx ⊢; tauto
      have hU₂neZ : A₂ ∪ C₀ ≠ Z := fun h => hZc.2 (Finset.mem_union_right _ (h ▸ hU₂F₂))
      have hU₁neZ : A₁ ∪ C₀ ≠ Z := fun h => hZc.2 (Finset.mem_union_left _ (h ▸ hU₁F₁))
      have hYeq : A₂ ∪ C₀ = Y :=
        (hP.2 Z hZP Y hYP hZY (A₂ ∪ C₀) (hF₂sub hU₂F₂) hU₂sub).resolve_left hU₂neZ
      have hXeq : A₁ ∪ C₀ = X :=
        (hP.2 Z hZP X hXP hZX (A₁ ∪ C₀) (hF₁sub hU₁F₁) hU₁sub).resolve_left hU₁neZ
      have hZsub : Z ⊆ X ∪ Y := by
        rw [← hZeq, ← hXeq, ← hYeq]
        intro x hx; simp only [Finset.mem_union] at hx ⊢; tauto
      rcases hP.2 X hXP Y hYP hXY Z (hP.1 hZP) hZsub with h | h
      · exact hZX h
      · exact hZY h
    · -- Case 3: |P ∩ Lcross| = 0
      have hc0 : (P ∩ Lcross).card = 0 := by omega
      have hcard_p1 : 2 ≤ (P ∩ L₁pure).card := by
        have h := Finset.card_le_card hL₁_union
        have h2 := Finset.card_union_le (P ∩ L₁pure) (P ∩ Lcross)
        omega
      have hcard_p2 : 2 ≤ (P ∩ L₂pure).card := by
        have h := Finset.card_le_card hL₂_union
        have h2 := Finset.card_union_le (P ∩ L₂pure) (P ∩ Lcross)
        omega
      obtain ⟨Y, hY⟩ := Finset.card_pos.mp (by omega : 0 < (P ∩ L₁pure).card)
      obtain ⟨X₁, hX₁, X₂, hX₂, hXne⟩ := Finset.one_lt_card.mp (by omega : 1 < (P ∩ L₂pure).card)
      have hYP : Y ∈ P := (Finset.mem_inter.mp hY).1
      have hX₁P : X₁ ∈ P := (Finset.mem_inter.mp hX₁).1
      have hX₂P : X₂ ∈ P := (Finset.mem_inter.mp hX₂).1
      have hY_notF₁ : Y ∉ F₁ := (Finset.mem_sdiff.mp (Finset.mem_sdiff.mp (Finset.mem_inter.mp hY).2).1).2
      have hX₁_F₁ : X₁ ∈ F₁ := hJ₁sub (hL₂pure_sub (Finset.mem_inter.mp hX₁).2)
      have hX₂_F₁ : X₂ ∈ F₁ := hJ₁sub (hL₂pure_sub (Finset.mem_inter.mp hX₂).2)
      obtain ⟨W₀, hA₂, C, hC, hYeq⟩ := mem_setJoin.mp (hL₁pure_sub (Finset.mem_inter.mp hY).2)
      rw [Finset.mem_singleton] at hA₂; rw [hA₂] at hYeq
      obtain ⟨W₁, hA₁', D₁, _, hX₁eq⟩ := mem_setJoin.mp (hL₂pure_sub (Finset.mem_inter.mp hX₁).2)
      rw [Finset.mem_singleton] at hA₁'; rw [hA₁'] at hX₁eq
      obtain ⟨W₂, hA₁'', D₂, _, hX₂eq⟩ := mem_setJoin.mp (hL₂pure_sub (Finset.mem_inter.mp hX₂).2)
      rw [Finset.mem_singleton] at hA₁''; rw [hA₁''] at hX₂eq
      set U := A₁ ∪ C
      have hU_F₁ : U ∈ F₁ := hJ₁sub (mem_setJoin.mpr ⟨A₁, Finset.mem_singleton_self _, C, hC, rfl⟩)
      have hU_neY : U ≠ Y := fun h => hY_notF₁ (h ▸ hU_F₁)
      have hX₁_neY : X₁ ≠ Y := fun h => hY_notF₁ (h ▸ hX₁_F₁)
      have hX₂_neY : X₂ ≠ Y := fun h => hY_notF₁ (h ▸ hX₂_F₁)
      have hU_sub1 : U ⊆ X₁ ∪ Y := by
        rw [← hX₁eq, ← hYeq]
        intro x hx
        rcases Finset.mem_union.mp hx with h | h
        · exact Finset.mem_union_left _ (Finset.mem_union_left _ h)
        · exact Finset.mem_union_right _ (Finset.mem_union_right _ h)
      have hU_sub2 : U ⊆ X₂ ∪ Y := by
        rw [← hX₂eq, ← hYeq]
        intro x hx
        rcases Finset.mem_union.mp hx with h | h
        · exact Finset.mem_union_left _ (Finset.mem_union_left _ h)
        · exact Finset.mem_union_right _ (Finset.mem_union_right _ h)
      have hUeq1 : U = X₁ :=
        (hP.2 X₁ hX₁P Y hYP hX₁_neY U (hF₁sub hU_F₁) hU_sub1).resolve_right hU_neY
      have hUeq2 : U = X₂ :=
        (hP.2 X₂ hX₂P Y hYP hX₂_neY U (hF₁sub hU_F₁) hU_sub2).resolve_right hU_neY
      exact hXne (hUeq1.symm.trans hUeq2)

/-- **Lemma A (`PROOF.md` §2):** Every `{∪, *}`-circuit with nonempty inputs (no `∅` wires)
producing `F` has at least `sep(F)` union (`∪`) gates. -/
theorem lemmaA_union_gate_lb {n : ℕ} (C : SetCircuit n) (hne : C.HasNoEmptyWire) :
    sepNum C.evalSet ≤ C.unionGateCount := by
  induction ha : C.unionGateCount using Nat.strong_induction_on generalizing C with
  | _ a ih =>
    by_cases ha0 : a = 0
    · -- Base case: no ∪-gates, so output is a singleton {S} and sep(F) = 0
      subst ha0
      have hno : ∀ g : Fin C.size, g.val < C.size → (C.gates g).op = .join := by
        intro g _
        cases hop : (C.gates g).op with
        | join => rfl
        | union =>
          have hmem : g ∈ Finset.univ.filter (fun h : Fin C.size => (C.gates h).op = .union) := by
            simp [hop]
          have hpos : 0 < C.unionGateCount := Finset.card_pos.mpr ⟨g, hmem⟩
          omega
      obtain ⟨S, hS⟩ := C.evalWire_singleton_of_no_union_below hne le_rfl hno C.output hne.2
      have hcard : C.evalSet.card ≤ 1 := by simp [SetCircuit.evalSet, hS]
      rw [sepNum_eq_zero_of_card_le_one hcard]
    · -- Inductive step: a ≥ 1, pick topologically lowest ∪-gate u₀
      have hnonempty : (Finset.univ.filter (fun g : Fin C.size => (C.gates g).op = .union)).Nonempty :=
        Finset.card_pos.mp (by unfold SetCircuit.unionGateCount at ha; omega)
      let u₀ : Fin C.size :=
        (Finset.univ.filter (fun g : Fin C.size => (C.gates g).op = .union)).min' hnonempty
      have hu₀_mem := Finset.min'_mem _ hnonempty
      have hu₀_op : (C.gates u₀).op = .union := (Finset.mem_filter.mp hu₀_mem).2
      have hno_below : ∀ g : Fin C.size, g.val < u₀.val → (C.gates g).op = .join := by
        intro g hg
        cases hop : (C.gates g).op with
        | join => rfl
        | union =>
          have hmem : g ∈ Finset.univ.filter (fun h : Fin C.size => (C.gates h).op = .union) := by
            simp [hop]
          have hle : u₀ ≤ g := Finset.min'_le _ g hmem
          exact absurd hg (not_lt_of_ge hle)
      obtain ⟨A₁, hA₁⟩ := C.evalWire_singleton_of_no_union_below hne (le_of_lt u₀.isLt) hno_below
        (C.gates u₀).lhs (hne.1 u₀).1
      obtain ⟨A₂, hA₂⟩ := C.evalWire_singleton_of_no_union_below hne (le_of_lt u₀.isLt) hno_below
        (C.gates u₀).rhs (hne.1 u₀).2
      have hu₀_eval : C.evalGate u₀ = {A₁, A₂} := by
        rw [C.evalGate_eq u₀, hu₀_op, hA₁, hA₂]
        ext S; simp
      -- Build bypassed circuits Ψ₁ and Ψ₂
      let Ψ₁ := C.bypassUnion u₀ false
      let Ψ₂ := C.bypassUnion u₀ true
      have hΨ₁_ne : Ψ₁.HasNoEmptyWire := C.bypassUnion_hasNoEmptyWire hne u₀ false
      have hΨ₂_ne : Ψ₂.HasNoEmptyWire := C.bypassUnion_hasNoEmptyWire hne u₀ true
      have hΨ₁_cnt : Ψ₁.unionGateCount = a - 1 := by
        rw [C.bypassUnion_unionGateCount u₀ hu₀_op false, ha]
      have hΨ₂_cnt : Ψ₂.unionGateCount = a - 1 := by
        rw [C.bypassUnion_unionGateCount u₀ hu₀_op true, ha]
      -- Gates < u₀ evaluate identically in Ψ₁, Ψ₂, and C
      have hbelow_eq : ∀ (useRhs : Bool) (g : Fin C.size), g.val < u₀.val →
          (C.bypassUnion u₀ useRhs).evalGate g = C.evalGate g := by
        intro useRhs g hg
        induction hidx : g.val using Nat.strong_induction_on generalizing g with
        | _ k ihk =>
          have hne_g : g ≠ u₀ := fun h => by subst h; exact lt_irrefl _ hg
          have hwire : ∀ (w : SetWire n g.val),
              (C.bypassUnion u₀ useRhs).evalWire (le_of_lt g.isLt) w =
              C.evalWire (le_of_lt g.isLt) w := by
            intro w
            cases w with
            | var _ => rfl
            | empty => rfl
            | unit => rfl
            | gate h =>
              exact ihk h.val (hidx ▸ h.isLt) ⟨h.val, lt_trans h.isLt g.isLt⟩ (lt_trans h.isLt hg) rfl
          rw [(C.bypassUnion u₀ useRhs).evalGate_eq g, C.evalGate_eq g]
          have hgEq : (C.bypassUnion u₀ useRhs).gates g = C.gates g := by
            simp [SetCircuit.bypassUnion, hne_g]
          rw [hgEq]
          cases (C.gates g).op <;> simp only [hwire]
      have hwire_below_eq : ∀ (useRhs : Bool) (w : SetWire n u₀.val),
          (C.bypassUnion u₀ useRhs).evalWire (le_of_lt u₀.isLt) w =
          C.evalWire (le_of_lt u₀.isLt) w := by
        intro useRhs w
        cases w with
        | var _ => rfl
        | empty => rfl
        | unit => rfl
        | gate h => exact hbelow_eq useRhs ⟨h.val, lt_trans h.isLt u₀.isLt⟩ h.isLt
      have hΨ₁_u₀ : Ψ₁.evalGate u₀ = {A₁} := by
        rw [Ψ₁.evalGate_eq u₀]
        have hg : Ψ₁.gates u₀ = ⟨.join, (C.gates u₀).lhs, .unit⟩ := by
          simp [Ψ₁, SetCircuit.bypassUnion]
        rw [hg]
        change setJoin (Ψ₁.evalWire (le_of_lt u₀.isLt) (C.gates u₀).lhs) {∅} = {A₁}
        rw [setJoin_unit_right, hwire_below_eq false, hA₁]
      have hΨ₂_u₀ : Ψ₂.evalGate u₀ = {A₂} := by
        rw [Ψ₂.evalGate_eq u₀]
        have hg : Ψ₂.gates u₀ = ⟨.join, (C.gates u₀).rhs, .unit⟩ := by
          simp [Ψ₂, SetCircuit.bypassUnion]
        rw [hg]
        change setJoin (Ψ₂.evalWire (le_of_lt u₀.isLt) (C.gates u₀).rhs) {∅} = {A₂}
        rw [setJoin_unit_right, hwire_below_eq true, hA₂]
      -- Express F, F₁, F₂ via Q := C.evalSetPolyOut u₀
      set Q : SetPoly n := C.evalSetPolyOut u₀
      have hF_eq : C.evalSet = evalSetPoly {A₁, A₂} Q := by
        rw [← hu₀_eval]
        exact C.evalSet_eq_evalSetPoly u₀ C.gates (fun _ _ => rfl)
      have hF₁_eq : Ψ₁.evalSet = evalSetPoly {A₁} Q := by
        rw [← hΨ₁_u₀]
        exact C.evalSet_eq_evalSetPoly u₀ Ψ₁.gates (fun g hg => by simp [Ψ₁, SetCircuit.bypassUnion, hg])
      have hF₂_eq : Ψ₂.evalSet = evalSetPoly {A₂} Q := by
        rw [← hΨ₂_u₀]
        exact C.evalSet_eq_evalSetPoly u₀ Ψ₂.gates (fun g hg => by simp [Ψ₂, SetCircuit.bypassUnion, hg])
      set R : SetFamily n := (Q.filter (fun p => p.1 = 0)).image Prod.snd
      set H : SetFamily n := (Q.filter (fun p => 1 ≤ p.1)).image Prod.snd
      set Hge2 : SetFamily n := (Q.filter (fun p => 2 ≤ p.1)).image Prod.snd
      have hHsub : Hge2 ⊆ H := by
        intro S hS
        obtain ⟨p, hp, rfl⟩ := Finset.mem_image.mp hS
        rw [Finset.mem_filter] at hp
        exact Finset.mem_image.mpr ⟨p, Finset.mem_filter.mpr ⟨hp.1, by omega⟩, rfl⟩
      have hF_decomp : C.evalSet = R ∪ setJoin {A₁} H ∪ setJoin {A₂} H ∪ setJoin {A₁ ∪ A₂} Hge2 := by
        rw [hF_eq, evalSetPoly_pair_decomp]
      have hF₁_decomp : Ψ₁.evalSet = R ∪ setJoin {A₁} H := by
        rw [hF₁_eq, evalSetPoly_singleton_decomp]
      have hF₂_decomp : Ψ₂.evalSet = R ∪ setJoin {A₂} H := by
        rw [hF₂_eq, evalSetPoly_singleton_decomp]
      -- Pick optimal P separated inside C.evalSet
      obtain ⟨P, hPsep, hPcard⟩ := exists_sepInside_eq_sepNum C.evalSet
      have hPsep' : IsSeparatedInside P
          (R ∪ setJoin {A₁} H ∪ setJoin {A₂} H ∪ setJoin {A₁ ∪ A₂} Hge2) := by
        rwa [← hF_decomp]
      have hloss := loss_min_le_one hHsub hPsep'
      rw [← hF_decomp, ← hF₁_decomp, ← hF₂_decomp] at hloss
      have hF₁sub : Ψ₁.evalSet ⊆ C.evalSet := by
        rw [hF₁_decomp, hF_decomp]
        intro X hX; simp only [Finset.mem_union] at hX ⊢; tauto
      have hF₂sub : Ψ₂.evalSet ⊆ C.evalSet := by
        rw [hF₂_decomp, hF_decomp]
        intro X hX; simp only [Finset.mem_union] at hX ⊢; tauto
      have hcard_split : ∀ (F' : SetFamily n), F' ⊆ C.evalSet →
          P.card ≤ (P ∩ F').card + (P ∩ (C.evalSet \ F')).card := by
        intro F' _
        have hsub : P ⊆ (P ∩ F') ∪ (P ∩ (C.evalSet \ F')) := by
          intro X hX
          by_cases hXF' : X ∈ F'
          · exact Finset.mem_union_left _ (Finset.mem_inter.mpr ⟨hX, hXF'⟩)
          · exact Finset.mem_union_right _
              (Finset.mem_inter.mpr ⟨hX, Finset.mem_sdiff.mpr ⟨hPsep.1 hX, hXF'⟩⟩)
        exact le_trans (Finset.card_le_card hsub) (Finset.card_union_le _ _)
      rcases hloss with h1 | h2
      · have hih := ih (a - 1) (by omega) Ψ₁ hΨ₁_ne hΨ₁_cnt
        have hP₁ := card_sub_one_le_sepNum (isSeparatedInside_inter hPsep hF₁sub)
        have hsp := hcard_split Ψ₁.evalSet hF₁sub
        omega
      · have hih := ih (a - 1) (by omega) Ψ₂ hΨ₂_ne hΨ₂_cnt
        have hP₂ := card_sub_one_le_sepNum (isSeparatedInside_inter hPsep hF₂sub)
        have hsp := hcard_split Ψ₂.evalSet hF₂sub
        omega

/-- **Theorem A (Approximating `{∪, *}`-Circuits, `PROOF.md` §2):** Every `{∪, *}`-circuit
(even with constant inputs `∅` and `{∅}`) producing `F ⊆ 2^[n]` has at least `sep(F)`
union (`∪`) gates. -/
theorem theoremA_setCircuit_lb {n : ℕ} (C : SetCircuit n) :
    sepNum C.evalSet ≤ C.unionGateCount := by
  by_cases hne : C.evalSet = ∅
  · rw [hne, sepNum_empty]; exact Nat.zero_le _
  · calc sepNum C.evalSet
        = sepNum C.pruneEmpty.evalSet := by rw [C.pruneEmpty_evalSet hne]
      _ ≤ C.pruneEmpty.unionGateCount :=
          lemmaA_union_gate_lb C.pruneEmpty (C.pruneEmpty_hasNoEmptyWire hne)
      _ ≤ C.unionGateCount := C.pruneEmpty_unionGateCount_le

/-- **Theorem A (Monotone Counting Circuits, `PROOF.md` §2):** Every `{+, ×}`-circuit
(even allowing arbitrary `ℕ` constant inputs) counting `f ∈ ℕ[x_0, ..., x_{n-1}]` on
`{0, 1}^n` has at least `sep(sup(f))` addition (`+`) gates (and total gates). -/
theorem theoremA_counting_lb {n : ℕ} (f : MvPolynomial (Fin n) ℕ) (C : ArithCircuit n)
    (hC : CountsPoly C f) :
    sepNum (polySupport f) ≤ C.addGateCount ∧ sepNum (polySupport f) ≤ C.size := by
  have hsup : C.toSetCircuit.evalSet = polySupport f := by
    rw [C.toSetCircuit_evalSet, polySupport_eq_of_counts hC]
  have hadd : sepNum (polySupport f) ≤ C.addGateCount := by
    rw [← hsup, ← C.toSetCircuit_unionGateCount]
    exact theoremA_setCircuit_lb C.toSetCircuit
  exact ⟨hadd, le_trans hadd C.addGateCount_le_size⟩

/-- **Theorem A (Support-Separated Polynomials):** Whenever `sup(f)` is separated,
`C_{0/1}(f) ≥ C_{0/1}^+(f) ≥ |sup(f)| - 1`. -/
theorem theoremA_support_separated_lb {n : ℕ} (f : MvPolynomial (Fin n) ℕ)
    (hsep : IsFamilySeparated (polySupport f)) (C : ArithCircuit n) (hC : CountsPoly C f) :
    (polySupport f).card - 1 ≤ C.addGateCount ∧ (polySupport f).card - 1 ≤ C.size := by
  rw [← sepNum_of_isFamilySeparated hsep]
  exact theoremA_counting_lb f C hC

/-- **Theorem A (Multilinear Separated Polynomials):** For every multilinear separated
polynomial `f ∈ ℕ[x_0, ..., x_{n-1}]`, every `{+, ×}`-circuit counting `f` has at least
`|mon(f)| - 1` addition gates (and total gates). -/
theorem theoremA_multilinear_separated_lb {n : ℕ} (f : MvPolynomial (Fin n) ℕ)
    (hml : IsMultilinear f) (hsep : IsPolySeparated f) (C : ArithCircuit n)
    (hC : CountsPoly C f) :
    f.support.card - 1 ≤ C.addGateCount ∧ f.support.card - 1 ≤ C.size := by
  rw [← multilinear_card_polySupport hml]
  exact theoremA_support_separated_lb f ((multilinear_isPolySeparated_iff hml).mp hsep) C hC

/-! ### Application to `Clique_{n, r}` -/

/-- Edges of the complete graph `K_n` represented as `2`-element subsets of `Fin n`. -/
abbrev CliqueEdge (n : ℕ) := { e : Finset (Fin n) // e ∈ (Finset.univ : Finset (Fin n)).powersetCard 2 }

lemma card_cliqueEdge (n : ℕ) : Fintype.card (CliqueEdge n) = n.choose 2 := by
  rw [Fintype.card_coe, Finset.card_powersetCard, Finset.card_univ, Fintype.card_fin]

/-- Fixed bijection between edges of `K_n` and `Fin (n.choose 2)`. -/
noncomputable def cliqueEdgeEquiv (n : ℕ) : CliqueEdge n ≃ Fin (n.choose 2) :=
  Fintype.equivFinOfCardEq (card_cliqueEdge n)

/-- Edge set of the `r`-clique on vertex subset `U ⊆ Fin n`, indexed in `Fin (n.choose 2)`. -/
noncomputable def cliqueEdgeSet (n : ℕ) (U : Finset (Fin n)) : Finset (Fin (n.choose 2)) :=
  ((Finset.univ : Finset (CliqueEdge n)).filter (fun e => e.1 ⊆ U)).image (cliqueEdgeEquiv n)

/-- The family of edge sets of all `r`-cliques in `K_n`. -/
noncomputable def cliqueFamily (n r : ℕ) : SetFamily (n.choose 2) :=
  ((Finset.univ : Finset (Fin n)).powersetCard r).image (cliqueEdgeSet n)

/-- Indicator exponent vector `1_S : Fin m →₀ ℕ` of a subset `S ⊆ Fin m`. -/
noncomputable def indicatorExp {m : ℕ} (S : Finset (Fin m)) : Fin m →₀ ℕ :=
  Finsupp.equivFunOnFinite.symm (fun i => if i ∈ S then 1 else 0)

lemma indicatorExp_apply {m : ℕ} (S : Finset (Fin m)) (i : Fin m) :
    indicatorExp S i = if i ∈ S then 1 else 0 := rfl

lemma indicatorExp_support {m : ℕ} (S : Finset (Fin m)) : (indicatorExp S).support = S := by
  ext i; simp [Finsupp.mem_support_iff, indicatorExp_apply]

lemma indicatorExp_injective {m : ℕ} : Function.Injective (@indicatorExp m) := by
  intro S₁ S₂ h
  have := congrArg Finsupp.support h
  simpa [indicatorExp_support] using this

/-- The `r`-clique polynomial `Clique_{n, r}` on `n.choose 2` edge variables. -/
noncomputable def cliquePoly (n r : ℕ) : MvPolynomial (Fin (n.choose 2)) ℕ :=
  ∑ S ∈ cliqueFamily n r, MvPolynomial.monomial (indicatorExp S) 1

lemma cliqueEdgeSet_mem_iff (n : ℕ) (U : Finset (Fin n)) (e : CliqueEdge n) :
    cliqueEdgeEquiv n e ∈ cliqueEdgeSet n U ↔ e.1 ⊆ U := by
  unfold cliqueEdgeSet
  constructor
  · intro h
    obtain ⟨e', he', hEq⟩ := Finset.mem_image.mp h
    have heEq : e' = e := (cliqueEdgeEquiv n).injective hEq
    subst heEq
    exact (Finset.mem_filter.mp he').2
  · intro hsub
    exact Finset.mem_image.mpr ⟨e, Finset.mem_filter.mpr ⟨Finset.mem_univ _, hsub⟩, rfl⟩

lemma cliqueEdgeSet_injOn (n r : ℕ) (hr : 2 ≤ r) :
    Set.InjOn (cliqueEdgeSet n) (((Finset.univ : Finset (Fin n)).powersetCard r) : Set (Finset (Fin n))) := by
  intro U₁ hU₁ U₂ hU₂ hEq
  have h1 : U₁.card = r := (Finset.mem_powersetCard.mp hU₁).2
  have h2 : U₂.card = r := (Finset.mem_powersetCard.mp hU₂).2
  by_contra hne
  have hnot : ¬ (U₁ ⊆ U₂) := fun hsub => hne (Finset.eq_of_subset_of_card_le hsub (by omega))
  obtain ⟨v, hv₁, hv₂⟩ := Finset.not_subset.mp hnot
  have hcard_er : 0 < (U₁.erase v).card := by rw [Finset.card_erase_of_mem hv₁]; omega
  obtain ⟨w, hw⟩ := Finset.card_pos.mp hcard_er
  have hwne : w ≠ v := (Finset.mem_erase.mp hw).1
  have hw₁ : w ∈ U₁ := (Finset.mem_erase.mp hw).2
  let e : CliqueEdge n := ⟨{v, w}, Finset.mem_powersetCard.mpr
    ⟨Finset.subset_univ _, Finset.card_pair hwne.symm⟩⟩
  have heU₁ : cliqueEdgeEquiv n e ∈ cliqueEdgeSet n U₁ := by
    rw [cliqueEdgeSet_mem_iff]
    intro x hx
    simp only [e, Finset.mem_insert, Finset.mem_singleton] at hx
    rcases hx with rfl | rfl <;> assumption
  rw [hEq, cliqueEdgeSet_mem_iff] at heU₁
  exact hv₂ (heU₁ (by simp [e]))

lemma card_cliqueFamily (n r : ℕ) (hr : 2 ≤ r) :
    (cliqueFamily n r).card = n.choose r := by
  unfold cliqueFamily
  rw [Finset.card_image_of_injOn (cliqueEdgeSet_injOn n r hr),
    Finset.card_powersetCard, Finset.card_univ, Fintype.card_fin]

lemma card_cliqueEdgeSet (n : ℕ) (U : Finset (Fin n)) :
    (cliqueEdgeSet n U).card = U.card.choose 2 := by
  unfold cliqueEdgeSet
  rw [Finset.card_image_of_injective _ (cliqueEdgeEquiv n).injective]
  have hEq :
      ((Finset.univ : Finset (CliqueEdge n)).filter (fun e => e.1 ⊆ U)).card =
      (U.powersetCard 2).card := by
    apply Finset.card_bij (fun e _ => e.1)
    · intro e he
      rw [Finset.mem_powersetCard]
      exact ⟨(Finset.mem_filter.mp he).2, (Finset.mem_powersetCard.mp e.2).2⟩
    · intro e₁ _ e₂ _ h; exact Subtype.ext h
    · intro s hs
      rw [Finset.mem_powersetCard] at hs
      refine ⟨⟨s, Finset.mem_powersetCard.mpr ⟨Finset.subset_univ _, hs.2⟩⟩, ?_, rfl⟩
      simp [hs.1]
  rw [hEq, Finset.card_powersetCard]

/-- For every `r ≥ 2`, the union of two `r`-cliques in `K_n` cannot contain a third `r`-clique. -/
lemma isFamilySeparated_cliqueFamily (n r : ℕ) (hr : 2 ≤ r) :
    IsFamilySeparated (cliqueFamily n r) := by
  intro X hX Y hY hXY Z hZ hsub
  obtain ⟨U₁, hU₁, rfl⟩ := Finset.mem_image.mp hX
  obtain ⟨U₂, hU₂, rfl⟩ := Finset.mem_image.mp hY
  obtain ⟨U₃, hU₃, rfl⟩ := Finset.mem_image.mp hZ
  have hc₁ : U₁.card = r := (Finset.mem_powersetCard.mp hU₁).2
  have hc₂ : U₂.card = r := (Finset.mem_powersetCard.mp hU₂).2
  have hc₃ : U₃.card = r := (Finset.mem_powersetCard.mp hU₃).2
  by_contra hcontra
  push Not at hcontra
  have hne₁ : U₃ ≠ U₁ := fun h => hcontra.1 (congrArg (cliqueEdgeSet n) h)
  have hne₂ : U₃ ≠ U₂ := fun h => hcontra.2 (congrArg (cliqueEdgeSet n) h)
  have hnot₁ : ¬ (U₃ ⊆ U₁) := fun h => hne₁ (Finset.eq_of_subset_of_card_le h (by omega))
  have hnot₂ : ¬ (U₃ ⊆ U₂) := fun h => hne₂ (Finset.eq_of_subset_of_card_le h (by omega))
  obtain ⟨v₁, hv₁₃, hv₁₁⟩ := Finset.not_subset.mp hnot₁
  obtain ⟨v₂, hv₂₃, hv₂₂⟩ := Finset.not_subset.mp hnot₂
  -- Construct an edge {a, b} ⊆ U₃ not contained in U₁ and not contained in U₂
  obtain ⟨a, b, hab, ha₃, hb₃, hnotU₁, hnotU₂⟩ :
      ∃ a b : Fin n, a ≠ b ∧ a ∈ U₃ ∧ b ∈ U₃ ∧ ¬ ({a, b} ⊆ U₁) ∧ ¬ ({a, b} ⊆ U₂) := by
    by_cases hv : v₁ = v₂
    · subst hv
      have hpos : 0 < (U₃.erase v₁).card := by rw [Finset.card_erase_of_mem hv₁₃]; omega
      obtain ⟨w, hw⟩ := Finset.card_pos.mp hpos
      refine ⟨v₁, w, (Finset.mem_erase.mp hw).1.symm, hv₁₃, (Finset.mem_erase.mp hw).2, ?_, ?_⟩
      · intro h; exact hv₁₁ (h (by simp))
      · intro h; exact hv₂₂ (h (by simp))
    · refine ⟨v₁, v₂, hv, hv₁₃, hv₂₃, ?_, ?_⟩
      · intro h; exact hv₁₁ (h (by simp))
      · intro h; exact hv₂₂ (h (by simp))
  let e : CliqueEdge n := ⟨{a, b}, Finset.mem_powersetCard.mpr
    ⟨Finset.subset_univ _, Finset.card_pair hab⟩⟩
  have he₃ : cliqueEdgeEquiv n e ∈ cliqueEdgeSet n U₃ := by
    rw [cliqueEdgeSet_mem_iff]
    intro x hx; simp only [e, Finset.mem_insert, Finset.mem_singleton] at hx
    rcases hx with rfl | rfl <;> assumption
  rcases Finset.mem_union.mp (hsub he₃) with he₁ | he₂
  · rw [cliqueEdgeSet_mem_iff] at he₁; exact hnotU₁ he₁
  · rw [cliqueEdgeSet_mem_iff] at he₂; exact hnotU₂ he₂

lemma cliquePoly_support (n r : ℕ) :
    (cliquePoly n r).support = (cliqueFamily n r).image indicatorExp := by
  ext e
  unfold cliquePoly
  rw [MvPolynomial.mem_support_iff, MvPolynomial.coeff_sum]
  simp only [MvPolynomial.coeff_monomial, Finset.mem_image]
  constructor
  · intro hne
    obtain ⟨S, hS, hS'⟩ := Finset.exists_ne_zero_of_sum_ne_zero hne
    by_cases hEq : indicatorExp S = e
    · exact ⟨S, hS, hEq⟩
    · simp [hEq] at hS'
  · rintro ⟨S, hS, rfl⟩
    have hsum : (∑ S' ∈ cliqueFamily n r, if indicatorExp S' = indicatorExp S then (1 : ℕ) else 0) = 1 := by
      rw [Finset.sum_eq_single S]
      · simp
      · intro S' _ hne
        rw [ite_eq_right (fun h => hne (indicatorExp_injective h))]
      · intro hnot; exact absurd hS hnot
    omega

lemma cliquePoly_isMultilinear (n r : ℕ) : IsMultilinear (cliquePoly n r) := by
  intro e he i
  rw [cliquePoly_support] at he
  obtain ⟨S, _, rfl⟩ := Finset.mem_image.mp he
  rw [indicatorExp_apply]
  split_ifs <;> omega

lemma cliquePoly_polySupport (n r : ℕ) : polySupport (cliquePoly n r) = cliqueFamily n r := by
  unfold polySupport
  rw [cliquePoly_support]
  ext S
  simp only [Finset.mem_image]
  constructor
  · rintro ⟨_, ⟨T, hT, rfl⟩, rfl⟩; rwa [indicatorExp_support]
  · intro hS; exact ⟨indicatorExp S, ⟨S, hS, rfl⟩, indicatorExp_support S⟩

/-- **Corollary of Theorem A (`Clique_{n, r}`):** For all `n` and `r ≥ 2`, `Clique_{n, r}` is
multilinear and separated with `n.choose r` monomials, and every `{+, ×}`-circuit (even with
`ℕ` constants) counting `Clique_{n, r}` has at least `n.choose r - 1` addition gates. -/
theorem corollary_clique_counting_lb (n r : ℕ) (hr : 2 ≤ r) :
    IsMultilinear (cliquePoly n r) ∧
    IsPolySeparated (cliquePoly n r) ∧
    (cliquePoly n r).support.card = n.choose r ∧
    (∀ C : ArithCircuit (n.choose 2), CountsPoly C (cliquePoly n r) →
      n.choose r - 1 ≤ C.addGateCount ∧ n.choose r - 1 ≤ C.size) := by
  have hml := cliquePoly_isMultilinear n r
  have hsup := cliquePoly_polySupport n r
  have hsepF := isFamilySeparated_cliqueFamily n r hr
  have hsep : IsPolySeparated (cliquePoly n r) := by
    rw [multilinear_isPolySeparated_iff hml, hsup]
    exact hsepF
  have hcard : (cliquePoly n r).support.card = n.choose r := by
    rw [← multilinear_card_polySupport hml, hsup, card_cliqueFamily n r hr]
  refine ⟨hml, hsep, hcard, ?_⟩
  intro C hC
  rw [← hcard]
  exact theoremA_multilinear_separated_lb (cliquePoly n r) hml hsep C hC

/-! ## Section 4: Schnorr's Classical Lower Bound for Computing Circuits `C(f)` -/

/-- Minkowski sumset `A + B := { a + b : a ∈ A, b ∈ B }` of exponent-vector sets. -/
noncomputable def minkowski {n : ℕ} (A B : Finset (Fin n →₀ ℕ)) : Finset (Fin n →₀ ℕ) :=
  (A ×ˢ B).image fun p => p.1 + p.2

lemma mem_minkowski {n : ℕ} {A B : Finset (Fin n →₀ ℕ)} {e : Fin n →₀ ℕ} :
    e ∈ minkowski A B ↔ ∃ a ∈ A, ∃ b ∈ B, a + b = e := by
  unfold minkowski
  simp only [Finset.mem_image, Finset.mem_product, Prod.exists]
  constructor
  · rintro ⟨a, b, ⟨ha, hb⟩, rfl⟩; exact ⟨a, ha, b, hb, rfl⟩
  · rintro ⟨a, ha, b, hb, rfl⟩; exact ⟨a, b, ⟨ha, hb⟩, rfl⟩

@[simp] lemma minkowski_zero_left {n : ℕ} (B : Finset (Fin n →₀ ℕ)) :
    minkowski {0} B = B := by
  ext e; simp [mem_minkowski]

@[simp] lemma minkowski_zero_right {n : ℕ} (A : Finset (Fin n →₀ ℕ)) :
    minkowski A {0} = A := by
  ext e; simp [mem_minkowski]

lemma minkowski_assoc {n : ℕ} (A B C : Finset (Fin n →₀ ℕ)) :
    minkowski (minkowski A B) C = minkowski A (minkowski B C) := by
  ext e
  simp only [mem_minkowski]
  constructor
  · rintro ⟨ab, ⟨a, ha, b, hb, rfl⟩, c, hc, rfl⟩
    exact ⟨a, ha, b + c, ⟨b, hb, c, hc, rfl⟩, (add_assoc a b c).symm⟩
  · rintro ⟨a, ha, bc, ⟨b, hb, c, hc, rfl⟩, rfl⟩
    exact ⟨a + b, ⟨a, ha, b, hb, rfl⟩, c, hc, add_assoc a b c⟩

/-- Iterated Minkowski sum `Y^{⊕ k}`. -/
noncomputable def iterMinkowski {n : ℕ} (Y : Finset (Fin n →₀ ℕ)) : ℕ → Finset (Fin n →₀ ℕ)
  | 0 => {0}
  | k + 1 => minkowski Y (iterMinkowski Y k)

lemma iterMinkowski_add {n : ℕ} (Y : Finset (Fin n →₀ ℕ)) (k₁ k₂ : ℕ) :
    iterMinkowski Y (k₁ + k₂) = minkowski (iterMinkowski Y k₁) (iterMinkowski Y k₂) := by
  induction k₁ with
  | zero => simp [iterMinkowski]
  | succ k₁ ih =>
    rw [Nat.succ_add, iterMinkowski, iterMinkowski, ih, minkowski_assoc]

lemma iterMinkowski_singleton {n : ℕ} (e : Fin n →₀ ℕ) :
    ∀ k : ℕ, iterMinkowski ({e} : Finset (Fin n →₀ ℕ)) k = {k • e}
  | 0 => by simp [iterMinkowski]
  | k + 1 => by
    rw [iterMinkowski, iterMinkowski_singleton e k]
    ext x
    simp only [mem_minkowski, Finset.mem_singleton]
    constructor
    · rintro ⟨a, rfl, b, rfl, rfl⟩; rw [succ_nsmul', add_comm]
    · rintro rfl; exact ⟨e, rfl, k • e, rfl, by rw [succ_nsmul', add_comm]⟩

lemma mem_iterMinkowski_pair {n : ℕ} (e₁ e₂ : Fin n →₀ ℕ) :
    ∀ k j : ℕ, j ≤ k → j • e₁ + (k - j) • e₂ ∈ iterMinkowski ({e₁, e₂} : Finset (Fin n →₀ ℕ)) k
  | 0, j, hj => by
    have hj0 : j = 0 := by omega
    subst hj0; simp [iterMinkowski]
  | k + 1, j, hj => by
    rw [iterMinkowski, mem_minkowski]
    by_cases hj0 : j = 0
    · subst hj0
      refine ⟨e₂, by simp, 0 • e₁ + k • e₂, mem_iterMinkowski_pair e₁ e₂ k 0 (Nat.zero_le _), ?_⟩
      simp [succ_nsmul', add_comm]
    · refine ⟨e₁, by simp, (j - 1) • e₁ + (k - (j - 1)) • e₂,
          mem_iterMinkowski_pair e₁ e₂ k (j - 1) (by omega), ?_⟩
      have hsub : k + 1 - j = k - (j - 1) := by omega
      rw [hsub, ← add_assoc]
      congr 1
      have hj1 : j = (j - 1) + 1 := by omega
      conv_rhs => rw [hj1]
      rw [succ_nsmul', add_comm]

/-- Polynomial semiring over exponent-vector sets: pairs `(k, c)` standing for `y^k · x^c`. -/
abbrev MonoPoly (n : ℕ) := Finset (ℕ × (Fin n →₀ ℕ))

noncomputable def mulMonoPoly {n : ℕ} (P Q : MonoPoly n) : MonoPoly n :=
  (P ×ˢ Q).image fun x => (x.1.1 + x.2.1, x.1.2 + x.2.2)

noncomputable def evalMonoPoly {n : ℕ} (Y : Finset (Fin n →₀ ℕ)) (P : MonoPoly n) : Finset (Fin n →₀ ℕ) :=
  P.biUnion fun p => minkowski (iterMinkowski Y p.1) {p.2}

lemma evalMonoPoly_union {n : ℕ} (Y : Finset (Fin n →₀ ℕ)) (P Q : MonoPoly n) :
    evalMonoPoly Y (P ∪ Q) = evalMonoPoly Y P ∪ evalMonoPoly Y Q :=
  Finset.union_biUnion

lemma evalMonoPoly_mul {n : ℕ} (Y : Finset (Fin n →₀ ℕ)) (P Q : MonoPoly n) :
    evalMonoPoly Y (mulMonoPoly P Q) = minkowski (evalMonoPoly Y P) (evalMonoPoly Y Q) := by
  ext e
  simp only [evalMonoPoly, mulMonoPoly, Finset.mem_biUnion, Finset.mem_image, Finset.mem_product,
    mem_minkowski, Finset.mem_singleton]
  constructor
  · rintro ⟨⟨k, c⟩, ⟨⟨⟨k₁, c₁⟩, ⟨k₂, c₂⟩⟩, ⟨h1, h2⟩, hEq⟩, u, hu, z, hzc, huz⟩
    cases hEq
    dsimp only at hu hzc
    rw [iterMinkowski_add, mem_minkowski] at hu
    obtain ⟨u₁, hu₁, u₂, hu₂, hU⟩ := hu
    refine ⟨u₁ + c₁, ⟨(k₁, c₁), h1, u₁, hu₁, c₁, rfl, rfl⟩,
            u₂ + c₂, ⟨(k₂, c₂), h2, u₂, hu₂, c₂, rfl, rfl⟩, ?_⟩
    rw [← huz, ← hU, hzc]; abel
  · rintro ⟨s₁, ⟨⟨k₁, c₁⟩, h1, u₁, hu₁, z₁, hz₁, hs₁⟩,
            s₂, ⟨⟨k₂, c₂⟩, h2, u₂, hu₂, z₂, hz₂, hs₂⟩, hs⟩
    dsimp only at hu₁ hz₁ hu₂ hz₂
    refine ⟨(k₁ + k₂, c₁ + c₂), ⟨((k₁, c₁), (k₂, c₂)), ⟨h1, h2⟩, rfl⟩,
            u₁ + u₂, ?_, c₁ + c₂, rfl, ?_⟩
    · rw [iterMinkowski_add]; exact mem_minkowski.mpr ⟨u₁, hu₁, u₂, hu₂, rfl⟩
    · rw [← hs, ← hs₁, ← hs₂, hz₁, hz₂]; abel

lemma evalMonoPoly_const {n : ℕ} (Y : Finset (Fin n →₀ ℕ)) (c : Fin n →₀ ℕ) :
    evalMonoPoly Y {(0, c)} = {c} := by
  simp [evalMonoPoly, iterMinkowski]

lemma evalMonoPoly_var {n : ℕ} (Y : Finset (Fin n →₀ ℕ)) :
    evalMonoPoly Y {(1, 0)} = Y := by
  simp [evalMonoPoly, iterMinkowski]

lemma iterMinkowski_mono {n : ℕ} {Y₁ Y₂ : Finset (Fin n →₀ ℕ)} (hY : Y₁ ⊆ Y₂) :
    ∀ k : ℕ, iterMinkowski Y₁ k ⊆ iterMinkowski Y₂ k
  | 0 => Finset.Subset.rfl
  | k + 1 => by
    intro e he
    obtain ⟨a, ha, b, hb, rfl⟩ := mem_minkowski.mp he
    exact mem_minkowski.mpr ⟨a, hY ha, b, iterMinkowski_mono hY k hb, rfl⟩

lemma evalMonoPoly_mono {n : ℕ} {Y₁ Y₂ : Finset (Fin n →₀ ℕ)} (hY : Y₁ ⊆ Y₂) (P : MonoPoly n) :
    evalMonoPoly Y₁ P ⊆ evalMonoPoly Y₂ P := by
  intro e he
  simp only [evalMonoPoly, Finset.mem_biUnion, mem_minkowski, Finset.mem_singleton] at he ⊢
  obtain ⟨p, hp, u, hu, _, rfl, rfl⟩ := he
  exact ⟨p, hp, u, iterMinkowski_mono hY p.1 hu, p.2, rfl, rfl⟩

/-- Predicate that an arithmetic circuit wire is not `.const 0`. -/
def ArithWire.IsNonzeroConst {n m : ℕ} : ArithWire n m → Prop
  | .var _ => True
  | .const 0 => False
  | .const (_ + 1) => True
  | .gate _ => True

def ArithCircuit.HasNoZeroConst {n : ℕ} (C : ArithCircuit n) : Prop :=
  (∀ g : Fin C.size, (C.gates g).lhs.IsNonzeroConst ∧ (C.gates g).rhs.IsNonzeroConst) ∧
  C.output.IsNonzeroConst

/-- Prune all zero-evaluating gates from an `ArithCircuit` without changing gate indices. -/
noncomputable def ArithCircuit.pruneZero {n : ℕ} (C : ArithCircuit n) : ArithCircuit n where
  size := C.size
  gates := fun g =>
    letI := Classical.decEq (MvPolynomial (Fin n) ℕ)
    if C.evalGate g = 0 then
      ⟨.mul, .const 1, .const 1⟩
    else
      let G := C.gates g
      match G.op with
      | .mul => G
      | .add =>
        if C.evalWire (le_of_lt g.isLt) G.lhs = 0 then
          ⟨.mul, .const 1, G.rhs⟩
        else if C.evalWire (le_of_lt g.isLt) G.rhs = 0 then
          ⟨.mul, G.lhs, .const 1⟩
        else
          G
  output := C.output

lemma ArithCircuit.pruneZero_hasNoZeroConst {n : ℕ} (C : ArithCircuit n) (hne : C.evalPoly ≠ 0) :
    C.pruneZero.HasNoZeroConst := by
  have hwire_ne : ∀ {m : ℕ} (hm : m ≤ C.size) (w : ArithWire n m),
      C.evalWire hm w ≠ 0 → w.IsNonzeroConst := by
    intro m hm w hw
    cases w with
    | var _ => trivial
    | const c =>
      cases c with
      | zero => exact absurd (by simp [ArithCircuit.evalWire]) hw
      | succ _ => trivial
    | gate _ => trivial
  constructor
  · intro g
    unfold pruneZero
    dsimp only
    by_cases h0 : C.evalGate g = 0
    · rw [ite_eq_left h0]; exact ⟨trivial, trivial⟩
    · rw [ite_eq_right h0]
      have hge := C.evalGate_eq g
      cases hop : (C.gates g).op with
      | mul =>
        rw [hop] at hge
        dsimp only at hge ⊢
        have hne' : C.evalWire (le_of_lt g.isLt) (C.gates g).lhs *
            C.evalWire (le_of_lt g.isLt) (C.gates g).rhs ≠ 0 := by rw [← hge]; exact h0
        exact ⟨hwire_ne _ _ (left_ne_zero_of_mul hne'), hwire_ne _ _ (right_ne_zero_of_mul hne')⟩
      | add =>
        rw [hop] at hge
        dsimp only at hge ⊢
        by_cases hl : C.evalWire (le_of_lt g.isLt) (C.gates g).lhs = 0
        · rw [ite_eq_left hl]
          have hr' : C.evalWire (le_of_lt g.isLt) (C.gates g).rhs ≠ 0 := by
            intro hr0; apply h0; rw [hge, hl, hr0, add_zero]
          exact ⟨trivial, hwire_ne _ _ hr'⟩
        · rw [ite_eq_right hl]
          by_cases hr : C.evalWire (le_of_lt g.isLt) (C.gates g).rhs = 0
          · rw [ite_eq_left hr]
            exact ⟨hwire_ne _ _ hl, trivial⟩
          · rw [ite_eq_right hr]
            exact ⟨hwire_ne _ _ hl, hwire_ne _ _ hr⟩
  · exact hwire_ne le_rfl C.output hne

lemma ArithCircuit.pruneZero_addGateCount_le {n : ℕ} (C : ArithCircuit n) :
    C.pruneZero.addGateCount ≤ C.addGateCount := by
  unfold addGateCount
  change (Finset.univ.filter (fun g : Fin C.size => (C.pruneZero.gates g).op = .add)).card ≤
    (Finset.univ.filter (fun g : Fin C.size => (C.gates g).op = .add)).card
  apply Finset.card_le_card
  intro g hg
  rw [Finset.mem_filter] at hg ⊢
  refine ⟨Finset.mem_univ g, ?_⟩
  have hg' := hg.2
  unfold pruneZero at hg'
  dsimp only at hg'
  by_cases h0 : C.evalGate g = 0
  · rw [ite_eq_left h0] at hg'; cases hg'
  · rw [ite_eq_right h0] at hg'
    cases hop : (C.gates g).op with
    | mul => rw [hop] at hg'; dsimp only at hg'; rw [hop] at hg'; cases hg'
    | add => rfl

lemma ArithCircuit.pruneZero_evalGate {n : ℕ} (C : ArithCircuit n) :
    ∀ g : Fin C.size, C.evalGate g ≠ 0 → C.pruneZero.evalGate g = C.evalGate g := by
  intro g
  induction hidx : g.val using Nat.strong_induction_on generalizing g with
  | _ k ih =>
    intro hgne
    have hwire : ∀ (w : ArithWire n g.val),
        C.evalWire (le_of_lt g.isLt) w ≠ 0 →
        C.pruneZero.evalWire (le_of_lt g.isLt) w = C.evalWire (le_of_lt g.isLt) w := by
      intro w hwne
      cases w with
      | var _ => rfl
      | const _ => rfl
      | gate h =>
        exact ih h.val (hidx ▸ h.isLt) ⟨h.val, lt_trans h.isLt g.isLt⟩ rfl hwne
    rw [C.pruneZero.evalGate_eq g]
    have hCeq := C.evalGate_eq g
    cases hop : (C.gates g).op with
    | mul =>
      rw [hop] at hCeq
      dsimp only at hCeq
      have hg : C.pruneZero.gates g = C.gates g := by
        unfold pruneZero; dsimp only; rw [ite_eq_right hgne, hop]
      rw [hg, hop]
      dsimp only
      have hne' : C.evalWire (le_of_lt g.isLt) (C.gates g).lhs *
          C.evalWire (le_of_lt g.isLt) (C.gates g).rhs ≠ 0 := by rw [← hCeq]; exact hgne
      rw [hwire _ (left_ne_zero_of_mul hne'), hwire _ (right_ne_zero_of_mul hne'), hCeq]
    | add =>
      rw [hop] at hCeq
      dsimp only at hCeq
      by_cases hl : C.evalWire (le_of_lt g.isLt) (C.gates g).lhs = 0
      · have hg : C.pruneZero.gates g = ⟨.mul, .const 1, (C.gates g).rhs⟩ := by
          unfold pruneZero; dsimp only; rw [ite_eq_right hgne, hop]; dsimp only; rw [ite_eq_left hl]
        rw [hg]
        have hr' : C.evalWire (le_of_lt g.isLt) (C.gates g).rhs ≠ 0 := by
          intro hr0; apply hgne; rw [hCeq, hl, hr0, add_zero]
        dsimp only
        change MvPolynomial.C 1 * C.pruneZero.evalWire (le_of_lt g.isLt) (C.gates g).rhs = C.evalGate g
        rw [map_one, one_mul, hwire _ hr', hCeq, hl, zero_add]
      · by_cases hr : C.evalWire (le_of_lt g.isLt) (C.gates g).rhs = 0
        · have hg : C.pruneZero.gates g = ⟨.mul, (C.gates g).lhs, .const 1⟩ := by
            unfold pruneZero; dsimp only; rw [ite_eq_right hgne, hop]; dsimp only
            rw [ite_eq_right hl, ite_eq_left hr]
          rw [hg]
          dsimp only
          change C.pruneZero.evalWire (le_of_lt g.isLt) (C.gates g).lhs * MvPolynomial.C 1 = C.evalGate g
          rw [map_one, mul_one, hwire _ hl, hCeq, hr, add_zero]
        · have hg : C.pruneZero.gates g = C.gates g := by
            unfold pruneZero; dsimp only; rw [ite_eq_right hgne, hop]; dsimp only
            rw [ite_eq_right hl, ite_eq_right hr]
          rw [hg, hop]
          dsimp only
          rw [hwire _ hl, hwire _ hr, hCeq]

lemma ArithCircuit.pruneZero_evalPoly {n : ℕ} (C : ArithCircuit n) (hne : C.evalPoly ≠ 0) :
    C.pruneZero.evalPoly = C.evalPoly := by
  unfold evalPoly
  change C.pruneZero.evalWire le_rfl C.output = C.evalWire le_rfl C.output
  cases hw : C.output with
  | var _ => rfl
  | const _ => rfl
  | gate g =>
    have hgne : C.evalGate g ≠ 0 := by simpa [evalPoly, hw, evalWire] using hne
    exact C.pruneZero_evalGate g hgne

lemma ArithCircuit.evalGate_singleton_support_of_no_add_below {n : ℕ} (C : ArithCircuit n)
    (hne : C.HasNoZeroConst) (k : ℕ)
    (hno : ∀ g : Fin C.size, g.val < k → (C.gates g).op = .mul) :
    ∀ g : Fin C.size, g.val < k → ∃ e : Fin n →₀ ℕ, (C.evalGate g).support = {e} := by
  intro g hg
  induction hidx : g.val using Nat.strong_induction_on generalizing g with
  | _ m ih =>
    have hwire : ∀ (w : ArithWire n g.val), w.IsNonzeroConst →
        ∃ e : Fin n →₀ ℕ, (C.evalWire (le_of_lt g.isLt) w).support = {e} := by
      intro w hw
      cases w with
      | var i => exact ⟨Finsupp.single i 1, MvPolynomial.support_X⟩
      | const c =>
        cases c with
        | zero => exact absurd hw (by simp [ArithWire.IsNonzeroConst])
        | succ c' =>
          refine ⟨0, ?_⟩
          simp only [ArithCircuit.evalWire, MvPolynomial.C_apply]
          exact support_monomial_ne_zero (Nat.succ_ne_zero c')
      | gate h =>
        exact ih h.val (hidx ▸ h.isLt) ⟨h.val, lt_trans h.isLt g.isLt⟩ (lt_trans h.isLt hg) rfl
    obtain ⟨el, hel⟩ := hwire (C.gates g).lhs (hne.1 g).1
    obtain ⟨er, her⟩ := hwire (C.gates g).rhs (hne.1 g).2
    refine ⟨el + er, ?_⟩
    rw [C.evalGate_eq g, hno g hg, support_mul_nat, hel, her]
    simp

lemma ArithCircuit.evalWire_singleton_support_of_no_add_below {n m : ℕ} (C : ArithCircuit n)
    (hne : C.HasNoZeroConst) (hm : m ≤ C.size)
    (hno : ∀ g : Fin C.size, g.val < m → (C.gates g).op = .mul)
    (w : ArithWire n m) (hw : w.IsNonzeroConst) :
    ∃ e : Fin n →₀ ℕ, (C.evalWire hm w).support = {e} := by
  cases w with
  | var i => exact ⟨Finsupp.single i 1, MvPolynomial.support_X⟩
  | const c =>
    cases c with
    | zero => exact absurd hw (by simp [ArithWire.IsNonzeroConst])
    | succ c' =>
      refine ⟨0, ?_⟩
      simp only [ArithCircuit.evalWire, MvPolynomial.C_apply]
      exact support_monomial_ne_zero (Nat.succ_ne_zero c')
  | gate h =>
    exact C.evalGate_singleton_support_of_no_add_below hne m hno ⟨h.val, lt_of_lt_of_le h.isLt hm⟩ h.isLt

/-- Evaluate an `ArithCircuit` in `MonoPoly n` treating gate `u₀` as formal indeterminate `y`. -/
noncomputable def ArithCircuit.evalGateMonoPoly {n : ℕ} (C : ArithCircuit n) (u₀ g : Fin C.size) :
    MonoPoly n :=
  if g = u₀ then
    {(1, 0)}
  else
    let G := C.gates g
    let evalW : ArithWire n g.val → MonoPoly n
      | .var i => {(0, Finsupp.single i 1)}
      | .const 0 => ∅
      | .const (_ + 1) => {(0, 0)}
      | .gate h => C.evalGateMonoPoly u₀ ⟨h.val, lt_trans h.isLt g.isLt⟩
    let l := evalW G.lhs
    let r := evalW G.rhs
    match G.op with
    | .add => l ∪ r
    | .mul => mulMonoPoly l r
termination_by g.val

noncomputable def ArithCircuit.evalWireMonoPoly {n m : ℕ} (C : ArithCircuit n) (u₀ : Fin C.size)
    (hm : m ≤ C.size) : ArithWire n m → MonoPoly n
  | .var i => {(0, Finsupp.single i 1)}
  | .const 0 => ∅
  | .const (_ + 1) => {(0, 0)}
  | .gate h => C.evalGateMonoPoly u₀ ⟨h.val, lt_of_lt_of_le h.isLt hm⟩

noncomputable def ArithCircuit.evalMonoPolyOut {n : ℕ} (C : ArithCircuit n) (u₀ : Fin C.size) :
    MonoPoly n :=
  C.evalWireMonoPoly u₀ le_rfl C.output

lemma ArithCircuit.evalGateMonoPoly_eq {n : ℕ} (C : ArithCircuit n) (u₀ g : Fin C.size) :
    C.evalGateMonoPoly u₀ g =
      if g = u₀ then
        {(1, 0)}
      else
        match (C.gates g).op with
        | .add => C.evalWireMonoPoly u₀ (le_of_lt g.isLt) (C.gates g).lhs ∪
                  C.evalWireMonoPoly u₀ (le_of_lt g.isLt) (C.gates g).rhs
        | .mul => mulMonoPoly (C.evalWireMonoPoly u₀ (le_of_lt g.isLt) (C.gates g).lhs)
                              (C.evalWireMonoPoly u₀ (le_of_lt g.isLt) (C.gates g).rhs) := by
  rw [ArithCircuit.evalGateMonoPoly]
  split_ifs with h
  · rfl
  · have hwire : ∀ (w : ArithWire n g.val),
        (match w with
          | .var i => ({(0, Finsupp.single i 1)} : MonoPoly n)
          | .const 0 => ∅
          | .const (_ + 1) => {(0, 0)}
          | .gate h => C.evalGateMonoPoly u₀ ⟨h.val, lt_trans h.isLt g.isLt⟩) =
        C.evalWireMonoPoly u₀ (le_of_lt g.isLt) w := by
      intro w
      cases w with
      | var _ => rfl
      | const c => cases c <;> rfl
      | gate _ => rfl
    dsimp only
    rw [hwire, hwire]

/-- Bypassing a `+`-gate `u₀` by replacing it with `mul lhs (const 1)`. -/
def ArithCircuit.bypassAdd {n : ℕ} (C : ArithCircuit n) (u₀ : Fin C.size) : ArithCircuit n where
  size := C.size
  gates := fun g =>
    if h : g = u₀ then ⟨.mul, h ▸ (C.gates u₀).lhs, .const 1⟩ else C.gates g
  output := C.output

lemma ArithCircuit.bypassAdd_hasNoZeroConst {n : ℕ} (C : ArithCircuit n) (hne : C.HasNoZeroConst)
    (u₀ : Fin C.size) : (C.bypassAdd u₀).HasNoZeroConst := by
  constructor
  · change ∀ g : Fin C.size,
      ((C.bypassAdd u₀).gates g).lhs.IsNonzeroConst ∧
      ((C.bypassAdd u₀).gates g).rhs.IsNonzeroConst
    intro g
    rcases eq_or_ne g u₀ with rfl | hne_g
    · unfold bypassAdd; simp only [↓reduceDIte]; exact ⟨(hne.1 g).1, trivial⟩
    · unfold bypassAdd; simp [hne_g, hne.1 g]
  · exact hne.2

lemma ArithCircuit.bypassAdd_addGateCount {n : ℕ} (C : ArithCircuit n) (u₀ : Fin C.size)
    (hu₀ : (C.gates u₀).op = .add) :
    (C.bypassAdd u₀).addGateCount = C.addGateCount - 1 := by
  unfold addGateCount
  have hsub :
      (Finset.univ.filter (fun g : Fin C.size => ((C.bypassAdd u₀).gates g).op = .add)) =
      (Finset.univ.filter (fun g : Fin C.size => (C.gates g).op = .add)).erase u₀ := by
    ext g
    rw [Finset.mem_filter, Finset.mem_erase, Finset.mem_filter]
    rcases eq_or_ne g u₀ with rfl | hne_g
    · simp [bypassAdd]
    · simp [bypassAdd, hne_g]
  change (Finset.univ.filter (fun g : Fin C.size => ((C.bypassAdd u₀).gates g).op = .add)).card = _
  rw [hsub, Finset.card_erase_of_mem]
  simp [hu₀]

lemma ArithCircuit.evalGate_support_eq_evalMonoPoly {n : ℕ} (C : ArithCircuit n) (u₀ : Fin C.size)
    (gates' : (g : Fin C.size) → ArithGate n g.val) (out' : ArithWire n C.size)
    (hgates : ∀ g : Fin C.size, g ≠ u₀ → gates' g = C.gates g) :
    let C' : ArithCircuit n := ⟨C.size, gates', out'⟩
    ∀ g : Fin C.size,
      (C'.evalGate g).support =
        evalMonoPoly (C'.evalGate u₀).support (C.evalGateMonoPoly u₀ g) := by
  intro C' g
  induction hidx : g.val using Nat.strong_induction_on generalizing g with
  | _ k ih =>
    by_cases hgu : g = u₀
    · subst hgu
      rw [C.evalGateMonoPoly_eq g g, ite_eq_left rfl, evalMonoPoly_var]
    · have hwire : ∀ (w : ArithWire n g.val),
          (C'.evalWire (le_of_lt g.isLt) w).support =
            evalMonoPoly (C'.evalGate u₀).support
              (C.evalWireMonoPoly u₀ (le_of_lt g.isLt) w) := by
        intro w
        cases w with
        | var i =>
          simp [ArithCircuit.evalWire, ArithCircuit.evalWireMonoPoly, evalMonoPoly_const,
            MvPolynomial.support_X]
        | const c =>
          cases c with
          | zero => simp [ArithCircuit.evalWire, ArithCircuit.evalWireMonoPoly, evalMonoPoly]
          | succ c' =>
            simp only [ArithCircuit.evalWire, ArithCircuit.evalWireMonoPoly, evalMonoPoly_const,
              MvPolynomial.C_apply]
            exact support_monomial_ne_zero (Nat.succ_ne_zero c')
        | gate h =>
          simp only [ArithCircuit.evalWire, ArithCircuit.evalWireMonoPoly]
          exact ih h.val (hidx ▸ h.isLt) ⟨h.val, lt_trans h.isLt g.isLt⟩ rfl
      rw [C'.evalGate_eq g, C.evalGateMonoPoly_eq u₀ g, ite_eq_right hgu]
      have hgEq : C'.gates g = C.gates g := hgates g hgu
      rw [hgEq]
      cases (C.gates g).op with
      | add =>
        rw [support_add_nat, evalMonoPoly_union, hwire, hwire]
      | mul =>
        rw [support_mul_nat, evalMonoPoly_mul, hwire, hwire]; rfl

lemma ArithCircuit.evalPoly_support_eq_evalMonoPoly {n : ℕ} (C : ArithCircuit n) (u₀ : Fin C.size)
    (gates' : (g : Fin C.size) → ArithGate n g.val)
    (hgates : ∀ g : Fin C.size, g ≠ u₀ → gates' g = C.gates g) :
    let C' : ArithCircuit n := ⟨C.size, gates', C.output⟩
    C'.evalPoly.support =
      evalMonoPoly (C'.evalGate u₀).support (C.evalMonoPolyOut u₀) := by
  intro C'
  unfold evalPoly evalMonoPolyOut
  change (C'.evalWire le_rfl C.output).support =
    evalMonoPoly (C'.evalGate u₀).support (C.evalWireMonoPoly u₀ le_rfl C.output)
  cases hw : C.output with
  | var i => simp [evalWire, evalWireMonoPoly, evalMonoPoly_const, MvPolynomial.support_X]
  | const c =>
    cases c with
    | zero => simp [evalWire, evalWireMonoPoly, evalMonoPoly]
    | succ c' =>
      simp only [evalWire, evalWireMonoPoly, evalMonoPoly_const, MvPolynomial.C_apply]
      exact support_monomial_ne_zero (Nat.succ_ne_zero c')
  | gate g =>
    exact C.evalGate_support_eq_evalMonoPoly u₀ gates' C.output hgates g

/-- Core combinatorial step of Schnorr's theorem: if `F = evalMonoPoly {e₁, e₂} Q` is separated
with `e₁ ≠ e₂`, then `Q` has no terms of `y`-degree `≥ 2` and at most one term of `y`-degree `1`,
so `|F \ evalMonoPoly {e₁} Q| ≤ 1`. -/
lemma schnorr_bypass_loss_le_one {n : ℕ} {e₁ e₂ : Fin n →₀ ℕ} (hne : e₁ ≠ e₂) (Q : MonoPoly n)
    (hsep : ∀ p ∈ evalMonoPoly {e₁, e₂} Q, ∀ q ∈ evalMonoPoly {e₁, e₂} Q, p ≠ q →
      ∀ r ∈ evalMonoPoly {e₁, e₂} Q, r ≤ p + q → r = p ∨ r = q) :
    (evalMonoPoly {e₁, e₂} Q \ evalMonoPoly {e₁} Q).card ≤ 1 := by
  set F := evalMonoPoly {e₁, e₂} Q
  set F₁ := evalMonoPoly {e₁} Q
  -- Step 1: No (k, c) ∈ Q can have k ≥ 2
  have hdeg : ∀ p ∈ Q, p.1 ≤ 1 := by
    intro ⟨k, c⟩ hp
    by_contra hk
    push Not at hk
    have hmem : ∀ j ≤ k, j • e₁ + (k - j) • e₂ + c ∈ F := by
      intro j hj
      simp only [F, evalMonoPoly, Finset.mem_biUnion, mem_minkowski, Finset.mem_singleton]
      exact ⟨(k, c), hp, j • e₁ + (k - j) • e₂, mem_iterMinkowski_pair e₁ e₂ k j hj, c, rfl, rfl⟩
    set m₀ := k • e₁ + (k - k) • e₂ + c
    set m₁ := (k - 1) • e₁ + (k - (k - 1)) • e₂ + c
    set m₂ := (k - 2) • e₁ + (k - (k - 2)) • e₂ + c
    have hm₀ : m₀ ∈ F := hmem k le_rfl
    have hm₁ : m₁ ∈ F := hmem (k - 1) (by omega)
    have hm₂ : m₂ ∈ F := hmem (k - 2) (by omega)
    have hle : m₁ ≤ m₀ + m₂ := by
      intro i
      simp only [m₀, m₁, m₂, Finsupp.add_apply, Finsupp.smul_apply, smul_eq_mul]
      have h1 : k - k = 0 := Nat.sub_self k
      have h2 : k - (k - 1) = 1 := by omega
      have h3 : k - (k - 2) = 2 := by omega
      rw [h1, h2, h3]
      have : k + (k - 2) = 2 * (k - 1) := by omega
      nlinarith
    have h02 : m₀ ≠ m₂ := by
      intro heq
      apply hne
      ext i
      have hi := DFunLike.congr_fun heq i
      simp only [m₀, m₂, Finsupp.add_apply, Finsupp.smul_apply, smul_eq_mul] at hi
      have h1 : k - k = 0 := Nat.sub_self k
      have h3 : k - (k - 2) = 2 := by omega
      rw [h1, h3] at hi
      have : k = (k - 2) + 2 := by omega
      nlinarith
    have h10 : m₁ ≠ m₀ := by
      intro heq
      apply hne
      ext i
      have hi := DFunLike.congr_fun heq i
      simp only [m₀, m₁, Finsupp.add_apply, Finsupp.smul_apply, smul_eq_mul] at hi
      have h1 : k - k = 0 := Nat.sub_self k
      have h2 : k - (k - 1) = 1 := by omega
      rw [h1, h2] at hi
      have : k = (k - 1) + 1 := by omega
      nlinarith
    have h12 : m₁ ≠ m₂ := by
      intro heq
      apply hne
      ext i
      have hi := DFunLike.congr_fun heq i
      simp only [m₁, m₂, Finsupp.add_apply, Finsupp.smul_apply, smul_eq_mul] at hi
      have h2 : k - (k - 1) = 1 := by omega
      have h3 : k - (k - 2) = 2 := by omega
      rw [h2, h3] at hi
      have : k - 1 = (k - 2) + 1 := by omega
      nlinarith
    rcases hsep m₀ hm₀ m₂ hm₂ h02 m₁ hm₁ hle with h | h
    · exact h10 h
    · exact h12 h
  -- Step 2: H₁ := { c | (1, c) ∈ Q } has cardinality ≤ 1
  set H₁ : Finset (Fin n →₀ ℕ) := (Q.filter (fun p => p.1 = 1)).image Prod.snd
  have hH₁_card : H₁.card ≤ 1 := by
    by_contra hgt
    push Not at hgt
    obtain ⟨c₁, hc₁, c₂, hc₂, hcne⟩ := Finset.one_lt_card.mp hgt
    obtain ⟨⟨k₁, c₁'⟩, hk₁, rfl⟩ := Finset.mem_image.mp hc₁
    obtain ⟨⟨k₂, c₂'⟩, hk₂, rfl⟩ := Finset.mem_image.mp hc₂
    rw [Finset.mem_filter] at hk₁ hk₂
    have hk₁1 : k₁ = 1 := hk₁.2
    have hk₂1 : k₂ = 1 := hk₂.2
    have hmemF : ∀ e ∈ ({e₁, e₂} : Finset (Fin n →₀ ℕ)), ∀ c ∈ ({c₁', c₂'} : Finset (Fin n →₀ ℕ)),
        e + c ∈ F := by
      intro e he c hc
      simp only [F, evalMonoPoly, Finset.mem_biUnion, mem_minkowski, Finset.mem_singleton]
      rcases Finset.mem_insert.mp hc with hcc₁ | hc'
      · exact ⟨(k₁, c₁'), hk₁.1, e, by rw [hk₁1]; simpa [iterMinkowski] using he, c₁', rfl,
          by rw [hcc₁]⟩
      · have hcc₂ : c = c₂' := Finset.mem_singleton.mp hc'
        exact ⟨(k₂, c₂'), hk₂.1, e, by rw [hk₂1]; simpa [iterMinkowski] using he, c₂', rfl,
          by rw [hcc₂]⟩
    set m₁₁ := e₁ + c₁'
    set m₁₂ := e₁ + c₂'
    set m₂₁ := e₂ + c₁'
    set m₂₂ := e₂ + c₂'
    have hm₁₁ : m₁₁ ∈ F := hmemF e₁ (by simp) c₁' (by simp)
    have hm₁₂ : m₁₂ ∈ F := hmemF e₁ (by simp) c₂' (by simp)
    have hm₂₁ : m₂₁ ∈ F := hmemF e₂ (by simp) c₁' (by simp)
    have hm₂₂ : m₂₂ ∈ F := hmemF e₂ (by simp) c₂' (by simp)
    have h11_12 : m₁₁ ≠ m₁₂ := fun h => hcne (add_left_cancel h)
    have h11_21 : m₁₁ ≠ m₂₁ := fun h => hne (add_right_cancel h)
    have h22_12 : m₂₂ ≠ m₁₂ := fun h => hne.symm (add_right_cancel h)
    have h22_21 : m₂₂ ≠ m₂₁ := fun h => hcne.symm (add_left_cancel h)
    have hsum : m₁₁ + m₂₂ = m₁₂ + m₂₁ := by simp only [m₁₁, m₁₂, m₂₁, m₂₂]; abel
    by_cases hdiag : m₁₁ = m₂₂
    · have hanti : m₁₂ ≠ m₂₁ := by
        intro hanti
        apply hne
        ext i
        have h1 := DFunLike.congr_fun hdiag i
        have h2 := DFunLike.congr_fun hanti i
        simp only [m₁₁, m₁₂, m₂₁, m₂₂, Finsupp.add_apply] at h1 h2
        omega
      have hle : m₁₁ ≤ m₁₂ + m₂₁ := by rw [← hsum]; exact le_self_add
      rcases hsep m₁₂ hm₁₂ m₂₁ hm₂₁ hanti m₁₁ hm₁₁ hle with h | h
      · exact h11_12 h
      · exact h11_21 h
    · have hle : m₁₂ ≤ m₁₁ + m₂₂ := by rw [hsum]; exact le_self_add
      rcases hsep m₁₁ hm₁₁ m₂₂ hm₂₂ hdiag m₁₂ hm₁₂ hle with h | h
      · exact h11_12 h.symm
      · exact h22_12 h.symm
  -- Step 3: Every element of F \ F₁ lies in H₁.image (e₂ + ·)
  have hdiff_sub : F \ F₁ ⊆ H₁.image (fun c => e₂ + c) := by
    intro m hm
    obtain ⟨hmF, hmnotF₁⟩ := Finset.mem_sdiff.mp hm
    simp only [F, evalMonoPoly, Finset.mem_biUnion, mem_minkowski, Finset.mem_singleton] at hmF
    obtain ⟨⟨k, c⟩, hp, u, hu, z, hzc, hm_eq⟩ := hmF
    dsimp only at hu hzc
    rw [hzc] at hm_eq
    have hk : k ≤ 1 := hdeg (k, c) hp
    interval_cases k
    · exfalso
      apply hmnotF₁
      simp only [F₁, evalMonoPoly, Finset.mem_biUnion, mem_minkowski, Finset.mem_singleton]
      exact ⟨(0, c), hp, u, hu, c, rfl, hm_eq⟩
    · simp only [iterMinkowski, minkowski_zero_right, Finset.mem_insert,
        Finset.mem_singleton] at hu
      rcases hu with hu₁ | hu₂
      · exfalso
        apply hmnotF₁
        simp only [F₁, evalMonoPoly, Finset.mem_biUnion, mem_minkowski, Finset.mem_singleton]
        exact ⟨(1, c), hp, e₁, by simp [iterMinkowski], c, rfl, by rw [← hm_eq, hu₁]⟩
      · exact Finset.mem_image.mpr
          ⟨c, Finset.mem_image.mpr ⟨(1, c), Finset.mem_filter.mpr ⟨hp, rfl⟩, rfl⟩,
            by rw [← hm_eq, hu₂]⟩
  exact le_trans (Finset.card_le_card hdiff_sub) (le_trans Finset.card_image_le hH₁_card)

/-- **Schnorr's Classical Theorem (1976) for Computing Circuits (Nonzero-Constant Case):**
Every `{+, ×}`-circuit with no `0`-const inputs computing a separated polynomial `f`
has at least `|mon(f)| - 1` addition gates. -/
lemma schnorr_computing_lb_noZero {n : ℕ} (C : ArithCircuit n) (hne : C.HasNoZeroConst)
    (hsep : IsPolySeparated C.evalPoly) :
    C.evalPoly.support.card - 1 ≤ C.addGateCount := by
  induction ha : C.addGateCount using Nat.strong_induction_on generalizing C with
  | _ a ih =>
    by_cases ha0 : a = 0
    · subst ha0
      have hno : ∀ g : Fin C.size, g.val < C.size → (C.gates g).op = .mul := by
        intro g _
        cases hop : (C.gates g).op with
        | mul => rfl
        | add =>
          have hmem : g ∈ Finset.univ.filter (fun h : Fin C.size => (C.gates h).op = .add) := by
            simp [hop]
          have hpos : 0 < C.addGateCount := Finset.card_pos.mpr ⟨g, hmem⟩
          omega
      obtain ⟨e, he⟩ := C.evalWire_singleton_support_of_no_add_below hne le_rfl hno C.output hne.2
      change C.evalPoly.support.card - 1 ≤ 0
      rw [ArithCircuit.evalPoly, he]
      simp
    · have hnonempty : (Finset.univ.filter (fun g : Fin C.size => (C.gates g).op = .add)).Nonempty :=
        Finset.card_pos.mp (by unfold ArithCircuit.addGateCount at ha; omega)
      let u₀ : Fin C.size :=
        (Finset.univ.filter (fun g : Fin C.size => (C.gates g).op = .add)).min' hnonempty
      have hu₀_mem := Finset.min'_mem _ hnonempty
      have hu₀_op : (C.gates u₀).op = .add := (Finset.mem_filter.mp hu₀_mem).2
      have hno_below : ∀ g : Fin C.size, g.val < u₀.val → (C.gates g).op = .mul := by
        intro g hg
        cases hop : (C.gates g).op with
        | mul => rfl
        | add =>
          have hmem : g ∈ Finset.univ.filter (fun h : Fin C.size => (C.gates h).op = .add) := by
            simp [hop]
          exact absurd hg (not_lt_of_ge (Finset.min'_le _ g hmem))
      obtain ⟨e₁, he₁⟩ := C.evalWire_singleton_support_of_no_add_below hne (le_of_lt u₀.isLt) hno_below
        (C.gates u₀).lhs (hne.1 u₀).1
      obtain ⟨e₂, he₂⟩ := C.evalWire_singleton_support_of_no_add_below hne (le_of_lt u₀.isLt) hno_below
        (C.gates u₀).rhs (hne.1 u₀).2
      have hu₀_sup : (C.evalGate u₀).support = {e₁, e₂} := by
        rw [C.evalGate_eq u₀, hu₀_op, support_add_nat, he₁, he₂]
        ext x; simp
      let Φ₁ := C.bypassAdd u₀
      have hΦ₁_ne : Φ₁.HasNoZeroConst := C.bypassAdd_hasNoZeroConst hne u₀
      have hΦ₁_cnt : Φ₁.addGateCount = a - 1 := by
        rw [C.bypassAdd_addGateCount u₀ hu₀_op, ha]
      have hbelow_eq : ∀ (g : Fin C.size), g.val < u₀.val → Φ₁.evalGate g = C.evalGate g := by
        intro g hg
        induction hidx : g.val using Nat.strong_induction_on generalizing g with
        | _ k ihk =>
          have hne_g : g ≠ u₀ := fun h => by subst h; exact lt_irrefl _ hg
          have hwire : ∀ (w : ArithWire n g.val),
              Φ₁.evalWire (le_of_lt g.isLt) w = C.evalWire (le_of_lt g.isLt) w := by
            intro w
            cases w with
            | var _ => rfl
            | const _ => rfl
            | gate h =>
              exact ihk h.val (hidx ▸ h.isLt) ⟨h.val, lt_trans h.isLt g.isLt⟩ (lt_trans h.isLt hg) rfl
          rw [Φ₁.evalGate_eq g, C.evalGate_eq g]
          have hgEq : Φ₁.gates g = C.gates g := by simp [Φ₁, ArithCircuit.bypassAdd, hne_g]
          rw [hgEq]
          cases (C.gates g).op <;> simp only [hwire]
      have hwire_below_eq : ∀ (w : ArithWire n u₀.val),
          Φ₁.evalWire (le_of_lt u₀.isLt) w = C.evalWire (le_of_lt u₀.isLt) w := by
        intro w
        cases w with
        | var _ => rfl
        | const _ => rfl
        | gate h => exact hbelow_eq ⟨h.val, lt_trans h.isLt u₀.isLt⟩ h.isLt
      have hΦ₁_u₀ : (Φ₁.evalGate u₀).support = {e₁} := by
        rw [Φ₁.evalGate_eq u₀]
        have hg : Φ₁.gates u₀ = ⟨.mul, (C.gates u₀).lhs, .const 1⟩ := by
          simp [Φ₁, ArithCircuit.bypassAdd]
        rw [hg]
        change (Φ₁.evalWire (le_of_lt u₀.isLt) (C.gates u₀).lhs * MvPolynomial.C 1).support = {e₁}
        rw [map_one, mul_one, hwire_below_eq, he₁]
      set Q := C.evalMonoPolyOut u₀
      have hF_eq : C.evalPoly.support = evalMonoPoly {e₁, e₂} Q := by
        rw [← hu₀_sup]
        exact C.evalPoly_support_eq_evalMonoPoly u₀ C.gates (fun _ _ => rfl)
      have hF₁_eq : Φ₁.evalPoly.support = evalMonoPoly {e₁} Q := by
        rw [← hΦ₁_u₀]
        exact C.evalPoly_support_eq_evalMonoPoly u₀ Φ₁.gates
          (fun g hg => by simp [Φ₁, ArithCircuit.bypassAdd, hg])
      have hF₁_sub : Φ₁.evalPoly.support ⊆ C.evalPoly.support := by
        rw [hF₁_eq, hF_eq]
        exact evalMonoPoly_mono (by intro x hx; simp only [Finset.mem_singleton] at hx; simp [hx]) Q
      have hsep₁ : IsPolySeparated Φ₁.evalPoly := by
        intro p hp q hq hpq r hr hle
        exact hsep p (hF₁_sub hp) q (hF₁_sub hq) hpq r (hF₁_sub hr) hle
      have hih := ih (a - 1) (by omega) Φ₁ hΦ₁_ne hsep₁ hΦ₁_cnt
      have hloss : (C.evalPoly.support \ Φ₁.evalPoly.support).card ≤ 1 := by
        rw [hF_eq, hF₁_eq]
        by_cases heq : e₁ = e₂
        · subst heq
          have : ({e₁, e₁} : Finset (Fin n →₀ ℕ)) = {e₁} := by ext x; simp
          rw [this, Finset.sdiff_self]
          simp
        · apply schnorr_bypass_loss_le_one heq Q
          intro p hp q hq hpq r hr hle
          exact hsep p (hF_eq ▸ hp) q (hF_eq ▸ hq) hpq r (hF_eq ▸ hr) hle
      have hcard_le : C.evalPoly.support.card ≤
          Φ₁.evalPoly.support.card + (C.evalPoly.support \ Φ₁.evalPoly.support).card := by
        have hsub : C.evalPoly.support ⊆ Φ₁.evalPoly.support ∪ (C.evalPoly.support \ Φ₁.evalPoly.support) := by
          intro x hx
          by_cases hx₁ : x ∈ Φ₁.evalPoly.support
          · exact Finset.mem_union_left _ hx₁
          · exact Finset.mem_union_right _ (Finset.mem_sdiff.mpr ⟨hx, hx₁⟩)
        exact le_trans (Finset.card_le_card hsub) (Finset.card_union_le _ _)
      omega

/-- **Schnorr's Classical Theorem (1976) for Monotone Computing Circuits:**
For every separated polynomial `f ∈ ℕ[x_0, ..., x_{n-1}]` and every `{+, ×}`-circuit `C`
(even with arbitrary `ℕ` constant inputs) computing `f` over `ℕ^n`,
`C` has at least `|mon(f)| - 1` addition gates (and total gates). -/
theorem schnorr_computing_lb {n : ℕ} (f : MvPolynomial (Fin n) ℕ) (hsep : IsPolySeparated f)
    (C : ArithCircuit n) (hC : ComputesPoly C f) :
    f.support.card - 1 ≤ C.addGateCount ∧ f.support.card - 1 ≤ C.size := by
  have heq : C.evalPoly = f := (computesPoly_iff_eq C f).mp hC
  have hadd : f.support.card - 1 ≤ C.addGateCount := by
    by_cases hf0 : f = 0
    · subst hf0; simp
    · have hCne : C.evalPoly ≠ 0 := heq ▸ hf0
      have hprune_eq : C.pruneZero.evalPoly = f := by rw [C.pruneZero_evalPoly hCne, heq]
      have h1 := schnorr_computing_lb_noZero C.pruneZero (C.pruneZero_hasNoZeroConst hCne)
        (hprune_eq ▸ hsep)
      rw [hprune_eq] at h1
      exact le_trans h1 C.pruneZero_addGateCount_le
  exact ⟨hadd, le_trans hadd C.addGateCount_le_size⟩

/-! ## Section 5: Proof of Theorem B — Lifting Cover-Free Families & Exponential Separation -/

/-- Exponent vector of `m_S(x) = (∏_{i ∈ S} x_i^3)(∏_{j ∉ S} x_j)`. -/
noncomputable def liftExp {n : ℕ} (S : Finset (Fin n)) : Fin n →₀ ℕ :=
  Finsupp.equivFunOnFinite.symm (fun i => if i ∈ S then 3 else 1)

lemma liftExp_apply {n : ℕ} (S : Finset (Fin n)) (i : Fin n) :
    liftExp S i = if i ∈ S then 3 else 1 := rfl

lemma liftExp_injective {n : ℕ} : Function.Injective (@liftExp n) := by
  intro S₁ S₂ h
  ext i
  have hi := DFunLike.congr_fun h i
  simp only [liftExp_apply] at hi
  by_cases h1 : i ∈ S₁ <;> by_cases h2 : i ∈ S₂ <;> simp [h1, h2] at hi ⊢

/-- Proposition 1 lifted polynomial `f_A(x) = ∑_{S ∈ A} (∏_{i ∈ S} x_i^3)(∏_{j ∉ S} x_j)`. -/
noncomputable def liftPoly {n : ℕ} (A : SetFamily n) : MvPolynomial (Fin n) ℕ :=
  ∑ S ∈ A, MvPolynomial.monomial (liftExp S) 1

/-- Each lifted monomial equals `(∏_{i ∈ S} X i ^ 3) * (∏_{j ∈ univ \ S} X j)`. -/
lemma monomial_liftExp_eq_prod {n : ℕ} (S : Finset (Fin n)) :
    MvPolynomial.monomial (liftExp S) (1 : ℕ) =
      (∏ i ∈ S, MvPolynomial.X i ^ 3) * (∏ j ∈ Finset.univ \ S, MvPolynomial.X j) := by
  rw [MvPolynomial.monomial_eq, map_one, one_mul, Finsupp.prod]
  have hsup : (liftExp S).support = Finset.univ := by
    ext i
    simp only [Finsupp.mem_support_iff, Finset.mem_univ, iff_true, liftExp_apply]
    split_ifs <;> decide
  rw [hsup]
  have hdisj : Disjoint S (Finset.univ \ S) := Finset.disjoint_sdiff
  have hunion : S ∪ (Finset.univ \ S) = Finset.univ := Finset.union_sdiff_of_subset (Finset.subset_univ S)
  conv_lhs => rw [← hunion, Finset.prod_union hdisj]
  congr 1
  · apply Finset.prod_congr rfl
    intro i hi; simp [liftExp_apply, hi]
  · apply Finset.prod_congr rfl
    intro j hj
    have hj' : j ∉ S := (Finset.mem_sdiff.mp hj).2
    simp [liftExp_apply, hj']

lemma liftPoly_eq_prod {n : ℕ} (A : SetFamily n) :
    liftPoly A =
      ∑ S ∈ A, (∏ i ∈ S, MvPolynomial.X i ^ 3) * (∏ j ∈ Finset.univ \ S, MvPolynomial.X j) := by
  unfold liftPoly
  apply Finset.sum_congr rfl
  intro S _
  exact monomial_liftExp_eq_prod S

lemma liftPoly_support {n : ℕ} (A : SetFamily n) :
    (liftPoly A).support = A.image liftExp := by
  ext e
  unfold liftPoly
  rw [MvPolynomial.mem_support_iff, MvPolynomial.coeff_sum]
  simp only [MvPolynomial.coeff_monomial, Finset.mem_image]
  constructor
  · intro hne
    obtain ⟨S, hS, hS'⟩ := Finset.exists_ne_zero_of_sum_ne_zero hne
    by_cases hEq : liftExp S = e
    · exact ⟨S, hS, hEq⟩
    · simp [hEq] at hS'
  · rintro ⟨S, hS, rfl⟩
    have hsum : (∑ S' ∈ A, if liftExp S' = liftExp S then (1 : ℕ) else 0) = 1 := by
      rw [Finset.sum_eq_single S]
      · simp
      · intro S' _ hne
        rw [ite_eq_right (fun h => hne (liftExp_injective h))]
      · intro hnot; exact absurd hS hnot
    omega

lemma liftPoly_card_support {n : ℕ} (A : SetFamily n) :
    (liftPoly A).support.card = A.card := by
  rw [liftPoly_support, Finset.card_image_of_injective _ liftExp_injective]

lemma liftPoly_isPolySeparated {n : ℕ} {A : SetFamily n} (hA : IsFamilySeparated A) :
    IsPolySeparated (liftPoly A) := by
  intro p hp q hq hpq r hr hle
  rw [liftPoly_support] at hp hq hr
  obtain ⟨S₁, hS₁, rfl⟩ := Finset.mem_image.mp hp
  obtain ⟨S₂, hS₂, rfl⟩ := Finset.mem_image.mp hq
  obtain ⟨S₃, hS₃, rfl⟩ := Finset.mem_image.mp hr
  have hS₁₂ : S₁ ≠ S₂ := fun h => hpq (congrArg liftExp h)
  have hsub : S₃ ⊆ S₁ ∪ S₂ := by
    intro k hk
    by_contra hk12
    rw [Finset.mem_union] at hk12
    push Not at hk12
    have hk_le := hle k
    simp only [Finsupp.add_apply, liftExp_apply, hk, hk12.1, hk12.2, ↓reduceIte] at hk_le
    omega
  rcases hA S₁ hS₁ S₂ hS₂ hS₁₂ S₃ hS₃ hsub with rfl | rfl
  · exact Or.inl rfl
  · exact Or.inr rfl

lemma liftPoly_isHomogeneous {n k : ℕ} {A : SetFamily n} (hunif : ∀ S ∈ A, S.card = k) :
    (liftPoly A).IsHomogeneous (n + 2 * k) := by
  intro e he
  have hmem : e ∈ (liftPoly A).support := MvPolynomial.mem_support_iff.mpr he
  rw [liftPoly_support] at hmem
  obtain ⟨S, hS, rfl⟩ := Finset.mem_image.mp hmem
  rw [Finsupp.weight_apply, Finsupp.sum_fintype _ _ (fun _ => by simp)]
  have hsplit :
      (∑ i : Fin n, liftExp S i * 1) =
        (∑ i ∈ S, (3 : ℕ)) + (∑ j ∈ Finset.univ \ S, (1 : ℕ)) := by
    have hdisj : Disjoint S (Finset.univ \ S) := Finset.disjoint_sdiff
    have hunion : S ∪ (Finset.univ \ S) = Finset.univ :=
      Finset.union_sdiff_of_subset (Finset.subset_univ S)
    conv_lhs => rw [← hunion, Finset.sum_union hdisj]
    congr 1
    · apply Finset.sum_congr rfl; intro i hi; simp [liftExp_apply, hi]
    · apply Finset.sum_congr rfl
      intro j hj; simp [liftExp_apply, (Finset.mem_sdiff.mp hj).2]
  simp only [Pi.one_apply, smul_eq_mul, mul_one] at hsplit ⊢
  rw [hsplit, Finset.sum_const, Finset.sum_const, smul_eq_mul, smul_eq_mul, mul_one,
    Finset.card_sdiff, Finset.inter_univ, Finset.card_univ, Fintype.card_fin]
  have hSk : S.card = k := hunif S hS
  have hkle : k ≤ n := hSk ▸ (by simpa using Finset.card_le_univ S)
  rw [hSk]
  omega

lemma liftPoly_eval_bool {n : ℕ} (A : SetFamily n) (a : Fin n → Bool) :
    MvPolynomial.eval (fun i => if a i then (1 : ℕ) else 0) (liftPoly A) =
      A.card * ∏ i : Fin n, (if a i then (1 : ℕ) else 0) := by
  rw [liftPoly_eq_prod, map_sum]
  have hterm : ∀ S ∈ A,
      MvPolynomial.eval (fun i => if a i then (1 : ℕ) else 0)
        ((∏ i ∈ S, MvPolynomial.X i ^ 3) * (∏ j ∈ Finset.univ \ S, MvPolynomial.X j)) =
      ∏ i : Fin n, (if a i then (1 : ℕ) else 0) := by
    intro S _
    rw [map_mul, map_prod, map_prod]
    have hdisj : Disjoint S (Finset.univ \ S) := Finset.disjoint_sdiff
    have hunion : S ∪ (Finset.univ \ S) = Finset.univ :=
      Finset.union_sdiff_of_subset (Finset.subset_univ S)
    conv_rhs => rw [← hunion, Finset.prod_union hdisj]
    congr 1
    · apply Finset.prod_congr rfl
      intro i _
      simp only [map_pow, MvPolynomial.eval_X]
      cases a i <;> simp
    · apply Finset.prod_congr rfl
      intro j _
      simp
  rw [Finset.sum_congr rfl hterm, Finset.sum_const, smul_eq_mul]

/-! ### Binary Hamming Weight and Constant-Free Double-and-Add Circuit Construction -/

/-- Binary Hamming weight `wt(M)` (number of `1`-bits in binary representation of `M`). -/
def natPopcount : ℕ → ℕ
  | 0 => 0
  | m + 1 => (m + 1) % 2 + natPopcount ((m + 1) / 2)

lemma natPopcount_zero : natPopcount 0 = 0 := by rw [natPopcount]

lemma natPopcount_eq (m : ℕ) (hm : 1 ≤ m) :
    natPopcount m = m % 2 + natPopcount (m / 2) := by
  cases m with
  | zero => omega
  | succ k => rw [natPopcount]

lemma natPopcount_pos (m : ℕ) (hm : 1 ≤ m) : 1 ≤ natPopcount m := by
  induction m using Nat.strong_induction_on with
  | _ k ih =>
    rw [natPopcount_eq k hm]
    by_cases hk : k = 1
    · subst hk; simp [natPopcount_zero]
    · have hhalf : 1 ≤ k / 2 := by omega
      have := ih (k / 2) (Nat.div_lt_self (by omega) (by omega)) hhalf
      omega

lemma natPopcount_le_log_add_one (m : ℕ) (hm : 1 ≤ m) :
    natPopcount m ≤ Nat.log 2 m + 1 := by
  induction m using Nat.strong_induction_on with
  | _ k ih =>
    by_cases hk : k = 1
    · subst hk; rw [natPopcount_eq 1 le_rfl]; simp [natPopcount_zero]
    · have hge2 : 2 ≤ k := by omega
      have hhalf : 1 ≤ k / 2 := by omega
      have hlt : k / 2 < k := Nat.div_lt_self (by omega) (by omega)
      have hih := ih (k / 2) hlt hhalf
      rw [natPopcount_eq k hm, Nat.log_of_one_lt_of_le (by omega : 1 < 2) hge2]
      have hmod : k % 2 ≤ 1 := by omega
      omega

/-- Lift a wire to a larger gate index bound `m ≤ m'`. -/
def ArithWire.lift {n m m' : ℕ} (h : m ≤ m') : ArithWire n m → ArithWire n m'
  | .var i => .var i
  | .const c => .const c
  | .gate g => .gate ⟨g.val, lt_of_lt_of_le g.isLt h⟩

lemma ArithWire.lift_rfl {n m : ℕ} (w : ArithWire n m) : w.lift le_rfl = w := by
  cases w <;> rfl

lemma ArithWire.lift_isConstFree {n m m' : ℕ} (h : m ≤ m') {w : ArithWire n m}
    (hw : w.IsConstFree) : (w.lift h).IsConstFree := by
  cases w with
  | var _ => trivial
  | const _ => exact hw
  | gate _ => trivial

/-- Append a single fanin-2 gate at the top of `C` and set it as the new output. -/
def ArithCircuit.appendGate {n : ℕ} (C : ArithCircuit n) (op : ArithOp)
    (l r : ArithWire n C.size) : ArithCircuit n where
  size := C.size + 1
  gates := fun g =>
    if h : g.val < C.size then
      C.gates ⟨g.val, h⟩
    else
      ⟨op, l.lift (by omega), r.lift (by omega)⟩
  output := .gate ⟨C.size, Nat.lt_succ_self C.size⟩

lemma ArithCircuit.appendGate_isConstFree {n : ℕ} (C : ArithCircuit n) (op : ArithOp)
    (l r : ArithWire n C.size) (hC : C.IsConstFree) (hl : l.IsConstFree) (hr : r.IsConstFree) :
    (C.appendGate op l r).IsConstFree := by
  constructor
  · intro g
    unfold appendGate; dsimp only
    split_ifs with h
    · exact hC.1 ⟨g.val, h⟩
    · exact ⟨ArithWire.lift_isConstFree (by omega) hl, ArithWire.lift_isConstFree (by omega) hr⟩
  · trivial

lemma ArithCircuit.appendGate_evalGate_lt {n : ℕ} (C : ArithCircuit n) (op : ArithOp)
    (l r : ArithWire n C.size) :
    ∀ g : Fin C.size, (C.appendGate op l r).evalGate ⟨g.val, Nat.lt_succ_of_lt g.isLt⟩ = C.evalGate g := by
  have aux : ∀ (k : ℕ) (hk : k < C.size),
      (C.appendGate op l r).evalGate ⟨k, Nat.lt_succ_of_lt hk⟩ = C.evalGate ⟨k, hk⟩ := by
    intro k
    induction k using Nat.strong_induction_on with
    | _ k ih =>
      intro hk
      have hwire : ∀ (w : ArithWire n k),
          (C.appendGate op l r).evalWire (le_of_lt (Nat.lt_succ_of_lt hk)) w =
          C.evalWire (le_of_lt hk) w := by
        intro w
        cases w with
        | var _ => rfl
        | const _ => rfl
        | gate h => exact ih h.val h.isLt (lt_trans h.isLt hk)
      rw [(C.appendGate op l r).evalGate_eq ⟨k, Nat.lt_succ_of_lt hk⟩, C.evalGate_eq ⟨k, hk⟩]
      have hgEq : (C.appendGate op l r).gates ⟨k, Nat.lt_succ_of_lt hk⟩ = C.gates ⟨k, hk⟩ := by
        simp [appendGate, hk]
      rw [hgEq]
      cases (C.gates ⟨k, hk⟩).op <;> simp only [hwire]
  intro g
  exact aux g.val g.isLt

lemma ArithCircuit.appendGate_evalWire {n m : ℕ} (C : ArithCircuit n) (op : ArithOp)
    (l r : ArithWire n C.size) (hm : m ≤ C.size) (w : ArithWire n m) :
    (C.appendGate op l r).evalWire (le_trans hm (Nat.le_succ C.size)) w = C.evalWire hm w := by
  cases w with
  | var _ => rfl
  | const _ => rfl
  | gate h => exact C.appendGate_evalGate_lt op l r ⟨h.val, lt_of_lt_of_le h.isLt hm⟩

lemma ArithCircuit.appendGate_evalWire_lift {n m : ℕ} (C : ArithCircuit n) (op : ArithOp)
    (l r : ArithWire n C.size) (hm : m ≤ C.size) (w : ArithWire n m) :
    (C.appendGate op l r).evalWire le_rfl (w.lift (le_trans hm (Nat.le_succ C.size))) =
      C.evalWire hm w := by
  cases w with
  | var _ => rfl
  | const _ => rfl
  | gate h => exact C.appendGate_evalGate_lt op l r ⟨h.val, lt_of_lt_of_le h.isLt hm⟩

lemma ArithCircuit.appendGate_evalPoly {n : ℕ} (C : ArithCircuit n) (op : ArithOp)
    (l r : ArithWire n C.size) :
    (C.appendGate op l r).evalPoly =
      match op with
      | .add => C.evalWire le_rfl l + C.evalWire le_rfl r
      | .mul => C.evalWire le_rfl l * C.evalWire le_rfl r := by
  unfold evalPoly
  change (C.appendGate op l r).evalGate ⟨C.size, Nat.lt_succ_self C.size⟩ = _
  rw [(C.appendGate op l r).evalGate_eq ⟨C.size, Nat.lt_succ_self C.size⟩]
  have hgEq : (C.appendGate op l r).gates ⟨C.size, Nat.lt_succ_self C.size⟩ = ⟨op, l, r⟩ := by
    simp [appendGate, ArithWire.lift_rfl]
  rw [hgEq]
  cases op with
  | add => simp only [C.appendGate_evalWire .add l r le_rfl]
  | mul => simp only [C.appendGate_evalWire .mul l r le_rfl]

lemma ArithCircuit.evalWire_lift_eq {n m m' : ℕ} (C : ArithCircuit n) (h₁ : m ≤ m')
    (h₂ : m' ≤ C.size) (w : ArithWire n m) :
    C.evalWire h₂ (w.lift h₁) = C.evalWire (le_trans h₁ h₂) w := by
  cases w <;> rfl

lemma ArithCircuit.appendGate_addGateCount {n : ℕ} (C : ArithCircuit n) (op : ArithOp)
    (l r : ArithWire n C.size) :
    (C.appendGate op l r).addGateCount = C.addGateCount + if op = .add then 1 else 0 := by
  unfold addGateCount
  change (Finset.univ.filter (fun g : Fin (C.size + 1) =>
      ((C.appendGate op l r).gates g).op = .add)).card = _
  rw [Finset.card_filter, Finset.card_filter, Fin.sum_univ_castSucc]
  congr 1
  · apply Finset.sum_congr rfl
    intro g _
    simp [appendGate]
  · simp [appendGate]

lemma ArithCircuit.appendGate_mulGateCount {n : ℕ} (C : ArithCircuit n) (op : ArithOp)
    (l r : ArithWire n C.size) :
    (C.appendGate op l r).mulGateCount = C.mulGateCount + if op = .mul then 1 else 0 := by
  have h1 := (C.appendGate op l r).addGateCount_add_mulGateCount
  have h2 := C.addGateCount_add_mulGateCount
  have h3 := C.appendGate_addGateCount op l r
  change (C.appendGate op l r).addGateCount + (C.appendGate op l r).mulGateCount = C.size + 1 at h1
  cases op <;> simp at h3 ⊢ <;> omega

/-- Constant-free circuit computing `∏_{i < k} x_i` (for `1 ≤ k ≤ n`) using `k - 1`
multiplication gates and `0` addition gates. -/
def prodPrefixCircuit (n : ℕ) : (k : ℕ) → 1 ≤ k → k ≤ n → ArithCircuit n
  | 0, hk, _ => absurd hk (by omega)
  | 1, _, hkn =>
    { size := 0
      gates := fun g => Fin.elim0 g
      output := .var ⟨0, by omega⟩ }
  | k + 2, _, hkn =>
    let C := prodPrefixCircuit n (k + 1) (by omega) (by omega)
    C.appendGate .mul C.output (.var ⟨k + 1, by omega⟩)

lemma prodPrefixCircuit_props (n : ℕ) :
    ∀ (k : ℕ) (hk : 1 ≤ k) (hkn : k ≤ n),
      let C := prodPrefixCircuit n k hk hkn
      C.IsConstFree ∧
      C.mulGateCount = k - 1 ∧
      C.addGateCount = 0 ∧
      C.evalPoly = ∏ i : Fin k, MvPolynomial.X ⟨i.val, lt_of_lt_of_le i.isLt hkn⟩ := by
  intro k
  induction k with
  | zero => intro hk; omega
  | succ k ih =>
    intro hk hkn
    cases k with
    | zero =>
      refine ⟨⟨fun g => Fin.elim0 g, trivial⟩, rfl, rfl, ?_⟩
      simp [prodPrefixCircuit, ArithCircuit.evalPoly, ArithCircuit.evalWire]
    | succ k' =>
      obtain ⟨hcf, hmul, hadd, hev⟩ := ih (by omega) (by omega)
      set C := prodPrefixCircuit n (k' + 1) (by omega) (by omega)
      refine ⟨C.appendGate_isConstFree .mul C.output (.var ⟨k' + 1, by omega⟩) hcf hcf.2 trivial, ?_, ?_, ?_⟩
      · change (C.appendGate .mul C.output (.var ⟨k' + 1, by omega⟩)).mulGateCount = k' + 1 + 1 - 1
        rw [C.appendGate_mulGateCount, hmul]; simp
      · change (C.appendGate .mul C.output (.var ⟨k' + 1, by omega⟩)).addGateCount = 0
        rw [C.appendGate_addGateCount, hadd]; simp
      · change (C.appendGate .mul C.output (.var ⟨k' + 1, by omega⟩)).evalPoly = _
        rw [C.appendGate_evalPoly]
        change C.evalPoly * MvPolynomial.X ⟨k' + 1, by omega⟩ = _
        conv_rhs => rw [Fin.prod_univ_castSucc]
        rw [hev]
        rfl

/-- Constant-free circuit computing `∏_{i : Fin n} x_i` (`1 ≤ n`) in `n - 1` multiplications
and `0` additions. -/
def prodAllVarsCircuit (n : ℕ) (hn : 1 ≤ n) : ArithCircuit n :=
  prodPrefixCircuit n n hn le_rfl

lemma prodAllVarsCircuit_props (n : ℕ) (hn : 1 ≤ n) :
    let C := prodAllVarsCircuit n hn
    C.IsConstFree ∧ C.mulGateCount = n - 1 ∧ C.addGateCount = 0 ∧
    C.evalPoly = ∏ i : Fin n, MvPolynomial.X i :=
  prodPrefixCircuit_props n n hn le_rfl

/-- Recursive binary double-and-add circuit multiplying the output of `C` by `M ≥ 1`, using
exactly `⌊log_2 M⌋ + wt(M) - 1` addition gates and `0` new multiplication gates. -/
lemma exists_scale_circuit {n : ℕ} (C : ArithCircuit n) (hcf : C.IsConstFree) :
    ∀ M : ℕ, 1 ≤ M →
      ∃ C' : ArithCircuit n,
        C'.IsConstFree ∧
        C.size ≤ C'.size ∧
        (∀ hle : C.size ≤ C'.size, C'.evalWire le_rfl (C.output.lift hle) = C.evalPoly) ∧
        C'.mulGateCount = C.mulGateCount ∧
        C'.addGateCount = C.addGateCount + Nat.log 2 M + natPopcount M - 1 ∧
        C'.evalPoly = (M : MvPolynomial (Fin n) ℕ) * C.evalPoly := by
  intro M
  induction M using Nat.strong_induction_on with
  | _ k ih =>
    intro hk
    by_cases hk1 : k = 1
    · subst hk1
      refine ⟨C, hcf, le_rfl, ?_, rfl, ?_, by simp⟩
      · intro _; unfold ArithCircuit.evalPoly; cases hw : C.output <;> rfl
      · rw [natPopcount_eq 1 le_rfl]; simp [natPopcount_zero]
    · have hge2 : 2 ≤ k := by omega
      have hhalf : 1 ≤ k / 2 := by omega
      have hlt : k / 2 < k := Nat.div_lt_self (by omega) (by omega)
      obtain ⟨C₁, hcf₁, hsz₁, hbase₁, hmul₁, hadd₁, hev₁⟩ := ih (k / 2) hlt hhalf
      -- Double C₁.output
      let C₂ := C₁.appendGate .add C₁.output C₁.output
      have hcf₂ : C₂.IsConstFree := C₁.appendGate_isConstFree .add _ _ hcf₁ hcf₁.2 hcf₁.2
      have hsz₂ : C.size ≤ C₂.size := le_trans hsz₁ (Nat.le_succ C₁.size)
      have hbase₂ : ∀ hle : C.size ≤ C₂.size, C₂.evalWire le_rfl (C.output.lift hle) = C.evalPoly := by
        intro hle
        rw [C₂.evalWire_lift_eq hle le_rfl C.output]
        change (C₁.appendGate .add C₁.output C₁.output).evalWire
          (le_trans hsz₁ (Nat.le_succ C₁.size)) C.output = C.evalPoly
        rw [C₁.appendGate_evalWire .add C₁.output C₁.output hsz₁ C.output,
          ← C₁.evalWire_lift_eq hsz₁ le_rfl C.output, hbase₁ hsz₁]
      have hmul₂ : C₂.mulGateCount = C.mulGateCount := by
        rw [C₁.appendGate_mulGateCount, hmul₁]; simp
      have hadd₂ : C₂.addGateCount = C₁.addGateCount + 1 := by
        rw [C₁.appendGate_addGateCount]; simp
      have hev₂ : C₂.evalPoly = (2 * (k / 2) : ℕ) * C.evalPoly := by
        rw [C₁.appendGate_evalPoly]
        change C₁.evalPoly + C₁.evalPoly = _
        rw [hev₁]
        push_cast
        ring
      have hlog : Nat.log 2 k = Nat.log 2 (k / 2) + 1 :=
        Nat.log_of_one_lt_of_le (by omega : 1 < 2) hge2
      have hpop : natPopcount k = k % 2 + natPopcount (k / 2) := natPopcount_eq k hk
      have hpop_pos : 1 ≤ natPopcount (k / 2) := natPopcount_pos (k / 2) hhalf
      by_cases heven : k % 2 = 0
      · refine ⟨C₂, hcf₂, hsz₂, hbase₂, hmul₂, ?_, ?_⟩
        · rw [hadd₂, hadd₁, hlog, hpop, heven]; omega
        · rw [hev₂]; congr 1; exact_mod_cast (by omega : 2 * (k / 2) = k)
      · have hmod1 : k % 2 = 1 := by omega
        let C₃ := C₂.appendGate .add C₂.output (C.output.lift hsz₂)
        have hcf₃ : C₃.IsConstFree :=
          C₂.appendGate_isConstFree .add _ _ hcf₂ hcf₂.2 (ArithWire.lift_isConstFree hsz₂ hcf.2)
        have hsz₃ : C.size ≤ C₃.size := le_trans hsz₂ (Nat.le_succ C₂.size)
        have hbase₃ : ∀ hle : C.size ≤ C₃.size, C₃.evalWire le_rfl (C.output.lift hle) = C.evalPoly := by
          intro hle
          rw [C₃.evalWire_lift_eq hle le_rfl C.output]
          change (C₂.appendGate .add C₂.output (C.output.lift hsz₂)).evalWire
            (le_trans hsz₂ (Nat.le_succ C₂.size)) C.output = C.evalPoly
          rw [C₂.appendGate_evalWire .add C₂.output (C.output.lift hsz₂) hsz₂ C.output,
            ← C₂.evalWire_lift_eq hsz₂ le_rfl C.output, hbase₂ hsz₂]
        have hmul₃ : C₃.mulGateCount = C.mulGateCount := by
          rw [C₂.appendGate_mulGateCount, hmul₂]; simp
        have hadd₃ : C₃.addGateCount = C.addGateCount + Nat.log 2 k + natPopcount k - 1 := by
          rw [C₂.appendGate_addGateCount, hadd₂, hadd₁, hlog, hpop, hmod1]
          simp; omega
        have hev₃ : C₃.evalPoly = (k : MvPolynomial (Fin n) ℕ) * C.evalPoly := by
          rw [C₂.appendGate_evalPoly]
          change C₂.evalPoly + C₂.evalWire le_rfl (C.output.lift hsz₂) = _
          rw [hev₂, hbase₂ hsz₂]
          have hk_eq : (k : MvPolynomial (Fin n) ℕ) = (2 * (k / 2) : ℕ) + 1 := by
            exact_mod_cast (by omega : k = 2 * (k / 2) + 1)
          rw [hk_eq]; ring
        exact ⟨C₃, hcf₃, hsz₃, hbase₃, hmul₃, hadd₃, hev₃⟩

/-- **Proposition 1 (`PROOF.md` §3):** Lifting any nonempty separated (`2`-cover-free) family
`A ⊆ 2^[n]` (`n ≥ 1`) to `f_A` yields a separated polynomial with `|mon(f_A)| = |A|`,
homogeneous of degree `n + 2k` when `A` is `k`-uniform, computing lower bound `≥ |A| - 1`,
and a constant-free counting circuit of size `(n - 1) + ⌊log_2 |A|⌋ + wt(|A|) - 1 ≤ n - 1 + 2⌊log_2 |A|⌋`. -/
theorem proposition1_lift_cover_free {n : ℕ} (hn : 1 ≤ n) {A : SetFamily n}
    (hne : A.Nonempty) (hsep : IsFamilySeparated A) :
    (liftPoly A).support.card = A.card ∧
    IsPolySeparated (liftPoly A) ∧
    (∀ k : ℕ, (∀ S ∈ A, S.card = k) → (liftPoly A).IsHomogeneous (n + 2 * k)) ∧
    (∀ C : ArithCircuit n, ComputesPoly C (liftPoly A) →
      A.card - 1 ≤ C.addGateCount ∧ A.card - 1 ≤ C.size) ∧
    (∃ C : ArithCircuit n,
      C.IsConstFree ∧
      CountsPoly C (liftPoly A) ∧
      C.mulGateCount = n - 1 ∧
      C.addGateCount = Nat.log 2 A.card + natPopcount A.card - 1 ∧
      C.size = (n - 1) + Nat.log 2 A.card + natPopcount A.card - 1 ∧
      C.size ≤ n - 1 + 2 * Nat.log 2 A.card) := by
  have hcard := liftPoly_card_support A
  have hsepP := liftPoly_isPolySeparated hsep
  have hpos : 1 ≤ A.card := Finset.one_le_card.mpr hne
  refine ⟨hcard, hsepP, fun k hk => liftPoly_isHomogeneous hk, ?_, ?_⟩
  · intro C hC
    rw [← hcard]
    exact schnorr_computing_lb (liftPoly A) hsepP C hC
  · obtain ⟨hcf₀, hmul₀, hadd₀, hev₀⟩ := prodAllVarsCircuit_props n hn
    obtain ⟨C, hcf, _, _, hmul, hadd, hev⟩ :=
      exists_scale_circuit (prodAllVarsCircuit n hn) hcf₀ A.card hpos
    have hadd' : C.addGateCount = Nat.log 2 A.card + natPopcount A.card - 1 := by
      rw [hadd, hadd₀, zero_add]
    have hmul' : C.mulGateCount = n - 1 := by rw [hmul, hmul₀]
    have hsz : C.size = (n - 1) + Nat.log 2 A.card + natPopcount A.card - 1 := by
      have htot := C.addGateCount_add_mulGateCount
      have hpp := natPopcount_pos A.card hpos
      omega
    have hsz_le : C.size ≤ n - 1 + 2 * Nat.log 2 A.card := by
      have hpp := natPopcount_le_log_add_one A.card hpos
      omega
    have hcounts : CountsPoly C (liftPoly A) := by
      intro a
      rw [hev, hev₀, map_mul, map_natCast, map_prod, liftPoly_eval_bool]
      simp
    exact ⟨C, hcf, hcounts, hmul', hadd', hsz, hsz_le⟩

/-! ### Corollary B1: Explicit Counterexample at `n = 13` via Steiner Triple System `S(2, 3, 13)` -/

/-- General helper: a `3`-uniform family with pairwise intersection `≤ 1` is separated. -/
lemma isFamilySeparated_of_three_uniform_inter_le_one {n : ℕ} {A : SetFamily n}
    (hunif : ∀ S ∈ A, S.card = 3)
    (hinter : ∀ S₁ ∈ A, ∀ S₂ ∈ A, S₁ ≠ S₂ → (S₁ ∩ S₂).card ≤ 1) :
    IsFamilySeparated A := by
  intro X hX Y hY hXY Z hZ hsub
  by_contra hcontra
  push Not at hcontra
  have hZeq : Z = (Z ∩ X) ∪ (Z ∩ Y) := by
    rw [← Finset.inter_union_distrib_left]
    exact (Finset.inter_eq_left.mpr hsub).symm
  have h1 : (Z ∩ X).card ≤ 1 := hinter Z hZ X hX hcontra.1
  have h2 : (Z ∩ Y).card ≤ 1 := hinter Z hZ Y hY hcontra.2
  have h3 : Z.card = 3 := hunif Z hZ
  have h4 : Z.card ≤ (Z ∩ X).card + (Z ∩ Y).card := by
    conv_lhs => rw [hZeq]
    exact Finset.card_union_le (Z ∩ X) (Z ∩ Y)
  omega

/-- The cyclic `2-(13, 3, 1)` Steiner triple system `S(2, 3, 13)` on `Fin 13`. -/
def sts13 : SetFamily 13 :=
  ((Finset.univ : Finset (Fin 13)).image (fun i => ({i, i + 1, i + 4} : Finset (Fin 13)))) ∪
  ((Finset.univ : Finset (Fin 13)).image (fun i => ({i, i + 2, i + 7} : Finset (Fin 13))))

/-- Indexed list of the 26 blocks of `S(2, 3, 13)`. -/
def sts13Triple (k : Fin 26) : Finset (Fin 13) :=
  if h : k.val < 13 then
    let i : Fin 13 := ⟨k.val, h⟩
    {i, i + 1, i + 4}
  else
    let i : Fin 13 := ⟨k.val - 13, by omega⟩
    {i, i + 2, i + 7}

/-- Explicit inverse map recovering the unique block index `k : Fin 26` containing distinct
`a, b ∈ Fin 13`, from the difference partition `{±1, ±3, ±4} ⊔ {±2, ±5, ±6} = (Fin 13) \ {0}`. -/
def sts13Owner (a b : Fin 13) : Fin 26 :=
  let d := b - a
  if d = 1 ∨ d = 4 then ⟨a.val, by omega⟩
  else if d = 12 ∨ d = 9 then ⟨b.val, by omega⟩
  else if d = 3 then ⟨(a - 1).val, by omega⟩
  else if d = 10 then ⟨(b - 1).val, by omega⟩
  else if d = 2 ∨ d = 7 then ⟨13 + a.val, by omega⟩
  else if d = 11 ∨ d = 6 then ⟨13 + b.val, by omega⟩
  else if d = 5 then ⟨13 + (a - 2).val, by omega⟩
  else ⟨13 + (b - 2).val, by omega⟩

lemma sts13_eq_image : sts13 = (Finset.univ : Finset (Fin 26)).image sts13Triple := by
  ext S
  simp only [sts13, Finset.mem_union, Finset.mem_image, Finset.mem_univ, true_and]
  constructor
  · rintro (⟨i, rfl⟩ | ⟨i, rfl⟩)
    · refine ⟨⟨i.val, by omega⟩, ?_⟩
      simp [sts13Triple, i.isLt]
    · refine ⟨⟨13 + i.val, by omega⟩, ?_⟩
      have hnot : ¬ (13 + i.val < 13) := by omega
      simp [sts13Triple, hnot]
  · rintro ⟨k, rfl⟩
    unfold sts13Triple
    split_ifs with h
    · left; exact ⟨⟨k.val, h⟩, rfl⟩
    · right; exact ⟨⟨k.val - 13, by omega⟩, rfl⟩

lemma sts13Triple_card (k : Fin 26) : (sts13Triple k).card = 3 := by
  have h1 : ∀ i : Fin 13, ({i, i + 1, i + 4} : Finset (Fin 13)).card = 3 := by decide
  have h2 : ∀ i : Fin 13, ({i, i + 2, i + 7} : Finset (Fin 13)).card = 3 := by decide
  unfold sts13Triple
  split_ifs with h
  · exact h1 ⟨k.val, h⟩
  · exact h2 ⟨k.val - 13, by omega⟩

lemma sts13Owner_of_mem (k : Fin 26) {a b : Fin 13}
    (ha : a ∈ sts13Triple k) (hb : b ∈ sts13Triple k) (hab : a ≠ b) :
    sts13Owner a b = k := by
  have o1 : ∀ i : Fin 13, sts13Owner i (i + 1) = ⟨i.val, by omega⟩ := by decide
  have o2 : ∀ i : Fin 13, sts13Owner (i + 1) i = ⟨i.val, by omega⟩ := by decide
  have o3 : ∀ i : Fin 13, sts13Owner i (i + 4) = ⟨i.val, by omega⟩ := by decide
  have o4 : ∀ i : Fin 13, sts13Owner (i + 4) i = ⟨i.val, by omega⟩ := by decide
  have o5 : ∀ i : Fin 13, sts13Owner (i + 1) (i + 4) = ⟨i.val, by omega⟩ := by decide
  have o6 : ∀ i : Fin 13, sts13Owner (i + 4) (i + 1) = ⟨i.val, by omega⟩ := by decide
  have o7 : ∀ i : Fin 13, sts13Owner i (i + 2) = ⟨13 + i.val, by omega⟩ := by decide
  have o8 : ∀ i : Fin 13, sts13Owner (i + 2) i = ⟨13 + i.val, by omega⟩ := by decide
  have o9 : ∀ i : Fin 13, sts13Owner i (i + 7) = ⟨13 + i.val, by omega⟩ := by decide
  have o10 : ∀ i : Fin 13, sts13Owner (i + 7) i = ⟨13 + i.val, by omega⟩ := by decide
  have o11 : ∀ i : Fin 13, sts13Owner (i + 2) (i + 7) = ⟨13 + i.val, by omega⟩ := by decide
  have o12 : ∀ i : Fin 13, sts13Owner (i + 7) (i + 2) = ⟨13 + i.val, by omega⟩ := by decide
  unfold sts13Triple at ha hb
  split_ifs at ha hb with hk
  · set i : Fin 13 := ⟨k.val, hk⟩
    have hk_eq : (⟨i.val, by omega⟩ : Fin 26) = k := Fin.ext rfl
    simp only [Finset.mem_insert, Finset.mem_singleton] at ha hb
    rcases ha with rfl | rfl | rfl <;> rcases hb with h | h | h
    · exact absurd h.symm hab
    · rw [h, o1, hk_eq]
    · rw [h, o3, hk_eq]
    · rw [h, o2, hk_eq]
    · exact absurd h.symm hab
    · rw [h, o5, hk_eq]
    · rw [h, o4, hk_eq]
    · rw [h, o6, hk_eq]
    · exact absurd h.symm hab
  · set i : Fin 13 := ⟨k.val - 13, by omega⟩
    have hk_eq : (⟨13 + i.val, by omega⟩ : Fin 26) = k := Fin.ext (by dsimp only [i]; omega)
    simp only [Finset.mem_insert, Finset.mem_singleton] at ha hb
    rcases ha with rfl | rfl | rfl <;> rcases hb with h | h | h
    · exact absurd h.symm hab
    · rw [h, o7, hk_eq]
    · rw [h, o9, hk_eq]
    · rw [h, o8, hk_eq]
    · exact absurd h.symm hab
    · rw [h, o11, hk_eq]
    · rw [h, o10, hk_eq]
    · rw [h, o12, hk_eq]
    · exact absurd h.symm hab

lemma sts13Triple_injective : Function.Injective sts13Triple := by
  intro k₁ k₂ hEq
  have hgt : 1 < (sts13Triple k₁).card := by rw [sts13Triple_card]; omega
  obtain ⟨a, ha, b, hb, hab⟩ := Finset.one_lt_card.mp hgt
  have h1 := sts13Owner_of_mem k₁ ha hb hab
  have h2 := sts13Owner_of_mem k₂ (hEq ▸ ha) (hEq ▸ hb) hab
  exact h1.symm.trans h2

lemma sts13_card : sts13.card = 26 := by
  rw [sts13_eq_image, Finset.card_image_of_injective _ sts13Triple_injective,
    Finset.card_univ, Fintype.card_fin]

lemma sts13_uniform : ∀ S ∈ sts13, S.card = 3 := by
  intro S hS
  rw [sts13_eq_image] at hS
  obtain ⟨k, _, rfl⟩ := Finset.mem_image.mp hS
  exact sts13Triple_card k

lemma sts13_inter_le_one : ∀ S₁ ∈ sts13, ∀ S₂ ∈ sts13, S₁ ≠ S₂ → (S₁ ∩ S₂).card ≤ 1 := by
  intro S₁ hS₁ S₂ hS₂ hne
  rw [sts13_eq_image] at hS₁ hS₂
  obtain ⟨k₁, _, rfl⟩ := Finset.mem_image.mp hS₁
  obtain ⟨k₂, _, rfl⟩ := Finset.mem_image.mp hS₂
  have hk : k₁ ≠ k₂ := fun h => hne (congrArg sts13Triple h)
  by_contra hgt
  push Not at hgt
  obtain ⟨a, ha, b, hb, hab⟩ := Finset.one_lt_card.mp hgt
  have h1 := sts13Owner_of_mem k₁ (Finset.mem_inter.mp ha).1 (Finset.mem_inter.mp hb).1 hab
  have h2 := sts13Owner_of_mem k₂ (Finset.mem_inter.mp ha).2 (Finset.mem_inter.mp hb).2 hab
  exact hk (h1.symm.trans h2)

lemma sts13_separated : IsFamilySeparated sts13 :=
  isFamilySeparated_of_three_uniform_inter_le_one sts13_uniform sts13_inter_le_one

lemma natPopcount_26 : natPopcount 26 = 3 := by
  rw [natPopcount_eq 26 (by omega)]
  rw [show 26 % 2 = 0 by norm_num, show 26 / 2 = 13 by norm_num, zero_add]
  rw [natPopcount_eq 13 (by omega)]
  rw [show 13 % 2 = 1 by norm_num, show 13 / 2 = 6 by norm_num]
  rw [natPopcount_eq 6 (by omega)]
  rw [show 6 % 2 = 0 by norm_num, show 6 / 2 = 3 by norm_num, zero_add]
  rw [natPopcount_eq 3 (by omega)]
  rw [show 3 % 2 = 1 by norm_num, show 3 / 2 = 1 by norm_num]
  rw [natPopcount_eq 1 (by omega)]
  rw [show 1 % 2 = 1 by norm_num, show 1 / 2 = 0 by norm_num, natPopcount_zero]

/-- **Corollary B1 (`PROOF.md` §3):** `f := liftPoly sts13` on `13` variables is a homogeneous
degree-19 separated polynomial with `|mon(f)| = 26`, satisfying `C(f) ≥ 25`, yet admits a
constant-free `{+, ×}`-counting circuit of size `18` (`12` multiplications + `6` additions). -/
theorem corollaryB1_sts13 :
    let f := liftPoly sts13
    f.support.card = 26 ∧
    IsPolySeparated f ∧
    f.IsHomogeneous 19 ∧
    (∀ C : ArithCircuit 13, ComputesPoly C f → 25 ≤ C.addGateCount ∧ 25 ≤ C.size) ∧
    (∃ C : ArithCircuit 13,
      C.IsConstFree ∧ CountsPoly C f ∧
      C.mulGateCount = 12 ∧ C.addGateCount = 6 ∧ C.size = 18) := by
  have hne : sts13.Nonempty := Finset.card_pos.mp (by rw [sts13_card]; omega)
  obtain ⟨hcard, hsep, hhom, hcomp, ⟨C, hcf, hcnt, hmul, hadd, hsz, _⟩⟩ :=
    proposition1_lift_cover_free (by omega : 1 ≤ 13) hne sts13_separated
  rw [sts13_card] at hcard hcomp hadd hsz
  have hlog26 : Nat.log 2 26 = 4 := by decide
  rw [hlog26, natPopcount_26] at hadd hsz
  exact ⟨hcard, hsep, hhom 3 sts13_uniform, hcomp, ⟨C, hcf, hcnt, hmul, hadd, hsz⟩⟩

/-! ### Corollary B2(1): Uniform Explicit `2^{Ω(√n)}` Separation via `Clique_{2m, m}` -/

lemma two_pow_le_central_binom (m : ℕ) : 2 ^ m ≤ (2 * m).choose m := by
  have hcard : ((Finset.univ : Finset (Fin m → Bool)).image
      (fun f => (Finset.univ : Finset (Fin m)).image
        (fun i => (⟨2 * i.val + if f i then 1 else 0,
          by cases f i <;> (simp only [↓reduceIte, Bool.false_eq_true]; omega)⟩ : Fin (2 * m))))).card = 2 ^ m := by
    rw [Finset.card_image_of_injective]
    · simp
    · intro f g hEq
      funext i
      have hmem : (⟨2 * i.val + if f i then 1 else 0,
          by cases f i <;> (simp only [↓reduceIte, Bool.false_eq_true]; omega)⟩ : Fin (2 * m)) ∈
          (Finset.univ : Finset (Fin m)).image
            (fun j => (⟨2 * j.val + if g j then 1 else 0,
              by cases g j <;> (simp only [↓reduceIte, Bool.false_eq_true]; omega)⟩ : Fin (2 * m))) := by
        dsimp only at hEq
        rw [← hEq]
        exact Finset.mem_image_of_mem _ (Finset.mem_univ i)
      obtain ⟨j, _, hj⟩ := Finset.mem_image.mp hmem
      have hval : 2 * j.val + (if g j then 1 else 0) = 2 * i.val + (if f i then 1 else 0) :=
        congrArg Fin.val hj
      have hij : j = i := Fin.ext (by
        cases hf : f i <;> cases hg : g j <;> simp [hf, hg] at hval <;> omega)
      subst hij
      cases hf : f j <;> cases hg : g j <;> simp [hf, hg] at hval ⊢
  have hpw : ((Finset.univ : Finset (Fin (2 * m))).powersetCard m).card = (2 * m).choose m := by
    rw [Finset.card_powersetCard, Finset.card_univ, Fintype.card_fin]
  rw [← hcard, ← hpw]
  apply Finset.card_le_card
  intro S hS
  obtain ⟨f, _, rfl⟩ := Finset.mem_image.mp hS
  rw [Finset.mem_powersetCard]
  refine ⟨Finset.subset_univ _, ?_⟩
  rw [Finset.card_image_of_injective]
  · simp
  · intro i j hEq
    have hval := congrArg Fin.val hEq
    dsimp only at hval
    exact Fin.ext (by cases hf : f i <;> cases hg : f j <;> simp [hf, hg] at hval <;> omega)

/-- **Corollary B2(1) (`PROOF.md` §3):** For every `m ≥ 2`, lifting `Clique_{2m, m}` on
`n = (2m).choose 2` variables gives an explicit homogeneous separated polynomial `f` with
`|mon(f)| = (2m).choose m ≥ 2^m`, `C(f) ≥ (2m).choose m - 1`, and a constant-free counting
circuit of size `≤ n - 1 + 2⌊log_2((2m).choose m)⌋`. -/
theorem corollaryB2_clique_sqrt (m : ℕ) (hm : 2 ≤ m) :
    let n := (2 * m).choose 2
    let f := liftPoly (cliqueFamily (2 * m) m)
    f.support.card = (2 * m).choose m ∧
    2 ^ m ≤ f.support.card ∧
    IsPolySeparated f ∧
    f.IsHomogeneous (n + 2 * m.choose 2) ∧
    (∀ C : ArithCircuit n, ComputesPoly C f → (2 * m).choose m - 1 ≤ C.size) ∧
    (∃ C : ArithCircuit n,
      C.IsConstFree ∧ CountsPoly C f ∧
      C.size ≤ n - 1 + 2 * Nat.log 2 ((2 * m).choose m)) := by
  have hn : 1 ≤ (2 * m).choose 2 := by
    have : 2 ≤ 2 * m := by omega
    exact Nat.choose_pos this
  have hcardA := card_cliqueFamily (2 * m) m hm
  have hne : (cliqueFamily (2 * m) m).Nonempty :=
    Finset.card_pos.mp (by rw [hcardA]; exact Nat.choose_pos (by omega))
  have hsepA := isFamilySeparated_cliqueFamily (2 * m) m hm
  have hunif : ∀ S ∈ cliqueFamily (2 * m) m, S.card = m.choose 2 := by
    intro S hS
    obtain ⟨U, hU, rfl⟩ := Finset.mem_image.mp hS
    rw [card_cliqueEdgeSet, (Finset.mem_powersetCard.mp hU).2]
  obtain ⟨hcard, hsep, hhom, hcomp, ⟨C, hcf, hcnt, _, _, _, hsz⟩⟩ :=
    proposition1_lift_cover_free hn hne hsepA
  rw [hcardA] at hcard hcomp hsz
  exact ⟨hcard, hcard ▸ two_pow_le_central_binom m, hsep, hhom (m.choose 2) hunif,
    fun C hC => (hcomp C hC).2, ⟨C, hcf, hcnt, hsz⟩⟩

/-! ### Corollary B2(2): Asymptotic `2^{Ω(n)}` vs `O(n)` Separation for All `n ≥ 25` -/

/-- The 23 coordinate triples `(u, v, w) ∈ (Fin 3)^3` avoiding `w = 0 ∧ u ≠ 0 ∧ v ≠ 0`. -/
def goodTriple3 : Finset (Fin 3 × Fin 3 × Fin 3) :=
  Finset.univ.filter fun t => t.2.2 = 0 → t.1 = 0 ∨ t.2.1 = 0

lemma card_goodTriple3 : goodTriple3.card = 23 := by decide

/-- Set of ordered triples `(a, b, c)` of distinct indices in `Fin N` with `a < b`. -/
def orderedTriples (N : ℕ) : Finset (Fin N × Fin N × Fin N) :=
  Finset.univ.filter fun t => t.1 < t.2.1 ∧ t.2.2 ≠ t.1 ∧ t.2.2 ≠ t.2.1

lemma two_mul_card_orderedTriples (N : ℕ) :
    2 * (orderedTriples N).card = N * (N - 1) * (N - 2) := by
  let S_all : Finset (Fin N × Fin N × Fin N) :=
    Finset.univ.filter fun t => t.1 ≠ t.2.1 ∧ t.2.2 ≠ t.1 ∧ t.2.2 ≠ t.2.1
  let S_gt : Finset (Fin N × Fin N × Fin N) :=
    Finset.univ.filter fun t => t.2.1 < t.1 ∧ t.2.2 ≠ t.1 ∧ t.2.2 ≠ t.2.1
  have hdisj : Disjoint (orderedTriples N) S_gt := by
    rw [Finset.disjoint_left]
    intro t ht1 ht2
    have h1 := (Finset.mem_filter.mp ht1).2.1
    have h2 := (Finset.mem_filter.mp ht2).2.1
    exact lt_asymm h1 h2
  have hunion : orderedTriples N ∪ S_gt = S_all := by
    ext t
    simp only [orderedTriples, S_gt, S_all, Finset.mem_union, Finset.mem_filter, Finset.mem_univ, true_and]
    constructor
    · rintro (⟨h1, h2, h3⟩ | ⟨h1, h2, h3⟩)
      · exact ⟨ne_of_lt h1, h2, h3⟩
      · exact ⟨ne_of_gt h1, h2, h3⟩
    · rintro ⟨hne, h2, h3⟩
      rcases lt_or_gt_of_ne hne with hlt | hgt
      · exact Or.inl ⟨hlt, h2, h3⟩
      · exact Or.inr ⟨hgt, h2, h3⟩
  have hswap : S_gt.card = (orderedTriples N).card := by
    apply Finset.card_bij (fun t _ => (t.2.1, t.1, t.2.2))
    · intro t ht
      simp only [S_gt, orderedTriples, Finset.mem_filter, Finset.mem_univ, true_and] at ht ⊢
      exact ⟨ht.1, ht.2.2, ht.2.1⟩
    · intro t₁ _ t₂ _ h
      rcases t₁ with ⟨a₁, b₁, c₁⟩; rcases t₂ with ⟨a₂, b₂, c₂⟩
      simp only [Prod.mk.injEq] at h
      obtain ⟨rfl, rfl, rfl⟩ := h; rfl
    · intro t ht
      simp only [orderedTriples, S_gt, Finset.mem_filter, Finset.mem_univ, true_and] at ht ⊢
      exact ⟨(t.2.1, t.1, t.2.2), ⟨ht.1, ht.2.2, ht.2.1⟩, rfl⟩
  have h2card : 2 * (orderedTriples N).card = S_all.card := by
    rw [← hunion, Finset.card_union_of_disjoint hdisj, hswap, two_mul]
  rw [h2card]
  -- Count S_all by fiber over a, then b ≠ a, then c ∉ {a, b}
  have hSall : S_all.card =
      ∑ a : Fin N, ∑ b ∈ (Finset.univ : Finset (Fin N)).erase a,
        (((Finset.univ : Finset (Fin N)).erase a).erase b).card := by
    have hbij : S_all = (Finset.univ : Finset (Fin N)).biUnion (fun a =>
        ((Finset.univ : Finset (Fin N)).erase a).biUnion (fun b =>
          (((Finset.univ : Finset (Fin N)).erase a).erase b).image (fun c => (a, b, c)))) := by
      ext ⟨a, b, c⟩
      simp only [S_all, Finset.mem_filter, Finset.mem_univ, true_and, and_true, Finset.mem_biUnion,
        Finset.mem_erase, Finset.mem_image, Prod.mk.injEq]
      constructor
      · rintro ⟨hab, hca, hcb⟩
        exact ⟨a, b, hab.symm, c, ⟨hcb, hca⟩, rfl, rfl, rfl⟩
      · rintro ⟨a', b', hb', c', ⟨hc1, hc2⟩, rfl, rfl, rfl⟩
        exact ⟨hb'.symm, hc2, hc1⟩
    rw [hbij, Finset.card_biUnion]
    · apply Finset.sum_congr rfl
      intro a _
      rw [Finset.card_biUnion]
      · apply Finset.sum_congr rfl
        intro b _
        rw [Finset.card_image_of_injective]
        intro c₁ c₂ h; simpa using h
      · intro b₁ _ b₂ _ hne
        change Disjoint _ _
        rw [Finset.disjoint_left]
        intro t ht1 ht2
        obtain ⟨_, _, rfl⟩ := Finset.mem_image.mp ht1
        obtain ⟨_, _, hEq⟩ := Finset.mem_image.mp ht2
        have hb : b₂ = b₁ := by simpa using congrArg (fun x => x.2.1) hEq
        exact hne hb.symm
    · intro a₁ _ a₂ _ hne
      change Disjoint _ _
      rw [Finset.disjoint_left]
      intro t ht1 ht2
      obtain ⟨_, _, ht1'⟩ := Finset.mem_biUnion.mp ht1
      obtain ⟨_, _, ht2'⟩ := Finset.mem_biUnion.mp ht2
      obtain ⟨_, _, rfl⟩ := Finset.mem_image.mp ht1'
      obtain ⟨_, _, hEq⟩ := Finset.mem_image.mp ht2'
      have ha : a₂ = a₁ := by simpa using congrArg Prod.fst hEq
      exact hne ha.symm
  rw [hSall]
  have hinner : ∀ a : Fin N, ∀ b ∈ (Finset.univ : Finset (Fin N)).erase a,
      (((Finset.univ : Finset (Fin N)).erase a).erase b).card = N - 2 := by
    intro a b hb
    rw [Finset.card_erase_of_mem hb, Finset.card_erase_of_mem (Finset.mem_univ a),
      Finset.card_univ, Fintype.card_fin]
    omega
  calc ∑ a : Fin N, ∑ b ∈ (Finset.univ : Finset (Fin N)).erase a,
        (((Finset.univ : Finset (Fin N)).erase a).erase b).card
      = ∑ a : Fin N, ∑ _b ∈ (Finset.univ : Finset (Fin N)).erase a, (N - 2) := by
          apply Finset.sum_congr rfl
          intro a _
          exact Finset.sum_congr rfl (hinner a)
    _ = ∑ _a : Fin N, (N - 1) * (N - 2) := by
          apply Finset.sum_congr rfl
          intro a _
          rw [Finset.sum_const, Finset.card_erase_of_mem (Finset.mem_univ a),
            Finset.card_univ, Fintype.card_fin, smul_eq_mul]
    _ = N * (N - 1) * (N - 2) := by
          rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, smul_eq_mul, mul_assoc]

/-- Finite-counting existence of a separated (`2`-cover-free) family of size `≥ (N + 1) / 2`
whenever `N ≥ 5` and `(N - 1) * (N - 2) * 23 ^ n ≤ 27 ^ n`. -/
lemma exists_separated_family_counting (n N : ℕ) (hN5 : 5 ≤ N)
    (hbound : (N - 1) * (N - 2) * 23 ^ n ≤ 27 ^ n) :
    ∃ A : SetFamily n, IsFamilySeparated A ∧ (N + 1) / 2 ≤ A.card := by
  let Ω := Fin N → Fin n → Fin 3
  let rowSet : Ω → Fin N → Finset (Fin n) :=
    fun g a => Finset.univ.filter (fun i => g a i = 0)
  let isBad : Ω → (Fin N × Fin N × Fin N) → Prop :=
    fun g t => rowSet g t.2.2 ⊆ rowSet g t.1 ∪ rowSet g t.2.1
  let _ : ∀ g t, Decidable (isBad g t) := fun g t =>
    inferInstanceAs (Decidable (rowSet g t.2.2 ⊆ rowSet g t.1 ∪ rowSet g t.2.1))
  -- Exact count of bad g ∈ Ω for each fixed triple t = (a, b, c) ∈ orderedTriples N
  have hbad_fixed : ∀ t ∈ orderedTriples N,
      ((Finset.univ : Finset Ω).filter (fun g => isBad g t)).card =
        23 ^ n * 3 ^ ((N - 3) * n) := by
    intro ⟨a, b, c⟩ ht
    have hprops := (Finset.mem_filter.mp ht).2
    have hab : a ≠ b := ne_of_lt hprops.1
    have hca : c ≠ a := hprops.2.1
    have hcb : c ≠ b := hprops.2.2
    let Rest := { x : Fin N // x ≠ a ∧ x ≠ b ∧ x ≠ c }
    have hRest_card : Fintype.card Rest = N - 3 := by
      have hsub :
          (Finset.univ.filter (fun x : Fin N => x ≠ a ∧ x ≠ b ∧ x ≠ c)) =
          (((Finset.univ : Finset (Fin N)).erase a).erase b).erase c := by
        ext x; simp [and_comm, and_assoc]
      rw [Fintype.card_subtype, hsub]
      have hb_mem : b ∈ (Finset.univ : Finset (Fin N)).erase a :=
        Finset.mem_erase.mpr ⟨hab.symm, Finset.mem_univ b⟩
      have hc_mem : c ∈ ((Finset.univ : Finset (Fin N)).erase a).erase b :=
        Finset.mem_erase.mpr ⟨hcb, Finset.mem_erase.mpr ⟨hca, Finset.mem_univ c⟩⟩
      rw [Finset.card_erase_of_mem hc_mem, Finset.card_erase_of_mem hb_mem,
        Finset.card_erase_of_mem (Finset.mem_univ a), Finset.card_univ, Fintype.card_fin]
      omega
    -- Bijection between {g : Ω // isBad g (a, b, c)} and (Fin n → goodTriple3) × (Rest → Fin n → Fin 3)
    let GoodT := { u : Fin 3 × Fin 3 × Fin 3 // u ∈ goodTriple3 }
    let toPair : { g : Ω // isBad g (a, b, c) } → (Fin n → GoodT) × (Rest → Fin n → Fin 3) :=
      fun ⟨g, hg⟩ =>
        (fun i => ⟨(g a i, g b i, g c i), by
            rw [goodTriple3, Finset.mem_filter]
            refine ⟨Finset.mem_univ _, fun hc0 => ?_⟩
            dsimp only at hc0
            have hi : i ∈ rowSet g c := by simp [rowSet, hc0]
            have hmem := hg hi
            simp only [rowSet, Finset.mem_union, Finset.mem_filter, Finset.mem_univ, true_and] at hmem
            exact hmem⟩,
         fun x i => g x.1 i)
    let fromPair : (Fin n → GoodT) × (Rest → Fin n → Fin 3) → { g : Ω // isBad g (a, b, c) } :=
      fun ⟨f, r⟩ =>
        ⟨fun x i =>
          if hx1 : x = a then (f i).1.1
          else if hx2 : x = b then (f i).1.2.1
          else if hx3 : x = c then (f i).1.2.2
          else r ⟨x, hx1, hx2, hx3⟩ i,
         by
          intro i hi
          simp only [rowSet, Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_union] at hi ⊢
          simp only [hca, hcb, ↓reduceDIte] at hi
          have hgood := (Finset.mem_filter.mp (f i).2).2 hi
          simp only [↓reduceDIte, hab.symm]
          exact hgood⟩
    have hEquiv : { g : Ω // isBad g (a, b, c) } ≃ (Fin n → GoodT) × (Rest → Fin n → Fin 3) :=
      { toFun := toPair
        invFun := fromPair
        left_inv := by
          rintro ⟨g, hg⟩
          apply Subtype.ext
          funext x i
          dsimp only [toPair, fromPair]
          split_ifs with h1 h2 h3
          · subst h1; rfl
          · subst h2; rfl
          · subst h3; rfl
          · rfl
        right_inv := by
          rintro ⟨f, r⟩
          apply Prod.ext
          · funext i
            apply Subtype.ext
            dsimp only [toPair, fromPair]
            simp [hab.symm, hca, hcb]
          · funext x i
            dsimp only [toPair, fromPair]
            have h1 : x.1 ≠ a := x.2.1
            have h2 : x.1 ≠ b := x.2.2.1
            have h3 : x.1 ≠ c := x.2.2.2
            simp [h1, h2, h3] }
    rw [← Fintype.card_subtype, Fintype.card_congr hEquiv, Fintype.card_prod,
      Fintype.card_fun, Fintype.card_fun, Fintype.card_fun, Fintype.card_coe,
      card_goodTriple3, hRest_card, Fintype.card_fin, Fintype.card_fin, ← pow_mul, mul_comm n (N - 3)]
  -- Double counting sum over g ∈ Ω and t ∈ orderedTriples N
  have hsum :
      ∑ g : Ω, ((orderedTriples N).filter (fun t => isBad g t)).card =
        (orderedTriples N).card * (23 ^ n * 3 ^ ((N - 3) * n)) := by
    calc ∑ g : Ω, ((orderedTriples N).filter (fun t => isBad g t)).card
        = ∑ g : Ω, ∑ t ∈ orderedTriples N, if isBad g t then 1 else 0 := by
            apply Finset.sum_congr rfl; intro g _; rw [Finset.card_filter]
      _ = ∑ t ∈ orderedTriples N, ∑ g : Ω, if isBad g t then 1 else 0 := Finset.sum_comm
      _ = ∑ t ∈ orderedTriples N, ((Finset.univ : Finset Ω).filter (fun g => isBad g t)).card := by
            apply Finset.sum_congr rfl; intro t _; rw [Finset.card_filter]
      _ = ∑ _t ∈ orderedTriples N, (23 ^ n * 3 ^ ((N - 3) * n)) :=
            Finset.sum_congr rfl hbad_fixed
      _ = (orderedTriples N).card * (23 ^ n * 3 ^ ((N - 3) * n)) := by
            rw [Finset.sum_const, smul_eq_mul]
  -- Show 2 * ∑ g, badCount g ≤ N * Fintype.card Ω
  have hcardΩ : Fintype.card Ω = 3 ^ (N * n) := by
    simp [Ω, ← pow_mul, mul_comm]
  have h2sum :
      2 * ∑ g : Ω, ((orderedTriples N).filter (fun t => isBad g t)).card ≤ N * Fintype.card Ω := by
    rw [hsum, ← mul_assoc, two_mul_card_orderedTriples, hcardΩ]
    calc N * (N - 1) * (N - 2) * (23 ^ n * 3 ^ ((N - 3) * n))
        = N * ((N - 1) * (N - 2) * 23 ^ n) * 3 ^ ((N - 3) * n) := by ring
      _ ≤ N * 27 ^ n * 3 ^ ((N - 3) * n) := by
            apply Nat.mul_le_mul_right
            exact Nat.mul_le_mul_left N hbound
      _ = N * (3 ^ (3 * n) * 3 ^ ((N - 3) * n)) := by
            rw [show (27 : ℕ) = 3 ^ 3 by norm_num, ← pow_mul, mul_assoc]
      _ = N * 3 ^ (N * n) := by
            rw [← pow_add]
            congr 2
            have h3 : 3 ≤ N := by omega
            calc 3 * n + (N - 3) * n = (3 + (N - 3)) * n := by ring
              _ = N * n := by rw [Nat.add_sub_of_le h3]
  -- Pigeonhole: there exists g : Ω with badCount g ≤ N / 2
  have hex : ∃ g : Ω, ((orderedTriples N).filter (fun t => isBad g t)).card ≤ N / 2 := by
    by_contra hnone
    push Not at hnone
    have hlb : (N + 1) * Fintype.card Ω ≤
        2 * ∑ g : Ω, ((orderedTriples N).filter (fun t => isBad g t)).card := by
      have h1 : ∑ _g : Ω, (N / 2 + 1) ≤
          ∑ g : Ω, ((orderedTriples N).filter (fun t => isBad g t)).card :=
        Finset.sum_le_sum (fun g _ => hnone g)
      rw [Finset.sum_const, Finset.card_univ, smul_eq_mul] at h1
      have h2 : N + 1 ≤ 2 * (N / 2 + 1) := by omega
      calc (N + 1) * Fintype.card Ω
          ≤ (2 * (N / 2 + 1)) * Fintype.card Ω := Nat.mul_le_mul_right _ h2
        _ = 2 * (Fintype.card Ω * (N / 2 + 1)) := by ring
        _ ≤ 2 * ∑ g : Ω, ((orderedTriples N).filter (fun t => isBad g t)).card :=
            Nat.mul_le_mul_left 2 h1
    have hpos : 0 < Fintype.card Ω := by rw [hcardΩ]; exact pow_pos (by omega) _
    have : (N + 1) * Fintype.card Ω ≤ N * Fintype.card Ω := le_trans hlb h2sum
    nlinarith
  obtain ⟨g, hg⟩ := hex
  let badIdx : Finset (Fin N) :=
    ((orderedTriples N).filter (fun t => isBad g t)).image (fun t => t.2.2)
  let goodIdx : Finset (Fin N) := Finset.univ \ badIdx
  have hbad_card : badIdx.card ≤ N / 2 := le_trans Finset.card_image_le hg
  have hgood_card : (N + 1) / 2 ≤ goodIdx.card := by
    have hs : goodIdx.card = N - badIdx.card := by
      rw [Finset.card_sdiff, Finset.inter_univ, Finset.card_univ, Fintype.card_fin]
    omega
  -- No bad triple among distinct indices in goodIdx
  have hno_bad : ∀ a ∈ goodIdx, ∀ b ∈ goodIdx, ∀ c ∈ goodIdx,
      a ≠ b → c ≠ a → c ≠ b → ¬ (rowSet g c ⊆ rowSet g a ∪ rowSet g b) := by
    intro a _ b _ c hc hab hca hcb hsub
    have hc_not : c ∉ badIdx := (Finset.mem_sdiff.mp hc).2
    apply hc_not
    rcases lt_or_gt_of_ne hab with hlt | hgt
    · exact Finset.mem_image.mpr ⟨(a, b, c),
        Finset.mem_filter.mpr ⟨Finset.mem_filter.mpr ⟨Finset.mem_univ _, hlt, hca, hcb⟩, hsub⟩, rfl⟩
    · have hsub' : rowSet g c ⊆ rowSet g b ∪ rowSet g a := by rwa [Finset.union_comm]
      exact Finset.mem_image.mpr ⟨(b, a, c),
        Finset.mem_filter.mpr ⟨Finset.mem_filter.mpr ⟨Finset.mem_univ _, hgt, hcb, hca⟩, hsub'⟩, rfl⟩
  -- Because |goodIdx| ≥ 3, rowSet g is injective on goodIdx
  have hinj : Set.InjOn (rowSet g) (goodIdx : Set (Fin N)) := by
    intro a ha c hc hEq
    by_contra hac
    have hcard_er : 0 < ((goodIdx.erase a).erase c).card := by
      have hc_er : c ∈ goodIdx.erase a := Finset.mem_erase.mpr ⟨Ne.symm hac, hc⟩
      rw [Finset.card_erase_of_mem hc_er, Finset.card_erase_of_mem ha]
      omega
    obtain ⟨b, hb⟩ := Finset.card_pos.mp hcard_er
    have hbc : b ≠ c := (Finset.mem_erase.mp hb).1
    have hba : b ≠ a := (Finset.mem_erase.mp (Finset.mem_erase.mp hb).2).1
    have hb_good : b ∈ goodIdx := (Finset.mem_erase.mp (Finset.mem_erase.mp hb).2).2
    have hsub : rowSet g c ⊆ rowSet g a ∪ rowSet g b := by
      rw [← hEq]; exact Finset.subset_union_left
    exact hno_bad a ha b hb_good c hc hba.symm (Ne.symm hac) hbc.symm hsub
  refine ⟨goodIdx.image (rowSet g), ?_, ?_⟩
  · intro X hX Y hY hXY Z hZ hsub
    obtain ⟨a, ha, rfl⟩ := Finset.mem_image.mp hX
    obtain ⟨b, hb, rfl⟩ := Finset.mem_image.mp hY
    obtain ⟨c, hc, rfl⟩ := Finset.mem_image.mp hZ
    have hab : a ≠ b := fun h => hXY (congrArg (rowSet g) h)
    by_cases hca : c = a
    · exact Or.inl (congrArg (rowSet g) hca)
    · by_cases hcb : c = b
      · exact Or.inr (congrArg (rowSet g) hcb)
      · exact absurd hsub (hno_bad a ha b hb c hc hab hca hcb)
  · rw [Finset.card_image_of_injOn hinj]
    exact hgood_card

/-- Existence of a separated family `A ⊆ 2^[n]` of size `> (1/2) (27/23)^{n/2}` for all `n ≥ 25`. -/
lemma exists_exponential_separated_family (n : ℕ) (hn : 25 ≤ n) :
    ∃ A : SetFamily n, IsFamilySeparated A ∧
      (1 / 2 : ℝ) * (27 / 23 : ℝ) ^ ((n : ℝ) / 2) < (A.card : ℝ) := by
  set x : ℝ := (27 / 23 : ℝ) ^ ((n : ℝ) / 2)
  set N : ℕ := Nat.floor x + 1
  have hbase_pos : (0 : ℝ) ≤ 27 / 23 := by positivity
  have hx_nonneg : 0 ≤ x := Real.rpow_nonneg hbase_pos _
  have hx_sq : x ^ 2 = (27 : ℝ) ^ n / (23 : ℝ) ^ n := by
    have h1 : x ^ 2 = ((27 / 23 : ℝ) ^ ((n : ℝ) / 2)) ^ (2 : ℝ) := by norm_cast
    rw [h1, ← Real.rpow_mul hbase_pos]
    have hexp : ((n : ℝ) / 2) * 2 = (n : ℝ) := by ring
    rw [hexp, Real.rpow_natCast, div_pow]
  have h7_le : (7 : ℝ) ≤ x := by
    have hpow25 : (49 : ℝ) * (23 : ℝ) ^ 25 ≤ (27 : ℝ) ^ 25 := by norm_num
    have hpow_n : (49 : ℝ) ≤ (27 / 23 : ℝ) ^ n := by
      have h25 : (49 : ℝ) ≤ (27 / 23 : ℝ) ^ 25 := by
        rw [div_pow, le_div_iff₀ (by positivity : (0 : ℝ) < (23 : ℝ) ^ 25)]
        exact hpow25
      have hge1 : (1 : ℝ) ≤ 27 / 23 := by norm_num
      exact le_trans h25 (pow_le_pow_right₀ hge1 hn)
    have hxsq_ge : (49 : ℝ) ≤ x ^ 2 := by
      rw [hx_sq, ← div_pow]
      exact hpow_n
    nlinarith [hx_nonneg]
  have hN5 : 5 ≤ N := by
    have : 7 ≤ Nat.floor x := Nat.le_floor h7_le
    omega
  have hbound : (N - 1) * (N - 2) * 23 ^ n ≤ 27 ^ n := by
    have hle_real : (((N - 1) * (N - 2) * 23 ^ n : ℕ) : ℝ) ≤ ((27 ^ n : ℕ) : ℝ) := by
      have hNm1 : N - 1 = Nat.floor x := by omega
      have h1 : ((N - 1) * (N - 2) : ℕ) ≤ (Nat.floor x) ^ 2 := by
        rw [hNm1, sq]
        exact Nat.mul_le_mul_left _ (by omega)
      have h2 : (((N - 1) * (N - 2) : ℕ) : ℝ) ≤ (Nat.floor x : ℝ) ^ 2 := by exact_mod_cast h1
      have h3 : (Nat.floor x : ℝ) ^ 2 ≤ x ^ 2 := by
        have hf := Nat.floor_le hx_nonneg
        have hf0 : (0 : ℝ) ≤ Nat.floor x := Nat.cast_nonneg _
        nlinarith
      have h4 : (((N - 1) * (N - 2) : ℕ) : ℝ) ≤ (27 : ℝ) ^ n / (23 : ℝ) ^ n := by
        rw [← hx_sq]; exact le_trans h2 h3
      have h23pos : (0 : ℝ) < (23 : ℝ) ^ n := by positivity
      have h5 : (((N - 1) * (N - 2) : ℕ) : ℝ) * (23 : ℝ) ^ n ≤ (27 : ℝ) ^ n :=
        (le_div_iff₀ h23pos).mp h4
      simpa [Nat.cast_mul, Nat.cast_pow] using h5
    exact_mod_cast hle_real
  obtain ⟨A, hsep, hcard⟩ := exists_separated_family_counting n N hN5 hbound
  refine ⟨A, hsep, ?_⟩
  have h2A : N ≤ 2 * A.card := by omega
  have hN_gt : x < (N : ℝ) := by
    simpa [N, Nat.cast_add, Nat.cast_one] using Nat.lt_floor_add_one x
  have h2A_real : (N : ℝ) ≤ 2 * (A.card : ℝ) := by exact_mod_cast h2A
  linarith

/-- **Corollary B2(2) (`PROOF.md` §3):** For every `n ≥ 25`, there exists a separated
polynomial `f ∈ ℕ[x_0, ..., x_{n-1}]` with exponentially many monomials
`|mon(f)| > (1/2)(27/23)^{n/2}` (so `C(f) ≥ |mon(f)| - 1 = 2^{Ω(n)}`), yet counted by a
constant-free `{+, ×}`-circuit of linear size `≤ n - 1 + 2⌊log_2 |mon(f)|⌋ ≤ 3n`. -/
theorem corollaryB2_exponential (n : ℕ) (hn : 25 ≤ n) :
    ∃ f : MvPolynomial (Fin n) ℕ,
      IsPolySeparated f ∧
      (1 / 2 : ℝ) * (27 / 23 : ℝ) ^ ((n : ℝ) / 2) < (f.support.card : ℝ) ∧
      (∀ C : ArithCircuit n, ComputesPoly C f →
        f.support.card - 1 ≤ C.addGateCount ∧ f.support.card - 1 ≤ C.size) ∧
      (∃ C : ArithCircuit n,
        C.IsConstFree ∧ CountsPoly C f ∧
        C.size ≤ n - 1 + 2 * Nat.log 2 f.support.card ∧
        C.size ≤ 3 * n) := by
  obtain ⟨A, hsepA, hcardA_gt⟩ := exists_exponential_separated_family n hn
  have hpos_real : (0 : ℝ) < (A.card : ℝ) := by
    have : (0 : ℝ) < (1 / 2 : ℝ) * (27 / 23 : ℝ) ^ ((n : ℝ) / 2) := by positivity
    linarith
  have hne : A.Nonempty := Finset.card_pos.mp (by exact_mod_cast hpos_real)
  obtain ⟨hcard, hsep, _, hcomp, ⟨C, hcf, hcnt, _, _, _, hsz⟩⟩ :=
    proposition1_lift_cover_free (by omega : 1 ≤ n) hne hsepA
  refine ⟨liftPoly A, hsep, by rwa [hcard], by rw [hcard]; exact hcomp, ?_⟩
  have hA_le : A.card ≤ 2 ^ n := by
    have hsub : A ⊆ (Finset.univ : Finset (Fin n)).powerset := fun S _ =>
      Finset.mem_powerset.mpr (Finset.subset_univ S)
    simpa [Finset.card_powerset, Finset.card_univ, Fintype.card_fin] using Finset.card_le_card hsub
  have hlog_le : Nat.log 2 A.card ≤ n := by
    calc Nat.log 2 A.card ≤ Nat.log 2 (2 ^ n) := Nat.log_mono_right hA_le
      _ = n := Nat.log_pow (by omega : 1 < 2) n
  exact ⟨C, hcf, hcnt, by rwa [hcard], by omega⟩

/-! ## Section 6: Exact `sInf` Complexity Measures (`C01`, `C01Plus`, `CComp`, `CCompPlus`) -/

/-- Minimum size of a constant-free `{+, ×}`-circuit counting `f` on `{0, 1}^n` (`C_{0/1}(f)`). -/
noncomputable def C01 {n : ℕ} (f : MvPolynomial (Fin n) ℕ) : ℕ :=
  sInf { k : ℕ | ∃ C : ArithCircuit n, C.IsConstFree ∧ CountsPoly C f ∧ C.size = k }

/-- Minimum number of `+`-gates in any `{+, ×}`-circuit (allowing `ℕ` constants) counting `f`
on `{0, 1}^n` (`C_{0/1}^+(f)`). -/
noncomputable def C01Plus {n : ℕ} (f : MvPolynomial (Fin n) ℕ) : ℕ :=
  sInf { k : ℕ | ∃ C : ArithCircuit n, CountsPoly C f ∧ C.addGateCount = k }

/-- Minimum size of a constant-free `{+, ×}`-circuit computing `f` on `ℕ^n` (`C(f)`). -/
noncomputable def CComp {n : ℕ} (f : MvPolynomial (Fin n) ℕ) : ℕ :=
  sInf { k : ℕ | ∃ C : ArithCircuit n, C.IsConstFree ∧ ComputesPoly C f ∧ C.size = k }

/-- Minimum number of `+`-gates in any `{+, ×}`-circuit (allowing `ℕ` constants) computing `f`
on `ℕ^n` (`C^+(f)`). -/
noncomputable def CCompPlus {n : ℕ} (f : MvPolynomial (Fin n) ℕ) : ℕ :=
  sInf { k : ℕ | ∃ C : ArithCircuit n, ComputesPoly C f ∧ C.addGateCount = k }

/-- Shift gate indices in a wire by `offset` (mapping `m → offset + m`, then lifting to `m'`). -/
def ArithWire.shift {n m m' : ℕ} (offset : ℕ) (h : offset + m ≤ m') :
    ArithWire n m → ArithWire n m'
  | .var i => .var i
  | .const c => .const c
  | .gate g => .gate ⟨offset + g.val, lt_of_lt_of_le (Nat.add_lt_add_left g.isLt offset) h⟩

lemma ArithWire.shift_isConstFree {n m m' : ℕ} (offset : ℕ) (h : offset + m ≤ m')
    {w : ArithWire n m} (hw : w.IsConstFree) : (w.shift offset h).IsConstFree := by
  cases w with
  | var _ => trivial
  | const _ => exact hw
  | gate _ => trivial

/-- Combine two arithmetic circuits `Cp` and `Cq` by putting them side-by-side and adding
their outputs with a single top `+`-gate (zero casts!). -/
def ArithCircuit.addCircuits {n : ℕ} (Cp Cq : ArithCircuit n) : ArithCircuit n where
  size := Cp.size + Cq.size + 1
  gates := fun g =>
    if h1 : g.val < Cp.size then
      Cp.gates ⟨g.val, h1⟩
    else if h2 : g.val < Cp.size + Cq.size then
      let j : Fin Cq.size := ⟨g.val - Cp.size, by omega⟩
      ⟨(Cq.gates j).op,
        (Cq.gates j).lhs.shift Cp.size (by dsimp only [j]; omega),
        (Cq.gates j).rhs.shift Cp.size (by dsimp only [j]; omega)⟩
    else
      ⟨.add,
        Cp.output.lift (by omega),
        Cq.output.shift Cp.size (by omega)⟩
  output := .gate ⟨Cp.size + Cq.size, Nat.lt_succ_self _⟩

lemma ArithCircuit.addCircuits_isConstFree {n : ℕ} (Cp Cq : ArithCircuit n)
    (hcfp : Cp.IsConstFree) (hcfq : Cq.IsConstFree) :
    (Cp.addCircuits Cq).IsConstFree := by
  constructor
  · intro g
    unfold addCircuits; dsimp only
    split_ifs with h1 h2
    · exact hcfp.1 ⟨g.val, h1⟩
    · exact ⟨ArithWire.shift_isConstFree Cp.size (by omega) (hcfq.1 _).1,
             ArithWire.shift_isConstFree Cp.size (by omega) (hcfq.1 _).2⟩
    · exact ⟨ArithWire.lift_isConstFree (by omega) hcfp.2,
             ArithWire.shift_isConstFree Cp.size (by omega) hcfq.2⟩
  · trivial

lemma ArithCircuit.addCircuits_evalPoly {n : ℕ} (Cp Cq : ArithCircuit n) :
    (Cp.addCircuits Cq).evalPoly = Cp.evalPoly + Cq.evalPoly := by
  have hsz : (Cp.addCircuits Cq).size = Cp.size + Cq.size + 1 := rfl
  have hleft : ∀ (k : ℕ) (hk : k < Cp.size),
      (Cp.addCircuits Cq).evalGate ⟨k, by omega⟩ = Cp.evalGate ⟨k, hk⟩ := by
    intro k
    induction k using Nat.strong_induction_on with
    | _ k ih =>
      intro hk
      have hwire : ∀ (w : ArithWire n k),
          (Cp.addCircuits Cq).evalWire (le_of_lt (by omega : k < (Cp.addCircuits Cq).size)) w =
          Cp.evalWire (le_of_lt hk) w := by
        intro w
        cases w with
        | var _ => rfl
        | const _ => rfl
        | gate h => exact ih h.val h.isLt (lt_trans h.isLt hk)
      rw [(Cp.addCircuits Cq).evalGate_eq ⟨k, by omega⟩, Cp.evalGate_eq ⟨k, hk⟩]
      have hg : (Cp.addCircuits Cq).gates ⟨k, by omega⟩ = Cp.gates ⟨k, hk⟩ := by
        simp [addCircuits, hk]
      rw [hg]
      cases (Cp.gates ⟨k, hk⟩).op <;> simp only [hwire]
  have hright : ∀ (k : ℕ) (hk : k < Cq.size),
      (Cp.addCircuits Cq).evalGate ⟨Cp.size + k, by omega⟩ = Cq.evalGate ⟨k, hk⟩ := by
    intro k
    induction k using Nat.strong_induction_on with
    | _ k ih =>
      intro hk
      have hwire : ∀ (m : ℕ) (hm : Cp.size + k ≤ m) (hm' : m ≤ (Cp.addCircuits Cq).size)
          (w : ArithWire n k),
          (Cp.addCircuits Cq).evalWire hm' (w.shift Cp.size hm) =
          Cq.evalWire (le_of_lt hk) w := by
        intro m hm hm' w
        cases w with
        | var _ => rfl
        | const _ => rfl
        | gate h => exact ih h.val h.isLt (lt_trans h.isLt hk)
      rw [(Cp.addCircuits Cq).evalGate_eq ⟨Cp.size + k, by omega⟩, Cq.evalGate_eq ⟨k, hk⟩]
      have hnot1 : ¬ (Cp.size + k < Cp.size) := by omega
      have h2 : Cp.size + k < Cp.size + Cq.size := Nat.add_lt_add_left hk Cp.size
      have hg : (Cp.addCircuits Cq).gates ⟨Cp.size + k, by omega⟩ =
          ⟨(Cq.gates ⟨k, hk⟩).op,
            (Cq.gates ⟨k, hk⟩).lhs.shift Cp.size le_rfl,
            (Cq.gates ⟨k, hk⟩).rhs.shift Cp.size le_rfl⟩ := by
        have hgate : (Cp.addCircuits Cq).gates ⟨Cp.size + k, by omega⟩ =
            let j : Fin Cq.size := ⟨Cp.size + k - Cp.size, by omega⟩
            ⟨(Cq.gates j).op,
              (Cq.gates j).lhs.shift Cp.size (by dsimp only [j]; omega),
              (Cq.gates j).rhs.shift Cp.size (by dsimp only [j]; omega)⟩ := by
          unfold addCircuits; dsimp only
          rw [dite_eq_right hnot1, dite_eq_left h2]
        rw [hgate]
        dsimp only
        have hsub : Cp.size + k - Cp.size = k := Nat.add_sub_cancel_left Cp.size k
        generalize_proofs hp1 hp2 hp3
        revert hp1 hp2 hp3
        rw [hsub]
        intro _ _ _
        rfl
      rw [hg]
      have hle : Cp.size + k ≤ (Cp.addCircuits Cq).size := by omega
      cases (Cq.gates ⟨k, hk⟩).op with
      | add =>
        exact congrArg₂ (· + ·)
          (hwire (Cp.size + k) le_rfl hle _) (hwire (Cp.size + k) le_rfl hle _)
      | mul =>
        exact congrArg₂ (· * ·)
          (hwire (Cp.size + k) le_rfl hle _) (hwire (Cp.size + k) le_rfl hle _)
  unfold evalPoly
  change (Cp.addCircuits Cq).evalGate ⟨Cp.size + Cq.size, Nat.lt_succ_self _⟩ = _
  rw [(Cp.addCircuits Cq).evalGate_eq ⟨Cp.size + Cq.size, Nat.lt_succ_self _⟩]
  have hnot1 : ¬ (Cp.size + Cq.size < Cp.size) := by omega
  have hnot2 : ¬ (Cp.size + Cq.size < Cp.size + Cq.size) := lt_irrefl _
  have hg : (Cp.addCircuits Cq).gates ⟨Cp.size + Cq.size, Nat.lt_succ_self _⟩ =
      ⟨.add, Cp.output.lift (Nat.le_add_right Cp.size Cq.size), Cq.output.shift Cp.size le_rfl⟩ := by
    unfold addCircuits; dsimp only
    rw [dite_eq_right hnot1, dite_eq_right hnot2]
  rw [hg]
  have hwl : (Cp.addCircuits Cq).evalWire (le_of_lt (Nat.lt_succ_self _))
      (Cp.output.lift (Nat.le_add_right Cp.size Cq.size)) = Cp.evalWire le_rfl Cp.output := by
    cases hw : Cp.output with
    | var _ => rfl
    | const _ => rfl
    | gate g => exact hleft g.val g.isLt
  have hwr : (Cp.addCircuits Cq).evalWire (le_of_lt (Nat.lt_succ_self _))
      (Cq.output.shift Cp.size le_rfl) = Cq.evalWire le_rfl Cq.output := by
    cases hw : Cq.output with
    | var _ => rfl
    | const _ => rfl
    | gate g => exact hright g.val g.isLt
  exact congrArg₂ (· + ·) hwl hwr

/-- Every polynomial in `ℕ[x_0, ..., x_{n-1}]` is computed by some `{+, ×}`-circuit with constants,
so `CCompPlus` and `C01Plus` never take `sInf ∅`. -/
lemma exists_arithCircuit_computing {n : ℕ} (f : MvPolynomial (Fin n) ℕ) :
    ∃ C : ArithCircuit n, ComputesPoly C f := by
  have hbuild : ∀ (g : MvPolynomial (Fin n) ℕ), ∃ C : ArithCircuit n, C.evalPoly = g := by
    intro g
    induction g using MvPolynomial.induction_on with
    | C c =>
      exact ⟨{ size := 0, gates := fun i => Fin.elim0 i, output := .const c }, rfl⟩
    | add p q ihp ihq =>
      obtain ⟨Cp, hp⟩ := ihp
      obtain ⟨Cq, hq⟩ := ihq
      exact ⟨Cp.addCircuits Cq, by rw [Cp.addCircuits_evalPoly, hp, hq]⟩
    | mul_X p i ihp =>
      obtain ⟨Cp, hp⟩ := ihp
      refine ⟨Cp.appendGate .mul Cp.output (.var i), ?_⟩
      rw [Cp.appendGate_evalPoly]
      change Cp.evalPoly * MvPolynomial.X i = p * MvPolynomial.X i
      rw [hp]
  obtain ⟨C, hC⟩ := hbuild f
  exact ⟨C, (computesPoly_iff_eq C f).mpr hC⟩

lemma exists_arithCircuit_counting {n : ℕ} (f : MvPolynomial (Fin n) ℕ) :
    ∃ C : ArithCircuit n, CountsPoly C f := by
  obtain ⟨C, hC⟩ := exists_arithCircuit_computing f
  exact ⟨C, fun a => hC (fun i => if a i then 1 else 0)⟩

/-- **Theorem A (`sInf` Complexity Form):** For every polynomial `f ∈ ℕ[x_0, ..., x_{n-1}]`,
`sep(sup(f)) ≤ C_{0/1}^+(f)`, and whenever `f` is counted by a constant-free circuit,
`sep(sup(f)) ≤ C_{0/1}^+(f) ≤ C_{0/1}(f)`. -/
theorem theoremA_C01_bounds {n : ℕ} (f : MvPolynomial (Fin n) ℕ) :
    sepNum (polySupport f) ≤ C01Plus f ∧
    ((∃ C : ArithCircuit n, C.IsConstFree ∧ CountsPoly C f) → C01Plus f ≤ C01 f) := by
  constructor
  · unfold C01Plus
    obtain ⟨C₀, hC₀⟩ := exists_arithCircuit_counting f
    refine le_csInf ⟨C₀.addGateCount, C₀, hC₀, rfl⟩ ?_
    rintro k ⟨C, hC, rfl⟩
    exact (theoremA_counting_lb f C hC).1
  · rintro ⟨C₀, hcf₀, hC₀⟩
    unfold C01
    refine le_csInf ⟨C₀.size, C₀, hcf₀, hC₀, rfl⟩ ?_
    rintro k ⟨C, _, hC, rfl⟩
    exact le_trans (Nat.sInf_le ⟨C, hC, rfl⟩) C.addGateCount_le_size

/-- **Corollary B1 (`sInf` Complexity Gap at `n = 13`):**
For `f = liftPoly sts13`, `C_{0/1}(f) ≤ 18 < 25 ≤ C^+(f) ≤ C(f)` (and `f` IS computable by
a constant-free circuit, so `CComp f` is non-vacuous!). -/
lemma liftPoly_constFree_computable {n : ℕ} (A : SetFamily n) (hne : A.Nonempty) (hn : 1 ≤ n) :
    ∃ C : ArithCircuit n, C.IsConstFree ∧ ComputesPoly C (liftPoly A) := by
  have hbuild_prod : ∀ (L : List (Fin n)), L ≠ [] →
      ∃ C : ArithCircuit n, C.IsConstFree ∧ C.evalPoly = (L.map MvPolynomial.X).prod := by
    intro L
    induction L with
    | nil => intro h; exact absurd rfl h
    | cons a t ih =>
      intro _
      cases t with
      | nil =>
        exact ⟨{ size := 0, gates := fun g => Fin.elim0 g, output := .var a },
          ⟨fun g => Fin.elim0 g, trivial⟩, by simp [ArithCircuit.evalPoly, ArithCircuit.evalWire]⟩
      | cons b t' =>
        obtain ⟨Ct, hcf, hev⟩ := ih (List.cons_ne_nil b t')
        refine ⟨Ct.appendGate .mul (.var a) Ct.output,
          Ct.appendGate_isConstFree .mul (.var a) Ct.output hcf trivial hcf.2, ?_⟩
        rw [Ct.appendGate_evalPoly]
        change MvPolynomial.X a * Ct.evalPoly = _
        rw [hev]; simp
  have hmono_cf : ∀ S : Finset (Fin n),
      ∃ C : ArithCircuit n, C.IsConstFree ∧ C.evalPoly = MvPolynomial.monomial (liftExp S) 1 := by
    intro S
    let L : List (Fin n) :=
      (Finset.univ : Finset (Fin n)).toList.flatMap (fun i => List.replicate (liftExp S i) i)
    have hLne : L ≠ [] := by
      intro hnil
      let i₀ : Fin n := ⟨0, by omega⟩
      have h0 : i₀ ∈ (Finset.univ : Finset (Fin n)).toList := by simp
      have hmem : i₀ ∈ L := by
        rw [List.mem_flatMap]
        refine ⟨i₀, h0, ?_⟩
        rw [List.mem_replicate]
        exact ⟨by rw [liftExp_apply]; split_ifs <;> decide, rfl⟩
      rw [hnil] at hmem
      exact List.not_mem_nil hmem
    obtain ⟨C, hcf, hev⟩ := hbuild_prod L hLne
    refine ⟨C, hcf, ?_⟩
    rw [hev, MvPolynomial.monomial_eq, map_one, one_mul, Finsupp.prod]
    have hsup : (liftExp S).support = Finset.univ := by
      ext i; simp only [Finsupp.mem_support_iff, Finset.mem_univ, iff_true, liftExp_apply]
      split_ifs <;> decide
    rw [hsup]
    have hflat_prod : ∀ l : List (Fin n),
        ((l.flatMap (fun i => List.replicate (liftExp S i) i)).map
            (MvPolynomial.X : Fin n → MvPolynomial (Fin n) ℕ)).prod =
        (l.map (fun i => (MvPolynomial.X i : MvPolynomial (Fin n) ℕ) ^ liftExp S i)).prod := by
      intro l
      induction l with
      | nil => simp
      | cons a t ih =>
        simp [List.flatMap_cons, List.map_append, List.prod_append, List.map_replicate,
          List.prod_replicate, ih]
    have hprod_eq : (L.map MvPolynomial.X).prod =
        ∏ i ∈ (Finset.univ : Finset (Fin n)), (MvPolynomial.X i : MvPolynomial (Fin n) ℕ) ^ liftExp S i := by
      rw [hflat_prod]
      rw [Finset.prod_eq_multiset_prod, ← Finset.coe_toList (Finset.univ : Finset (Fin n)),
        Multiset.map_coe, Multiset.prod_coe]
    exact hprod_eq
  -- Induct on nonempty Finset A
  induction hne using Finset.Nonempty.cons_induction with
  | singleton S =>
    obtain ⟨C, hcf, hev⟩ := hmono_cf S
    exact ⟨C, hcf, (computesPoly_iff_eq C _).mpr (by simpa [liftPoly] using hev)⟩
  | cons S T hST hTne ih =>
    obtain ⟨CS, hcfS, hevS⟩ := hmono_cf S
    obtain ⟨CT, hcfT, hCT⟩ := ih
    refine ⟨CS.addCircuits CT, CS.addCircuits_isConstFree CT hcfS hcfT,
      (computesPoly_iff_eq _ _).mpr ?_⟩
    rw [CS.addCircuits_evalPoly, hevS, (computesPoly_iff_eq CT _).mp hCT]
    simp [liftPoly, Finset.sum_insert hST]

theorem corollaryB1_complexity_gap :
    let f := liftPoly sts13
    C01 f ≤ 18 ∧ 25 ≤ CCompPlus f ∧ CCompPlus f ≤ CComp f := by
  obtain ⟨_, _, _, hcomp, ⟨C₀, hcf₀, hcnt₀, _, _, hsz₀⟩⟩ := corollaryB1_sts13
  have hne : sts13.Nonempty := Finset.card_pos.mp (by rw [sts13_card]; omega)
  refine ⟨?_, ?_, ?_⟩
  · exact le_trans (Nat.sInf_le ⟨C₀, hcf₀, hcnt₀, rfl⟩) (le_of_eq hsz₀)
  · unfold CCompPlus
    obtain ⟨C₁, hC₁⟩ := exists_arithCircuit_computing (liftPoly sts13)
    refine le_csInf ⟨C₁.addGateCount, C₁, hC₁, rfl⟩ ?_
    rintro k ⟨C, hC, rfl⟩
    exact (hcomp C hC).1
  · unfold CComp
    obtain ⟨C₁, hcf₁, hC₁⟩ := liftPoly_constFree_computable sts13 hne (by omega)
    refine le_csInf ⟨C₁.size, C₁, hcf₁, hC₁, rfl⟩ ?_
    rintro k ⟨C, _, hC, rfl⟩
    exact le_trans (Nat.sInf_le ⟨C, hC, rfl⟩) C.addGateCount_le_size

end OpenMath.Jukna2015SchnorrCounting

-- Axiom audit on all main theorems (must be strictly ⊆ {propext, Classical.choice, Quot.sound})
#print axioms OpenMath.Jukna2015SchnorrCounting.theoremA_setCircuit_lb
#print axioms OpenMath.Jukna2015SchnorrCounting.theoremA_counting_lb
#print axioms OpenMath.Jukna2015SchnorrCounting.theoremA_multilinear_separated_lb
#print axioms OpenMath.Jukna2015SchnorrCounting.corollary_clique_counting_lb
#print axioms OpenMath.Jukna2015SchnorrCounting.schnorr_computing_lb
#print axioms OpenMath.Jukna2015SchnorrCounting.proposition1_lift_cover_free
#print axioms OpenMath.Jukna2015SchnorrCounting.corollaryB1_sts13
#print axioms OpenMath.Jukna2015SchnorrCounting.corollaryB2_clique_sqrt
#print axioms OpenMath.Jukna2015SchnorrCounting.corollaryB2_exponential
#print axioms OpenMath.Jukna2015SchnorrCounting.theoremA_C01_bounds
#print axioms OpenMath.Jukna2015SchnorrCounting.corollaryB1_complexity_gap
