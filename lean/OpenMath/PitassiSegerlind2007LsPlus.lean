import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic

/-!
# Pitassi–Segerlind (ECCC TR07-107 §3.5 & §7) — Disproof of Rank-Efficient Deduction and Tree-Size/Rank Trade-Off for Arbitrary `LS_+` Derivations

This file formalizes the complete disproof from `targets/pitassi-segerlind-tr07-107-lsplus-deduction/PROOF.md`,
resolving in the negative the three open questions of:

> Toniann Pitassi and Nathan Segerlind,
> *"Exponential lower bounds and integrality gaps for tree-like Lovász–Schrijver procedures"*,
> ECCC TR07-107 (October 25, 2007), §3.5 (pp. 14–15) & §7 (p. 32);
> *SIAM J. Comput.* 41(1):128–159 (2012), `DOI:10.1137/100816833`.

Specifically, for all integers `r ≥ 0`, `m ≥ r + 1`, and `n ≥ r + 3`, we define the explicit CNF
inequality system `I_{n,m}` on `N = n + m` Boolean variables `X_1, …, X_n, Y_1, …, Y_m`, the target
inequality `C := (m - 1) - ∑_j Y_j ≥ 0`, and the explicit rational point `p_{n,m} ∈ [0, 1]^{n+m}`,
and prove unconditionally (including a complete, self-contained proof of the soundness of syntactic
`LS_+` derivations against Lovász–Schrijver's `N_+^r(K_I)` protection matrices — zero unproven
external theorems!):

1. **Part 1 (`LS_+`-Rank Lower Bound):**
   `liftPoint (p_nm n m) ∈ NPlusIter r (homCone (I_nm n m))` (`point_mem_NPlusIter`), and
   `homEval (targetC n m) (liftPoint (p_nm n m)) < 0`. Combining with our proven soundness theorem
   `LSPlusDeriv.sound`, **no** syntactic `LS_+` derivation from `I_{n,m}` of rank `≤ r` can derive
   `C ≥ 0` (`no_lsPlus_deriv_targetC`) or eliminate `p_{n,m}` (`no_lsPlus_elim_p_nm`).
2. **Part 2 (Rank-1 Non-Commutative `LS_0` Deduction Refutation):**
   For every real `ε > 0`, `I_{n,m} ∪ {∑_j Y_j - (m - 1) - ε ≥ 0}` admits a **rank-1**
   non-commutative `N_0`-cut refutation (`rank1_ls0_deduction_refutation`), hence a rank-1 `LS_+`
   refutation (`rank1_lsPlus_deduction_refutation`).
3. **Part 3 (Polynomial Tree-Like Non-Commutative `LS_0` Derivation):**
   There exists a strictly **tree-like** non-commutative `LS_0` derivation (`treeLS0_deriv_targetC`)
   of `C ≥ 0` from `I_{n,m}` with:
   - exact rank `n + 1`,
   - exact `n + 1` interior `N_0`-cut nodes,
   - exact `2 * (m + 1) + n * (n + 3) / 2` total lifted-axiom terms,
   - every derived inequality `H_k` having all coefficients bounded in magnitude by `max 1 (m - 1)`
     and square multipliers `λ_k ∈ {0, 2}`,
   - eliminating `p_{n,m}` in polynomial tree-size (and automatically lifting to a valid `LS_+`
     derivation of rank `n + 1`).
4. **Main Corollary (`pitassi_segerlind_tr07_107_disproof`):**
   Specializing to `n = m + 2`, `r = m - 1` (`N = 2m + 2` variables) simultaneously refutes:
   (1) the tree-size/rank trade-off for arbitrary `LS_+` derivations,
   (2) a rank-efficient deduction theorem for `LS_+`, and
   (3) the tree-size/rank trade-off for `LS_+` point eliminations.
-/

namespace OpenMath.PitassiSegerlind2007LsPlus

noncomputable section

/-! ### 1. General Lovász–Schrijver Framework (`LS_0`, `LS_+`, `N_+^r(K)`, and Soundness) -/

/-- Affine linear inequality `g(Z) := g none + ∑ a, g (some a) * Z_a ≥ 0` in homogenized vector
form `Option ι → ℝ`. -/
abbrev AffIneq (ι : Type*) := Option ι → ℝ

/-- Homogeneous linear evaluation `∑ k : Option ι, g k * z k`. -/
def homEval {ι : Type*} [Fintype ι] (g : AffIneq ι) (z : Option ι → ℝ) : ℝ :=
  ∑ k : Option ι, g k * z k

/-- Lift a point `p : ι → ℝ` to the `z_0 = 1` hyperplane `(1, p) : Option ι → ℝ`. -/
def liftPoint {ι : Type*} (p : ι → ℝ) : Option ι → ℝ
  | none => 1
  | some a => p a

lemma homEval_eq_none_add_sum {ι : Type*} [Fintype ι] (g : AffIneq ι) (z : Option ι → ℝ) :
    homEval g z = g none * z none + ∑ a : ι, g (some a) * z (some a) := by
  unfold homEval
  rw [Fintype.sum_option]

lemma homEval_zero {ι : Type*} [Fintype ι] (g : AffIneq ι) :
    homEval g (fun _ => 0) = 0 := by
  simp [homEval]

lemma homEval_add {ι : Type*} [Fintype ι] (g : AffIneq ι) (z₁ z₂ : Option ι → ℝ) :
    homEval g (fun k => z₁ k + z₂ k) = homEval g z₁ + homEval g z₂ := by
  simp [homEval, mul_add, Finset.sum_add_distrib]

lemma homEval_smul {ι : Type*} [Fintype ι] (g : AffIneq ι) (c : ℝ) (z : Option ι → ℝ) :
    homEval g (fun k => c * z k) = c * homEval g z := by
  unfold homEval
  rw [Finset.mul_sum]
  exact Finset.sum_congr rfl fun k _ => by ring

/-- Homogenized cone `K_I = { z ∈ ℝ^{N+1} | z_0 ≥ 0, ∀ g ∈ I, homEval g z ≥ 0 }` (TR07-107 Def 2.6). -/
def homCone {ι : Type*} [Fintype ι] (I : Set (AffIneq ι)) : Set (Option ι → ℝ) :=
  { z | 0 ≤ z none ∧ ∀ g ∈ I, 0 ≤ homEval g z }

/-- Contradiction inequality `-1 ≥ 0` (equivalently `0 ≥ 1`, TR07-107 Def 2.10). -/
def botIneq (ι : Type*) : AffIneq ι
  | none => -1
  | some _ => 0

/-- Exact degree-`≤ 2` **non-commutative** polynomial in variables `{Z_a : a ∈ ι}`, keeping
`Z_a Z_b` distinct from `Z_b Z_a` for `a ≠ b` (TR07-107 Def 2.9(2)). -/
@[ext]
structure NCQuad (ι : Type*) where
  const : ℝ
  lin : ι → ℝ
  quad : ι → ι → ℝ

namespace NCQuad

def zero (ι : Type*) : NCQuad ι := ⟨0, fun _ => 0, fun _ _ => 0⟩

def add {ι : Type*} (p q : NCQuad ι) : NCQuad ι :=
  ⟨p.const + q.const, fun a => p.lin a + q.lin a, fun a b => p.quad a b + q.quad a b⟩

def smul {ι : Type*} (c : ℝ) (p : NCQuad ι) : NCQuad ι :=
  ⟨c * p.const, fun a => c * p.lin a, fun a b => c * p.quad a b⟩

def listSum {ι : Type*} : List (NCQuad ι) → NCQuad ι
  | [] => zero ι
  | p :: ps => add p (listSum ps)

/-- Embed an affine linear polynomial `g(Z)` into `NCQuad ι`. -/
def ofAff {ι : Type*} (g : AffIneq ι) : NCQuad ι :=
  ⟨g none, fun a => g (some a), fun _ _ => 0⟩

/-- Non-commutative right-multiplication `g(Z) · Z_j` (strictly placing `Z_j` on the right). -/
def mulVar {ι : Type*} [DecidableEq ι] (g : AffIneq ι) (j : ι) : NCQuad ι :=
  ⟨0, fun a => if a = j then g none else 0, fun a b => if b = j then g (some a) else 0⟩

/-- Non-commutative right-multiplication `g(Z) · (1 - Z_j)`. -/
def mulOneSubVar {ι : Type*} [DecidableEq ι] (g : AffIneq ι) (j : ι) : NCQuad ι :=
  ⟨g none,
   fun a => g (some a) - if a = j then g none else 0,
   fun a b => -(if b = j then g (some a) else 0)⟩

/-- Sum `∑_j λ_j (Z_j^2 - Z_j)`. -/
def sumSqSub {ι : Type*} [DecidableEq ι] (lam : ι → ℝ) : NCQuad ι :=
  ⟨0, fun j => -lam j, fun a b => if a = b then lam a else 0⟩

/-- Square `(f(Z))^2` of an affine function `f(Z) = f none + ∑_a f (some a) Z_a`. -/
def sqAff {ι : Type*} (f : AffIneq ι) : NCQuad ι :=
  ⟨f none * f none, fun a => 2 * f none * f (some a), fun a b => f (some a) * f (some b)⟩

/-- Commutative equality of degree-`≤ 2` polynomials (`Z_a Z_b = Z_b Z_a`, TR07-107 Def 2.9(1),(3)). -/
def commEq {ι : Type*} (p q : NCQuad ι) : Prop :=
  p.const = q.const ∧ (∀ a, p.lin a = q.lin a) ∧
    (∀ a b, p.quad a b + p.quad b a = q.quad a b + q.quad b a)

lemma commEq_of_eq {ι : Type*} {p q : NCQuad ι} (h : p = q) : commEq p q := by
  subst h
  exact ⟨rfl, fun _ => rfl, fun _ _ => rfl⟩

/-- Matrix linearization of `q : NCQuad ι` on `M : Option ι → Option ι → ℝ`, sending
`1 ↦ M 0 0`, `Z_a ↦ M a 0`, `Z_a Z_b ↦ M a b`. -/
def evalMat {ι : Type*} [Fintype ι] (q : NCQuad ι) (M : Option ι → Option ι → ℝ) : ℝ :=
  q.const * M none none +
    (∑ a : ι, q.lin a * M (some a) none) +
    (∑ a : ι, ∑ b : ι, q.quad a b * M (some a) (some b))

lemma evalMat_zero {ι : Type*} [Fintype ι] (M : Option ι → Option ι → ℝ) :
    evalMat (zero ι) M = 0 := by
  simp [evalMat, zero]

lemma evalMat_add {ι : Type*} [Fintype ι] (p q : NCQuad ι) (M : Option ι → Option ι → ℝ) :
    evalMat (add p q) M = evalMat p M + evalMat q M := by
  simp only [evalMat, add, add_mul, Finset.sum_add_distrib]
  ring

lemma evalMat_smul {ι : Type*} [Fintype ι] (c : ℝ) (p : NCQuad ι) (M : Option ι → Option ι → ℝ) :
    evalMat (smul c p) M = c * evalMat p M := by
  simp only [evalMat, smul, mul_assoc, ← Finset.mul_sum]
  ring

lemma evalMat_listSum {ι : Type*} [Fintype ι] (qs : List (NCQuad ι))
    (M : Option ι → Option ι → ℝ) :
    evalMat (listSum qs) M = (qs.map (fun q => evalMat q M)).sum := by
  induction qs with
  | nil => simp [listSum, evalMat_zero]
  | cons q qs ih => simp [listSum, evalMat_add, ih]

lemma evalMat_ofAff {ι : Type*} [Fintype ι] (h : AffIneq ι) (M : Option ι → Option ι → ℝ) :
    evalMat (ofAff h) M = homEval h (fun k => M k none) := by
  simp [evalMat, ofAff, homEval_eq_none_add_sum]

lemma evalMat_mulVar {ι : Type*} [Fintype ι] [DecidableEq ι] (g : AffIneq ι) (j : ι)
    (M : Option ι → Option ι → ℝ) (hsym : ∀ u v, M u v = M v u) :
    evalMat (mulVar g j) M = homEval g (fun k => M k (some j)) := by
  simp only [evalMat, mulVar, zero_mul, zero_add, ite_mul, Finset.sum_ite_eq', Finset.mem_univ,
    ↓reduceIte, homEval_eq_none_add_sum]
  rw [hsym (some j) none]

lemma evalMat_mulOneSubVar {ι : Type*} [Fintype ι] [DecidableEq ι] (g : AffIneq ι) (j : ι)
    (M : Option ι → Option ι → ℝ) (hsym : ∀ u v, M u v = M v u) :
    evalMat (mulOneSubVar g j) M = homEval g (fun k => M k none - M k (some j)) := by
  simp only [evalMat, mulOneSubVar, sub_mul, ite_mul, zero_mul, neg_mul, Finset.sum_sub_distrib,
    Finset.sum_neg_distrib, Finset.sum_ite_eq', Finset.mem_univ, ↓reduceIte,
    homEval_eq_none_add_sum, mul_sub]
  rw [hsym (some j) none]
  ring

lemma evalMat_sumSqSub {ι : Type*} [Fintype ι] [DecidableEq ι] (lam : ι → ℝ)
    (M : Option ι → Option ι → ℝ) (hdiag : ∀ k, M k k = M k none) :
    evalMat (sumSqSub lam) M = 0 := by
  simp only [evalMat, sumSqSub, zero_mul, zero_add, neg_mul, ite_mul, Finset.sum_neg_distrib,
    Finset.sum_ite_eq, Finset.mem_univ, ↓reduceIte]
  have h : ∑ a : ι, lam a * M (some a) (some a) = ∑ a : ι, lam a * M (some a) none :=
    Finset.sum_congr rfl fun a _ => by rw [hdiag (some a)]
  rw [h]
  ring

lemma evalMat_sqAff {ι : Type*} [Fintype ι] (f : AffIneq ι) (M : Option ι → Option ι → ℝ)
    (hsym : ∀ u v, M u v = M v u) :
    evalMat (sqAff f) M = ∑ u : Option ι, ∑ v : Option ι, f u * M u v * f v := by
  rw [Fintype.sum_option]
  simp only [Fintype.sum_option]
  have hcross : ∑ a : ι, f none * M none (some a) * f (some a) =
      ∑ a : ι, f (some a) * M (some a) none * f none := by
    refine Finset.sum_congr rfl fun a _ => ?_
    rw [hsym none (some a)]
    ring
  rw [Finset.sum_add_distrib, hcross]
  simp only [evalMat, sqAff]
  have h1 : ∑ a : ι, 2 * f none * f (some a) * M (some a) none =
      (∑ a : ι, f (some a) * M (some a) none * f none) +
      (∑ a : ι, f (some a) * M (some a) none * f none) := by
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun a _ => by ring
  have h2 : ∑ a : ι, ∑ b : ι, f (some a) * f (some b) * M (some a) (some b) =
      ∑ a : ι, ∑ b : ι, f (some a) * M (some a) (some b) * f (some b) := by
    refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ => by ring
  rw [h1, h2]
  ring

lemma evalMat_commEq {ι : Type*} [Fintype ι] {p q : NCQuad ι} (h : commEq p q)
    (M : Option ι → Option ι → ℝ) (hsym : ∀ u v, M u v = M v u) :
    evalMat p M = evalMat q M := by
  obtain ⟨hc, hl, hq⟩ := h
  have hquad : ∑ a : ι, ∑ b : ι, p.quad a b * M (some a) (some b) =
      ∑ a : ι, ∑ b : ι, q.quad a b * M (some a) (some b) := by
    have h2 : ∀ r : NCQuad ι,
        2 * (∑ a : ι, ∑ b : ι, r.quad a b * M (some a) (some b)) =
        ∑ a : ι, ∑ b : ι, (r.quad a b + r.quad b a) * M (some a) (some b) := by
      intro r
      have hswap : ∑ a : ι, ∑ b : ι, r.quad b a * M (some a) (some b) =
          ∑ a : ι, ∑ b : ι, r.quad a b * M (some a) (some b) := by
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ => ?_
        rw [hsym (some b) (some a)]
      simp only [add_mul, Finset.sum_add_distrib, hswap]
      ring
    have heq : 2 * (∑ a : ι, ∑ b : ι, p.quad a b * M (some a) (some b)) =
        2 * (∑ a : ι, ∑ b : ι, q.quad a b * M (some a) (some b)) := by
      rw [h2 p, h2 q]
      refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ => by rw [hq a b]
    linarith
  unfold evalMat
  rw [hc, Finset.sum_congr rfl (fun a _ => by rw [hl a]), hquad]

end NCQuad

/-- A single nonnegative lifted hypothesis term `coeff * hyp * Z_var` (`posLit = true`) or
`coeff * hyp * (1 - Z_var)` (`posLit = false`). -/
structure LiftedTerm (ι : Type*) where
  hyp : AffIneq ι
  var : ι
  posLit : Bool
  coeff : ℝ
  coeff_nonneg : 0 ≤ coeff

def LiftedTerm.toNCQuad {ι : Type*} [DecidableEq ι] (t : LiftedTerm ι) : NCQuad ι :=
  NCQuad.smul t.coeff (if t.posLit then NCQuad.mulVar t.hyp t.var else NCQuad.mulOneSubVar t.hyp t.var)

/-- Exact non-commutative `N_0`-cut witness deriving `h ≥ 0` from hypotheses in `hyps`
(TR07-107 Definition 2.9(2)). -/
structure N0CutWitness {ι : Type*} [DecidableEq ι] (hyps : Set (AffIneq ι)) (h : AffIneq ι) where
  terms : List (LiftedTerm ι)
  terms_mem : ∀ t ∈ terms, t.hyp ∈ hyps
  lam : ι → ℝ
  exact_nc : NCQuad.ofAff h =
    NCQuad.add (NCQuad.listSum (terms.map LiftedTerm.toNCQuad)) (NCQuad.sumSqSub lam)

/-- Exact commutative `N_+`-cut witness deriving `h ≥ 0` from hypotheses in `hyps`
(TR07-107 Definition 2.9(3)). -/
structure NPlusCutWitness {ι : Type*} [DecidableEq ι] (hyps : Set (AffIneq ι)) (h : AffIneq ι) where
  terms : List (LiftedTerm ι)
  terms_mem : ∀ t ∈ terms, t.hyp ∈ hyps
  lam : ι → ℝ
  sos : List (AffIneq ι)
  exact_comm : NCQuad.commEq (NCQuad.ofAff h)
    (NCQuad.add
      (NCQuad.add (NCQuad.listSum (terms.map LiftedTerm.toNCQuad)) (NCQuad.sumSqSub lam))
      (NCQuad.listSum (sos.map NCQuad.sqAff)))

/-- Every non-commutative `N_0`-cut is automatically a valid `N_+`-cut (with empty SOS list). -/
def N0CutWitness.toNPlusCut {ι : Type*} [DecidableEq ι] {hyps : Set (AffIneq ι)} {h : AffIneq ι}
    (w : N0CutWitness hyps h) : NPlusCutWitness hyps h where
  terms := w.terms
  terms_mem := w.terms_mem
  lam := w.lam
  sos := []
  exact_comm := by
    apply NCQuad.commEq_of_eq
    rw [w.exact_nc]
    ext <;> simp [NCQuad.add, NCQuad.listSum, NCQuad.zero]

/-- Positive semidefiniteness of a real symmetric matrix `M : κ → κ → ℝ`. -/
def IsPSD {κ : Type*} [Fintype κ] (M : κ → κ → ℝ) : Prop :=
  (∀ u v, M u v = M v u) ∧ (∀ w : κ → ℝ, 0 ≤ ∑ u : κ, ∑ v : κ, w u * M u v * w v)

/-- Lovász–Schrijver `LS_+` protection matrix for `z ∈ ℝ^{N+1}` with respect to cone `K`
(TR07-107 Definition 2.15). -/
structure IsLSPlusProtectionMatrix {ι : Type*} [Fintype ι]
    (K : Set (Option ι → ℝ)) (z : Option ι → ℝ) (M : Option ι → Option ι → ℝ) : Prop where
  psd : IsPSD M
  col_zero : ∀ k, M k none = z k
  diag_eq : ∀ k, M k k = z k
  col_mem : ∀ k, (fun u => M u k) ∈ K
  diff_mem : ∀ k, (fun u => M u none - M u k) ∈ K
  zero_pin : ∀ k, z k = 0 → ∀ u, M u k = 0
  one_pin : ∀ k, z k = z none → ∀ u, M u k = z u

/-- One round of the `N_+` operator (TR07-107 Definition 2.16). -/
def NPlus {ι : Type*} [Fintype ι] (K : Set (Option ι → ℝ)) : Set (Option ι → ℝ) :=
  { z | ∃ M, IsLSPlusProtectionMatrix K z M }

/-- Iterated `N_+^r(K)` operator (TR07-107 Definition 2.17). -/
def NPlusIter {ι : Type*} [Fintype ι] : ℕ → Set (Option ι → ℝ) → Set (Option ι → ℝ)
  | 0, K => K
  | r + 1, K => NPlus (NPlusIter r K)

lemma NPlus_subset {ι : Type*} [Fintype ι] (K : Set (Option ι → ℝ)) : NPlus K ⊆ K := by
  rintro z ⟨M, hM⟩
  have h0 : (fun u => M u none) = z := funext hM.col_zero
  rw [← h0]
  exact hM.col_mem none

lemma NPlusIter_antitone {ι : Type*} [Fintype ι] {K : Set (Option ι → ℝ)} {r₁ r₂ : ℕ}
    (hle : r₁ ≤ r₂) : NPlusIter r₂ K ⊆ NPlusIter r₁ K := by
  induction r₂ with
  | zero =>
    have : r₁ = 0 := by omega
    subst this
    exact Set.Subset.rfl
  | succ r₂ ih =>
    by_cases h : r₁ = r₂ + 1
    · subst h; exact Set.Subset.rfl
    · exact (NPlus_subset _).trans (ih (by omega))

/-- **One-round soundness of `N_+`-cuts:** If every hypothesis in `hyps` is nonnegative on `K`,
and `h` follows from `hyps` by an `N_+`-cut, then `h` is nonnegative on `N_+(K)`. -/
theorem NPlusCutWitness.sound {ι : Type*} [Fintype ι] [DecidableEq ι]
    {K : Set (Option ι → ℝ)} {hyps : Set (AffIneq ι)} {h : AffIneq ι}
    (w : NPlusCutWitness hyps h)
    (hvalid : ∀ g ∈ hyps, ∀ y ∈ K, 0 ≤ homEval g y)
    {z : Option ι → ℝ} (hz : z ∈ NPlus K) :
    0 ≤ homEval h z := by
  obtain ⟨M, hM⟩ := hz
  have hdiag : ∀ k, M k k = M k none := fun k => (hM.diag_eq k).trans (hM.col_zero k).symm
  have hcol0 : (fun k => M k none) = z := funext hM.col_zero
  have heq : homEval h z =
      (w.terms.map (fun t => NCQuad.evalMat t.toNCQuad M)).sum +
      (w.sos.map (fun f => NCQuad.evalMat (NCQuad.sqAff f) M)).sum := by
    rw [← hcol0, ← NCQuad.evalMat_ofAff h M, NCQuad.evalMat_commEq w.exact_comm M hM.psd.1,
      NCQuad.evalMat_add, NCQuad.evalMat_add, NCQuad.evalMat_sumSqSub w.lam M hdiag, add_zero,
      NCQuad.evalMat_listSum, NCQuad.evalMat_listSum, List.map_map, List.map_map]
    rfl
  rw [heq]
  apply add_nonneg
  · apply List.sum_nonneg
    intro r hr
    rw [List.mem_map] at hr
    obtain ⟨t, ht, rfl⟩ := hr
    rw [LiftedTerm.toNCQuad, NCQuad.evalMat_smul]
    apply mul_nonneg t.coeff_nonneg
    cases t.posLit with
    | true =>
      simp only [↓reduceIte]
      rw [NCQuad.evalMat_mulVar t.hyp t.var M hM.psd.1]
      exact hvalid t.hyp (w.terms_mem t ht) _ (hM.col_mem (some t.var))
    | false =>
      simp only [Bool.false_eq_true, ↓reduceIte]
      rw [NCQuad.evalMat_mulOneSubVar t.hyp t.var M hM.psd.1]
      exact hvalid t.hyp (w.terms_mem t ht) _ (hM.diff_mem (some t.var))
  · apply List.sum_nonneg
    intro r hr
    rw [List.mem_map] at hr
    obtain ⟨f, _, rfl⟩ := hr
    rw [NCQuad.evalMat_sqAff f M hM.psd.1]
    exact hM.psd.2 f

/-- Syntactic `LS_+` derivation of rank `≤ r` (general DAG-like, TR07-107 Def 2.10 & 2.12). -/
inductive LSPlusDeriv {ι : Type*} [DecidableEq ι] (I : Set (AffIneq ι)) : ℕ → AffIneq ι → Prop
  | init {r : ℕ} {g : AffIneq ι} (hg : g ∈ I) : LSPlusDeriv I r g
  | cut {r : ℕ} {hyps : Set (AffIneq ι)} {h : AffIneq ι}
      (hhyps : ∀ g ∈ hyps, LSPlusDeriv I r g)
      (hcut : Nonempty (NPlusCutWitness hyps h)) : LSPlusDeriv I (r + 1) h

lemma LSPlusDeriv.mono {ι : Type*} [DecidableEq ι] {I : Set (AffIneq ι)} {r₁ r₂ : ℕ}
    {h : AffIneq ι} (hle : r₁ ≤ r₂) (hd : LSPlusDeriv I r₁ h) : LSPlusDeriv I r₂ h := by
  induction hd generalizing r₂ with
  | init hg => exact .init hg
  | cut hhyps hcut ih =>
    cases r₂ with
    | zero => omega
    | succ r₂ => exact .cut (fun g hg => ih g hg (by omega)) hcut

/-- **Full Soundness of Syntactic `LS_+` Derivations against `N_+^r(K_I)` (TR07-107 Thm 2.18):**
Every inequality derivable from `I` in `LS_+` of rank `≤ r` is nonnegative on `N_+^r(K_I)`. -/
theorem LSPlusDeriv.sound {ι : Type*} [Fintype ι] [DecidableEq ι]
    {I : Set (AffIneq ι)} {r : ℕ} {h : AffIneq ι}
    (hd : LSPlusDeriv I r h) : ∀ z ∈ NPlusIter r (homCone I), 0 ≤ homEval h z := by
  induction hd with
  | init hg =>
    intro z hz
    have hK : z ∈ homCone I := NPlusIter_antitone (Nat.zero_le _) hz
    exact hK.2 _ hg
  | cut _ hcut ih =>
    intro z hz
    obtain ⟨w⟩ := hcut
    exact w.sound ih hz

/-- Strictly **tree-like** non-commutative `LS_0` derivation (TR07-107 Def 2.9(2), 2.11):
each derived non-initial inequality `hyps.get i` owns its own child subtree `children i` and is
used at most once, while initial inequalities from `I` may be referenced freely as leaves. -/
inductive TreeLS0Deriv {ι : Type*} [DecidableEq ι] (I : Set (AffIneq ι)) : AffIneq ι → Type _
  | leaf {g : AffIneq ι} (hg : g ∈ I) : TreeLS0Deriv I g
  | node {h : AffIneq ι}
      (hyps : List (AffIneq ι))
      (children : (i : Fin hyps.length) → TreeLS0Deriv I (hyps.get i))
      (cut : N0CutWitness ({ g | g ∈ hyps } ∪ I) h) :
      TreeLS0Deriv I h

/-- Number of interior `N_0`-cut nodes in a tree-like `LS_0` derivation. -/
def TreeLS0Deriv.cutNodes {ι : Type*} [DecidableEq ι] {I : Set (AffIneq ι)} :
    ∀ {h : AffIneq ι}, TreeLS0Deriv I h → ℕ
  | _, .leaf _ => 0
  | _, .node _ children _ => 1 + ∑ i, (children i).cutNodes

/-- Total number of lifted-axiom/hypothesis terms summed across all `N_0`-cut nodes. -/
def TreeLS0Deriv.totalLiftedTerms {ι : Type*} [DecidableEq ι] {I : Set (AffIneq ι)} :
    ∀ {h : AffIneq ι}, TreeLS0Deriv I h → ℕ
  | _, .leaf _ => 0
  | _, .node _ children cut => cut.terms.length + ∑ i, (children i).totalLiftedTerms

/-- Rank (depth) of a tree-like `LS_0` derivation. -/
def TreeLS0Deriv.rank {ι : Type*} [DecidableEq ι] {I : Set (AffIneq ι)} :
    ∀ {h : AffIneq ι}, TreeLS0Deriv I h → ℕ
  | _, .leaf _ => 0
  | _, .node hyps children _ =>
      1 + ((List.finRange hyps.length).map (fun i => (children i).rank)).foldr max 0

/-- Maximum derived-inequality coefficient magnitude across all non-leaf nodes of a tree-like
`LS_0` derivation. -/
def TreeLS0Deriv.coeffsBoundedBy {ι : Type*} [DecidableEq ι] {I : Set (AffIneq ι)} (B : ℝ) :
    ∀ {h : AffIneq ι}, TreeLS0Deriv I h → Prop
  | _, .leaf _ => True
  | h, .node _ children _ =>
      (∀ k : Option ι, |h k| ≤ B) ∧ (∀ i, (children i).coeffsBoundedBy B)

private lemma le_foldr_max {α : Type*} (f : α → ℕ) (l : List α) {a : α} (ha : a ∈ l) :
    f a ≤ (l.map f).foldr max 0 := by
  induction l with
  | nil => cases ha
  | cons x xs ih =>
    simp only [List.map_cons, List.foldr_cons]
    rcases List.mem_cons.mp ha with rfl | hxs
    · exact le_max_left _ _
    · exact (ih hxs).trans (le_max_right _ _)

/-- Every tree-like `LS_0` derivation is a valid `LS_+` derivation of the exact same rank. -/
theorem TreeLS0Deriv.toLSPlusDeriv {ι : Type*} [DecidableEq ι] {I : Set (AffIneq ι)}
    {h : AffIneq ι} (d : TreeLS0Deriv I h) : LSPlusDeriv I d.rank h := by
  induction d with
  | leaf hg => exact .init hg
  | @node h hyps children cut ih =>
    have hrank : (TreeLS0Deriv.node hyps children cut).rank =
        ((List.finRange hyps.length).map (fun i => (children i).rank)).foldr max 0 + 1 := by
      simp [TreeLS0Deriv.rank, add_comm]
    rw [hrank]
    refine .cut (fun g hg => ?_) ⟨cut.toNPlusCut⟩
    rcases hg with hg | hg
    · obtain ⟨i, rfl⟩ := List.mem_iff_get.mp hg
      exact (ih i).mono (le_foldr_max (fun i => (children i).rank) (List.finRange hyps.length)
        (List.mem_finRange i))
    · exact .init hg

/-! ### 2. Convex Cone and Integral-Point Properties of `N_+^r(K)` -/

/-- A cone `K ⊆ ℝ^{N+1}` satisfying box bounds `0 ≤ z_k ≤ z_0` for all `z ∈ K`. -/
structure IsBoxCone {ι : Type*} (K : Set (Option ι → ℝ)) : Prop where
  zero_mem : (fun _ => (0 : ℝ)) ∈ K
  add_mem : ∀ {z₁ z₂}, z₁ ∈ K → z₂ ∈ K → (fun k => z₁ k + z₂ k) ∈ K
  smul_mem : ∀ {c : ℝ} {z}, 0 ≤ c → z ∈ K → (fun k => c * z k) ∈ K
  box : ∀ {z}, z ∈ K → ∀ k, 0 ≤ z k ∧ z k ≤ z none

lemma isBoxCone_NPlus {ι : Type*} [Fintype ι] {K : Set (Option ι → ℝ)} (hK : IsBoxCone K) :
    IsBoxCone (NPlus K) where
  zero_mem := by
    refine ⟨fun _ _ => 0, ?_⟩
    exact {
      psd := ⟨fun _ _ => rfl, fun w => by simp⟩
      col_zero := fun _ => rfl
      diag_eq := fun _ => rfl
      col_mem := fun _ => hK.zero_mem
      diff_mem := fun _ => by simpa using hK.zero_mem
      zero_pin := fun _ _ _ => rfl
      one_pin := fun _ _ _ => rfl
    }
  add_mem := by
    rintro z₁ z₂ ⟨M₁, hM₁⟩ ⟨M₂, hM₂⟩
    have hz₁K : z₁ ∈ K := NPlus_subset K ⟨M₁, hM₁⟩
    have hz₂K : z₂ ∈ K := NPlus_subset K ⟨M₂, hM₂⟩
    refine ⟨fun u v => M₁ u v + M₂ u v, ?_⟩
    exact {
      psd := ⟨fun u v => by dsimp only; rw [hM₁.psd.1 u v, hM₂.psd.1 u v], fun w => by
        have hsum : ∑ u, ∑ v, w u * (M₁ u v + M₂ u v) * w v =
            (∑ u, ∑ v, w u * M₁ u v * w v) + (∑ u, ∑ v, w u * M₂ u v * w v) := by
          simp only [mul_add, add_mul, Finset.sum_add_distrib]
        rw [hsum]
        exact add_nonneg (hM₁.psd.2 w) (hM₂.psd.2 w)⟩
      col_zero := fun k => by rw [hM₁.col_zero k, hM₂.col_zero k]
      diag_eq := fun k => by rw [hM₁.diag_eq k, hM₂.diag_eq k]
      col_mem := fun k => hK.add_mem (hM₁.col_mem k) (hM₂.col_mem k)
      diff_mem := fun k => by
        have h := hK.add_mem (hM₁.diff_mem k) (hM₂.diff_mem k)
        convert h using 1
        funext u; ring
      zero_pin := fun k hk u => by
        have h1 := (hK.box hz₁K k).1
        have h2 := (hK.box hz₂K k).1
        have hz1 : z₁ k = 0 := by linarith
        have hz2 : z₂ k = 0 := by linarith
        rw [hM₁.zero_pin k hz1 u, hM₂.zero_pin k hz2 u, add_zero]
      one_pin := fun k hk u => by
        have h1 := (hK.box hz₁K k).2
        have h2 := (hK.box hz₂K k).2
        have hz1 : z₁ k = z₁ none := by linarith
        have hz2 : z₂ k = z₂ none := by linarith
        rw [hM₁.one_pin k hz1 u, hM₂.one_pin k hz2 u]
    }
  smul_mem := by
    rintro c z hc ⟨M, hM⟩
    by_cases hc0 : c = 0
    · subst hc0
      simp only [zero_mul]
      refine ⟨fun _ _ => 0, ?_⟩
      exact {
        psd := ⟨fun _ _ => rfl, fun w => by simp⟩
        col_zero := fun _ => rfl
        diag_eq := fun _ => rfl
        col_mem := fun _ => hK.zero_mem
        diff_mem := fun _ => by simpa using hK.zero_mem
        zero_pin := fun _ _ _ => rfl
        one_pin := fun _ _ _ => rfl
      }
    · refine ⟨fun u v => c * M u v, ?_⟩
      exact {
        psd := ⟨fun u v => by dsimp only; rw [hM.psd.1 u v], fun w => by
          have hsum : ∑ u, ∑ v, w u * (c * M u v) * w v =
              c * ∑ u, ∑ v, w u * M u v * w v := by
            simp only [Finset.mul_sum]
            refine Finset.sum_congr rfl fun u _ => Finset.sum_congr rfl fun v _ => by ring
          rw [hsum]
          exact mul_nonneg hc (hM.psd.2 w)⟩
        col_zero := fun k => by rw [hM.col_zero k]
        diag_eq := fun k => by rw [hM.diag_eq k]
        col_mem := fun k => hK.smul_mem hc (hM.col_mem k)
        diff_mem := fun k => by
          have h := hK.smul_mem hc (hM.diff_mem k)
          convert h using 1
          funext u; ring
        zero_pin := fun k hk u => by
          have hzk : z k = 0 := (mul_eq_zero.mp hk).resolve_left hc0
          rw [hM.zero_pin k hzk u, mul_zero]
        one_pin := fun k hk u => by
          have hzk : z k = z none := mul_left_cancel₀ hc0 hk
          rw [hM.one_pin k hzk u]
      }
  box := fun hz k => hK.box (NPlus_subset K hz) k

lemma isBoxCone_NPlusIter {ι : Type*} [Fintype ι] {K : Set (Option ι → ℝ)}
    (hK : IsBoxCone K) (r : ℕ) : IsBoxCone (NPlusIter r K) := by
  induction r with
  | zero => exact hK
  | succ r ih => exact isBoxCone_NPlus ih

lemma IsBoxCone.sum_mem {ι α : Type*} {K : Set (Option ι → ℝ)} (hK : IsBoxCone K)
    (s : Finset α) (w : α → ℝ) (v : α → Option ι → ℝ)
    (hw : ∀ a ∈ s, 0 ≤ w a) (hv : ∀ a ∈ s, v a ∈ K) :
    (fun k => ∑ a ∈ s, w a * v a k) ∈ K := by
  classical
  induction s using Finset.induction_on with
  | empty => simpa using hK.zero_mem
  | @insert a s ha ih =>
    have h1 : (fun k => w a * v a k) ∈ K :=
      hK.smul_mem (hw a (Finset.mem_insert_self a s)) (hv a (Finset.mem_insert_self a s))
    have h2 : (fun k => ∑ b ∈ s, w b * v b k) ∈ K :=
      ih (fun b hb => hw b (Finset.mem_insert_of_mem hb))
         (fun b hb => hv b (Finset.mem_insert_of_mem hb))
    have heq : (fun k => ∑ b ∈ insert a s, w b * v b k) =
        (fun k => w a * v a k + ∑ b ∈ s, w b * v b k) := by
      funext k
      exact Finset.sum_insert ha
    rw [heq]
    exact hK.add_mem h1 h2

/-- Every `{0, 1}`-vector `v ∈ K` (with `v none = 1`) lies in `N_+^r(K)` for all `r ≥ 0`,
witnessed inductively by the rank-1 symmetric PSD matrix `v v^T`. -/
lemma integral_mem_NPlusIter {ι : Type*} [Fintype ι] {K : Set (Option ι → ℝ)}
    (hK : IsBoxCone K) {v : Option ι → ℝ} (hvK : v ∈ K) (hv0 : v none = 1)
    (hv01 : ∀ k, v k = 0 ∨ v k = 1) (r : ℕ) : v ∈ NPlusIter r K := by
  induction r with
  | zero => exact hvK
  | succ r ih =>
    have hKr := isBoxCone_NPlusIter hK r
    refine ⟨fun u w => v u * v w, ?_⟩
    exact {
      psd := ⟨fun u w => mul_comm _ _, fun a => by
        have hsq : ∑ u, ∑ w, a u * (v u * v w) * a w = (∑ u, a u * v u) ^ 2 := by
          rw [sq, Finset.sum_mul]
          refine Finset.sum_congr rfl fun u _ => ?_
          rw [Finset.mul_sum]
          refine Finset.sum_congr rfl fun w _ => by ring
        rw [hsq]
        exact sq_nonneg _⟩
      col_zero := fun k => by rw [hv0, mul_one]
      diag_eq := fun k => by rcases hv01 k with h | h <;> simp [h]
      col_mem := fun k => by
        rcases hv01 k with h | h
        · simpa [h] using hKr.zero_mem
        · simpa [h] using ih
      diff_mem := fun k => by
        rcases hv01 k with h | h
        · simpa [hv0, h] using ih
        · simpa [hv0, h] using hKr.zero_mem
      zero_pin := fun k hk u => by rw [hk, mul_zero]
      one_pin := fun k hk u => by rw [hk, hv0, mul_one]
    }

/-! ### 3. The Explicit Inequality System `I_{n,m}`, Target `C`, and Point `p_{n,m}` -/

/-- Variable index type `X_1, …, X_{n₀}, Y_1, …, Y_{m₀}` (`N = n₀ + m₀`). -/
abbrev Var (n₀ m₀ : ℕ) := Fin n₀ ⊕ Fin m₀

/-- `g_or := ∑_{i=1}^{n₀} X_i - 1 ≥ 0`. -/
def ineqOr (n₀ m₀ : ℕ) : AffIneq (Var n₀ m₀)
  | none => -1
  | some (Sum.inl _) => 1
  | some (Sum.inr _) => 0

/-- `g_i := m₀ - X_i - ∑_{j=1}^{m₀} Y_j ≥ 0`. -/
def ineqClause (n₀ m₀ : ℕ) (i : Fin n₀) : AffIneq (Var n₀ m₀)
  | none => (m₀ : ℝ)
  | some (Sum.inl i') => if i' = i then -1 else 0
  | some (Sum.inr _) => -1

/-- Lower box constraint `Z_a ≥ 0`. -/
def ineqBoxLo {n₀ m₀ : ℕ} (a : Var n₀ m₀) : AffIneq (Var n₀ m₀)
  | none => 0
  | some a' => if a' = a then 1 else 0

/-- Upper box constraint `1 - Z_a ≥ 0`. -/
def ineqBoxHi {n₀ m₀ : ℕ} (a : Var n₀ m₀) : AffIneq (Var n₀ m₀)
  | none => 1
  | some a' => if a' = a then -1 else 0

/-- The explicit CNF inequality system `I_{n₀, m₀}` (`PROOF.md` §2). -/
def I_nm (n₀ m₀ : ℕ) : Set (AffIneq (Var n₀ m₀)) :=
  { g | g = ineqOr n₀ m₀ ∨
        (∃ i : Fin n₀, g = ineqClause n₀ m₀ i) ∨
        (∃ a : Var n₀ m₀, g = ineqBoxLo a) ∨
        (∃ a : Var n₀ m₀, g = ineqBoxHi a) }

/-- Target inequality `C := (m₀ - 1) - ∑_{j=1}^{m₀} Y_j ≥ 0` (i.e. `∑ Y_j ≤ m₀ - 1`). -/
def targetC (n₀ m₀ : ℕ) : AffIneq (Var n₀ m₀)
  | none => (m₀ : ℝ) - 1
  | some (Sum.inl _) => 0
  | some (Sum.inr _) => -1

/-- Negated target with margin `ε > 0`: `g_ε := ∑_{j=1}^{m₀} Y_j - (m₀ - 1) - ε ≥ 0`. -/
def ineqNegC (n₀ m₀ : ℕ) (ε : ℝ) : AffIneq (Var n₀ m₀)
  | none => -((m₀ : ℝ) - 1) - ε
  | some (Sum.inl _) => 0
  | some (Sum.inr _) => 1

lemma homEval_ineqOr (n₀ m₀ : ℕ) (z : Option (Var n₀ m₀) → ℝ) :
    homEval (ineqOr n₀ m₀) z = (∑ i : Fin n₀, z (some (Sum.inl i))) - z none := by
  rw [homEval_eq_none_add_sum, Fintype.sum_sum_type]
  simp [ineqOr]
  ring

lemma homEval_ineqClause (n₀ m₀ : ℕ) (i : Fin n₀) (z : Option (Var n₀ m₀) → ℝ) :
    homEval (ineqClause n₀ m₀ i) z =
      (m₀ : ℝ) * z none - z (some (Sum.inl i)) - ∑ j : Fin m₀, z (some (Sum.inr j)) := by
  rw [homEval_eq_none_add_sum, Fintype.sum_sum_type]
  simp only [ineqClause, ite_mul, neg_mul, one_mul, zero_mul, Finset.sum_ite_eq', Finset.mem_univ,
    ↓reduceIte, Finset.sum_neg_distrib]
  ring

lemma homEval_ineqBoxLo {n₀ m₀ : ℕ} (a : Var n₀ m₀) (z : Option (Var n₀ m₀) → ℝ) :
    homEval (ineqBoxLo a) z = z (some a) := by
  rw [homEval_eq_none_add_sum]
  simp [ineqBoxLo]

lemma homEval_ineqBoxHi {n₀ m₀ : ℕ} (a : Var n₀ m₀) (z : Option (Var n₀ m₀) → ℝ) :
    homEval (ineqBoxHi a) z = z none - z (some a) := by
  rw [homEval_eq_none_add_sum]
  simp [ineqBoxHi]
  ring

lemma homEval_targetC (n₀ m₀ : ℕ) (z : Option (Var n₀ m₀) → ℝ) :
    homEval (targetC n₀ m₀) z =
      ((m₀ : ℝ) - 1) * z none - ∑ j : Fin m₀, z (some (Sum.inr j)) := by
  rw [homEval_eq_none_add_sum, Fintype.sum_sum_type]
  simp only [targetC, zero_mul, Finset.sum_const_zero, zero_add, neg_mul, one_mul,
    Finset.sum_neg_distrib]
  ring

lemma mem_homCone_I_nm_iff (n₀ m₀ : ℕ) (z : Option (Var n₀ m₀) → ℝ) :
    z ∈ homCone (I_nm n₀ m₀) ↔
      0 ≤ z none ∧
      (∀ a : Var n₀ m₀, 0 ≤ z (some a) ∧ z (some a) ≤ z none) ∧
      z none ≤ ∑ i : Fin n₀, z (some (Sum.inl i)) ∧
      (∀ i : Fin n₀, z (some (Sum.inl i)) + ∑ j : Fin m₀, z (some (Sum.inr j)) ≤ (m₀ : ℝ) * z none) := by
  constructor
  · rintro ⟨hz0, hall⟩
    refine ⟨hz0, fun a => ?_, ?_, fun i => ?_⟩
    · have hlo := hall (ineqBoxLo a) (Or.inr (Or.inr (Or.inl ⟨a, rfl⟩)))
      have hhi := hall (ineqBoxHi a) (Or.inr (Or.inr (Or.inr ⟨a, rfl⟩)))
      rw [homEval_ineqBoxLo] at hlo
      rw [homEval_ineqBoxHi] at hhi
      exact ⟨hlo, by linarith⟩
    · have hor := hall (ineqOr n₀ m₀) (Or.inl rfl)
      rw [homEval_ineqOr] at hor
      linarith
    · have hcl := hall (ineqClause n₀ m₀ i) (Or.inr (Or.inl ⟨i, rfl⟩))
      rw [homEval_ineqClause] at hcl
      linarith
  · rintro ⟨hz0, hbox, hor, hcl⟩
    refine ⟨hz0, ?_⟩
    rintro g (rfl | ⟨i, rfl⟩ | ⟨a, rfl⟩ | ⟨a, rfl⟩)
    · rw [homEval_ineqOr]; linarith
    · rw [homEval_ineqClause]; linarith [hcl i]
    · rw [homEval_ineqBoxLo]; exact (hbox a).1
    · rw [homEval_ineqBoxHi]; linarith [(hbox a).2]

lemma isBoxCone_homCone_I_nm (n₀ m₀ : ℕ) : IsBoxCone (homCone (I_nm n₀ m₀)) where
  zero_mem := ⟨le_rfl, fun g _ => by rw [homEval_zero]⟩
  add_mem := fun h1 h2 => ⟨add_nonneg h1.1 h2.1, fun g hg => by
    rw [homEval_add]; exact add_nonneg (h1.2 g hg) (h2.2 g hg)⟩
  smul_mem := fun hc h1 => ⟨mul_nonneg hc h1.1, fun g hg => by
    rw [homEval_smul]; exact mul_nonneg hc (h1.2 g hg)⟩
  box := fun hz k => by
    rw [mem_homCone_I_nm_iff] at hz
    cases k with
    | none => exact ⟨hz.1, le_rfl⟩
    | some a => exact hz.2.1 a

/-! ### 4. Part 1: Explicit Protection Matrices & `LS_+`-Rank Lower Bound -/

/-- Denominator `D_{n,m} = m n (n - 1) + 1`. -/
def D_nm (n m : ℕ) : ℝ := (m : ℝ) * (n : ℝ) * ((n : ℝ) - 1) + 1

/-- Coordinate `x_{n,m} = 2 m (n - 1) / D_{n,m}`. -/
def x_nm (n m : ℕ) : ℝ := 2 * (m : ℝ) * ((n : ℝ) - 1) / D_nm n m

/-- Coordinate `y_{n,m} = ((m - 1) n (n - 1) + 1) / D_{n,m}`. -/
def y_nm (n m : ℕ) : ℝ := (((m : ℝ) - 1) * (n : ℝ) * ((n : ℝ) - 1) + 1) / D_nm n m

/-- The explicit point `p_{n,m} ∈ [0, 1]^{n+m}` (`PROOF.md` §2). -/
def p_nm (n m : ℕ) : Var n m → ℝ
  | Sum.inl _ => x_nm n m
  | Sum.inr _ => y_nm n m

lemma D_nm_pos (n m : ℕ) (hn : 1 ≤ n) : 0 < D_nm n m := by
  unfold D_nm
  have hn1 : (0 : ℝ) ≤ (n : ℝ) - 1 := by
    have : (1 : ℝ) ≤ (n : ℝ) := by exact_mod_cast hn
    linarith
  have hm0 : (0 : ℝ) ≤ (m : ℝ) := Nat.cast_nonneg m
  have hn0 : (0 : ℝ) ≤ (n : ℝ) := Nat.cast_nonneg n
  have : 0 ≤ (m : ℝ) * (n : ℝ) * ((n : ℝ) - 1) := mul_nonneg (mul_nonneg hm0 hn0) hn1
  linarith

lemma D_nm_ne_zero (n m : ℕ) (hn : 1 ≤ n) : D_nm n m ≠ 0 := ne_of_gt (D_nm_pos n m hn)

lemma x_nm_bounds (n m : ℕ) (hn : 3 ≤ n) (hm : 1 ≤ m) :
    0 < x_nm n m ∧ x_nm n m < 1 := by
  have hDpos : 0 < D_nm n m := D_nm_pos n m (by omega)
  have hnR : (3 : ℝ) ≤ (n : ℝ) := by exact_mod_cast hn
  have hmR : (1 : ℝ) ≤ (m : ℝ) := by exact_mod_cast hm
  constructor
  · rw [x_nm]
    exact div_pos (by nlinarith) hDpos
  · rw [x_nm, div_lt_one hDpos, D_nm]
    have hprod : 0 < (m : ℝ) * ((n : ℝ) - 1) * ((n : ℝ) - 2) :=
      mul_pos (mul_pos (by linarith) (by linarith)) (by linarith)
    linarith

lemma y_nm_bounds (n m : ℕ) (hn : 3 ≤ n) (hm : 1 ≤ m) :
    0 < y_nm n m ∧ y_nm n m < 1 := by
  have hDpos : 0 < D_nm n m := D_nm_pos n m (by omega)
  have hnR : (3 : ℝ) ≤ (n : ℝ) := by exact_mod_cast hn
  have hmR : (1 : ℝ) ≤ (m : ℝ) := by exact_mod_cast hm
  constructor
  · rw [y_nm]
    apply div_pos _ hDpos
    have hprod : 0 ≤ ((m : ℝ) - 1) * (n : ℝ) * ((n : ℝ) - 1) :=
      mul_nonneg (mul_nonneg (by linarith) (by linarith)) (by linarith)
    linarith
  · rw [y_nm, div_lt_one hDpos, D_nm]
    nlinarith

/-- The point `p_{n,m}` strictly violates `C ≥ 0`: `C(p_{n,m}) = -1 / D_{n,m} < 0`. -/
theorem homEval_targetC_p_nm (n m : ℕ) (hn : 1 ≤ n) :
    homEval (targetC n m) (liftPoint (p_nm n m)) = -1 / D_nm n m := by
  rw [homEval_targetC]
  simp only [liftPoint, p_nm, mul_one, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
    nsmul_eq_mul]
  unfold y_nm D_nm
  have hD : (m : ℝ) * (n : ℝ) * ((n : ℝ) - 1) + 1 ≠ 0 := D_nm_ne_zero n m hn
  field_simp [hD]
  ring

theorem homEval_targetC_p_nm_neg (n m : ℕ) (hn : 1 ≤ n) :
    homEval (targetC n m) (liftPoint (p_nm n m)) < 0 := by
  rw [homEval_targetC_p_nm n m hn]
  exact div_neg_of_neg_of_pos (by norm_num) (D_nm_pos n m hn)

/-- Inductive vector `z(S_X, S_Y)` (`PROOF.md` §3). -/
def zVec {n₀ m₀ : ℕ} (SX : Finset (Fin n₀)) (SY : Finset (Fin m₀)) : Option (Var n₀ m₀) → ℝ
  | none => 1
  | some (Sum.inl i) => if i ∈ SX then x_nm SX.card SY.card else 0
  | some (Sum.inr j) => if j ∈ SY then y_nm SX.card SY.card else 1

lemma zVec_univ (n₀ m₀ : ℕ) :
    zVec (Finset.univ : Finset (Fin n₀)) (Finset.univ : Finset (Fin m₀)) =
      liftPoint (p_nm n₀ m₀) := by
  funext k
  cases k with
  | none => rfl
  | some a => cases a <;> simp [zVec, liftPoint, p_nm]

/-- Base case `r = 0`: `z(S_X, S_Y) ∈ K_{I_{n₀, m₀}}` whenever `|S_X| ≥ 3` and `|S_Y| ≥ 1`. -/
lemma zVec_mem_homCone {n₀ m₀ : ℕ} (SX : Finset (Fin n₀)) (SY : Finset (Fin m₀))
    (hn : 3 ≤ SX.card) (hm : 1 ≤ SY.card) :
    zVec SX SY ∈ homCone (I_nm n₀ m₀) := by
  set n := SX.card with hn_def
  set m := SY.card with hm_def
  have hDpos : 0 < D_nm n m := D_nm_pos n m (by omega)
  have hDne : (m : ℝ) * (n : ℝ) * ((n : ℝ) - 1) + 1 ≠ 0 := D_nm_ne_zero n m (by omega)
  have hnR : (3 : ℝ) ≤ (n : ℝ) := by exact_mod_cast hn
  have hmR : (1 : ℝ) ≤ (m : ℝ) := by exact_mod_cast hm
  obtain ⟨hx_pos, hx_lt1⟩ := x_nm_bounds n m hn hm
  obtain ⟨hy_pos, hy_lt1⟩ := y_nm_bounds n m hn hm
  rw [mem_homCone_I_nm_iff]
  refine ⟨by simp [zVec], fun a => ?_, ?_, fun i => ?_⟩
  · cases a with
    | inl i =>
      simp only [zVec, ← hn_def, ← hm_def]
      split_ifs
      · exact ⟨le_of_lt hx_pos, le_of_lt hx_lt1⟩
      · exact ⟨le_rfl, by norm_num⟩
    | inr j =>
      simp only [zVec, ← hn_def, ← hm_def]
      split_ifs
      · exact ⟨le_of_lt hy_pos, le_of_lt hy_lt1⟩
      · exact ⟨by norm_num, le_rfl⟩
  · simp only [zVec, ← hn_def, ← hm_def, Finset.sum_ite_mem, Finset.univ_inter, Finset.sum_const,
      nsmul_eq_mul]
    rw [x_nm, ← mul_div_assoc, le_div_iff₀ hDpos, D_nm]
    have hprod : 1 ≤ (m : ℝ) * (n : ℝ) * ((n : ℝ) - 1) := by
      have : (6 : ℝ) ≤ (n : ℝ) * ((n : ℝ) - 1) := by nlinarith
      nlinarith
    linarith
  · have hsumY : ∑ j : Fin m₀, zVec SX SY (some (Sum.inr j)) =
        (m₀ : ℝ) - 1 + 1 / D_nm n m := by
      have hcard : m ≤ m₀ := by
        simpa [Fintype.card_fin, ← hm_def] using Finset.card_le_univ SY
      have h1 : ∑ j : Fin m₀, zVec SX SY (some (Sum.inr j)) =
          (m : ℝ) * y_nm n m + ((m₀ - m : ℕ) : ℝ) := by
        simp only [zVec, ← hn_def, ← hm_def]
        rw [Finset.sum_ite, Finset.sum_const, Finset.sum_const, nsmul_eq_mul, nsmul_eq_mul,
          mul_one]
        have hf1 : (Finset.univ.filter (fun j : Fin m₀ => j ∈ SY)).card = m := by
          simp [m]
        have hf2 : (Finset.univ.filter (fun j : Fin m₀ => j ∉ SY)).card = m₀ - m := by
          have : Finset.univ.filter (fun j : Fin m₀ => j ∉ SY) = Finset.univ \ SY := by
            ext j; simp
          rw [this, Finset.card_sdiff, Finset.inter_eq_left.mpr (Finset.subset_univ SY),
            Finset.card_fin]
        rw [hf1, hf2]
      rw [h1, Nat.cast_sub hcard]
      unfold y_nm D_nm
      field_simp [hDne]
      ring
    rw [hsumY]
    simp only [zVec, ← hn_def, ← hm_def, mul_one]
    split_ifs
    · have hdiff : x_nm n m + 1 / D_nm n m - 1 =
          -((m : ℝ) * ((n : ℝ) - 1) * ((n : ℝ) - 2)) / D_nm n m := by
        unfold x_nm D_nm
        field_simp [hDne]
        ring
      have hprod : 0 ≤ (m : ℝ) * ((n : ℝ) - 1) * ((n : ℝ) - 2) :=
        mul_nonneg (mul_nonneg (by linarith) (by linarith)) (by linarith)
      have hnonpos : -((m : ℝ) * ((n : ℝ) - 1) * ((n : ℝ) - 2)) / D_nm n m ≤ 0 :=
        div_nonpos_of_nonpos_of_nonneg (by linarith) (le_of_lt hDpos)
      linarith
    · have h1D : 1 / D_nm n m ≤ 1 := by
        rw [div_le_one hDpos, D_nm]
        have : 0 ≤ (m : ℝ) * (n : ℝ) * ((n : ℝ) - 1) :=
          mul_nonneg (mul_nonneg (by linarith) (by linarith)) (by linarith)
        linarith
      linarith

/-- Protection matrix `M` for `z(S_X, S_Y)` (`PROOF.md` §3, inductive step `r ≥ 1`). -/
def protMat {n₀ m₀ : ℕ} (SX : Finset (Fin n₀)) (SY : Finset (Fin m₀)) :
    Option (Var n₀ m₀) → Option (Var n₀ m₀) → ℝ :=
  let n := SX.card
  let m := SY.card
  let D := D_nm n m
  let x := x_nm n m
  let y := y_nm n m
  let u := 2 * (m : ℝ) / D
  let v := 2 * y - 1
  let w := 2 * ((m : ℝ) - 1) * ((n : ℝ) - 1) / D
  fun a b =>
    match a, b with
    | none, b => zVec SX SY b
    | a, none => zVec SX SY a
    | some (Sum.inl i), some (Sum.inl i') =>
        if i ∈ SX ∧ i' ∈ SX then (if i = i' then x else u) else 0
    | some (Sum.inr j), some (Sum.inr j') =>
        if j ∉ SY then zVec SX SY (some (Sum.inr j'))
        else if j' ∉ SY then zVec SX SY (some (Sum.inr j))
        else if j = j' then y else v
    | some (Sum.inl i), some (Sum.inr j) =>
        if i ∉ SX then 0
        else if j ∉ SY then x
        else w
    | some (Sum.inr j), some (Sum.inl i) =>
        if i ∉ SX then 0
        else if j ∉ SY then x
        else w

/-- Projection quadratic-form identity:
`∑_{i ∈ S} ∑_{j ∈ S} a_i ((δ_{ij} - 1/|S|) a_j) = ∑_{i ∈ S} (a_i - avg)^2 ≥ 0`. -/
private lemma proj_quad_form_nonneg {α : Type*} [DecidableEq α] (S : Finset α) (hS : 1 ≤ S.card)
    (a : α → ℝ) :
    0 ≤ ∑ i ∈ S, ∑ j ∈ S, a i * ((if i = j then (1 : ℝ) else 0) - 1 / (S.card : ℝ)) * a j := by
  have hSnz : (S.card : ℝ) ≠ 0 := by exact_mod_cast (show S.card ≠ 0 by omega)
  let avg : ℝ := (∑ k ∈ S, a k) / (S.card : ℝ)
  have heq : ∑ i ∈ S, ∑ j ∈ S, a i * ((if i = j then (1 : ℝ) else 0) - 1 / (S.card : ℝ)) * a j =
      ∑ i ∈ S, (a i - avg) ^ 2 := by
    have hL : ∑ i ∈ S, ∑ j ∈ S, a i * ((if i = j then (1 : ℝ) else 0) - 1 / (S.card : ℝ)) * a j =
        (∑ i ∈ S, (a i) ^ 2) - (1 / (S.card : ℝ)) * (∑ i ∈ S, a i) ^ 2 := by
      have hinner : ∀ i ∈ S,
          ∑ j ∈ S, a i * ((if i = j then (1 : ℝ) else 0) - 1 / (S.card : ℝ)) * a j =
          (a i) ^ 2 - (1 / (S.card : ℝ)) * a i * (∑ j ∈ S, a j) := by
        intro i hi
        have hsplit : ∀ j ∈ S,
            a i * ((if i = j then (1 : ℝ) else 0) - 1 / (S.card : ℝ)) * a j =
            (if i = j then (a i) ^ 2 else 0) - (1 / (S.card : ℝ)) * a i * a j := by
          intro j _
          split_ifs with hij
          · subst hij; ring
          · ring
        rw [Finset.sum_congr rfl hsplit, Finset.sum_sub_distrib, Finset.sum_ite_eq]
        simp only [hi, ↓reduceIte, ← Finset.mul_sum]
      rw [Finset.sum_congr rfl hinner, Finset.sum_sub_distrib]
      congr 1
      rw [sq, ← Finset.sum_mul, ← Finset.mul_sum]
      ring
    have hR : ∑ i ∈ S, (a i - avg) ^ 2 =
        (∑ i ∈ S, (a i) ^ 2) - (1 / (S.card : ℝ)) * (∑ i ∈ S, a i) ^ 2 := by
      have hterm : ∀ i ∈ S, (a i - avg) ^ 2 = (a i) ^ 2 - 2 * avg * a i + avg ^ 2 := fun i _ => by ring
      rw [Finset.sum_congr rfl hterm, Finset.sum_add_distrib, Finset.sum_sub_distrib,
        ← Finset.mul_sum, Finset.sum_const, nsmul_eq_mul]
      dsimp only [avg]
      field_simp [hSnz]
      ring
    rw [hL, hR]
  rw [heq]
  exact Finset.sum_nonneg fun i _ => sq_nonneg _

/-- Exact PSD proof for `protMat SX SY` via `M = z z^T + α_X projX + α_Y projY + β q q^T`. -/
lemma protMat_isPSD {n₀ m₀ : ℕ} (SX : Finset (Fin n₀)) (SY : Finset (Fin m₀))
    (hn : 4 ≤ SX.card) (hm : 2 ≤ SY.card) :
    IsPSD (protMat SX SY) := by
  set n := SX.card with hn_def
  set m := SY.card with hm_def
  have hDpos : 0 < D_nm n m := D_nm_pos n m (by omega)
  have hDne : (m : ℝ) * (n : ℝ) * ((n : ℝ) - 1) + 1 ≠ 0 := D_nm_ne_zero n m (by omega)
  have hnR : (4 : ℝ) ≤ (n : ℝ) := by exact_mod_cast hn
  have hmR : (2 : ℝ) ≤ (m : ℝ) := by exact_mod_cast hm
  have hn_ne : (n : ℝ) ≠ 0 := by linarith
  have hm_ne : (m : ℝ) ≠ 0 := by linarith
  have hsym : ∀ a b, protMat SX SY a b = protMat SX SY b a := by
    intro a b
    cases a with
    | none => cases b <;> rfl
    | some a =>
      cases b with
      | none => rfl
      | some b =>
        cases a with
        | inl i =>
          cases b with
          | inl i' =>
            simp only [protMat]
            by_cases hi : i ∈ SX <;> by_cases hi' : i' ∈ SX <;> by_cases heq : i = i' <;>
              simp [hi, hi', heq, eq_comm]
          | inr j => rfl
        | inr j =>
          cases b with
          | inl i => rfl
          | inr j' =>
            simp only [protMat]
            by_cases hj : j ∈ SY <;> by_cases hj' : j' ∈ SY <;> by_cases heq : j = j' <;>
              simp [hj, hj', heq, zVec, eq_comm]
  refine ⟨hsym, fun a => ?_⟩
  let αX : ℝ := 2 * (m : ℝ) * ((n : ℝ) - 2) / D_nm n m
  let αY : ℝ := (n : ℝ) * ((n : ℝ) - 1) / D_nm n m
  let β : ℝ := ((n : ℝ) - 1) / ((n : ℝ) * (m : ℝ) * (D_nm n m) ^ 2)
  let q : Option (Var n₀ m₀) → ℝ
    | none => 0
    | some (Sum.inl i) => if i ∈ SX then 2 * (m : ℝ) else 0
    | some (Sum.inr j) => if j ∈ SY then -(n : ℝ) else 0
  let projX : Option (Var n₀ m₀) → Option (Var n₀ m₀) → ℝ
    | some (Sum.inl i), some (Sum.inl i') =>
        if i ∈ SX ∧ i' ∈ SX then (if i = i' then (1 : ℝ) else 0) - 1 / (n : ℝ) else 0
    | _, _ => 0
  let projY : Option (Var n₀ m₀) → Option (Var n₀ m₀) → ℝ
    | some (Sum.inr j), some (Sum.inr j') =>
        if j ∈ SY ∧ j' ∈ SY then (if j = j' then (1 : ℝ) else 0) - 1 / (m : ℝ) else 0
    | _, _ => 0
  -- Exact entrywise decomposition `M = z z^T + α_X projX + α_Y projY + β q q^T`
  have hentry : ∀ u v, protMat SX SY u v =
      zVec SX SY u * zVec SX SY v + αX * projX u v + αY * projY u v + β * (q u * q v) := by
    intro u v
    cases u with
    | none => cases v <;> simp [protMat, zVec, projX, projY, q]
    | some u =>
      cases v with
      | none => simp [protMat, zVec, projX, projY, q]
      | some v =>
        cases u with
        | inl i =>
          cases v with
          | inl i' =>
            simp only [protMat, zVec, projX, projY, q, ← hn_def, ← hm_def]
            by_cases hi : i ∈ SX <;> by_cases hi' : i' ∈ SX
            · by_cases heq : i = i'
              · simp only [hi', and_self, heq, ↓reduceIte, mul_zero, add_zero]
                dsimp only [αX, β]
                unfold x_nm D_nm
                field_simp [hDne, hn_ne, hm_ne]
                ring
              · simp only [hi, hi', and_self, heq, ↓reduceIte, mul_zero, add_zero]
                dsimp only [αX, β]
                unfold x_nm D_nm
                field_simp [hDne, hn_ne, hm_ne]
                ring
            · simp [hi, hi']
            · simp [hi, hi']
            · simp [hi, hi']
          | inr j =>
            simp only [protMat, zVec, projX, projY, q, ← hn_def, ← hm_def]
            by_cases hi : i ∈ SX <;> by_cases hj : j ∈ SY
            · simp only [hi, hj, not_true_eq_false, ↓reduceIte, mul_zero, add_zero]
              dsimp only [β]
              unfold x_nm y_nm D_nm
              field_simp [hDne, hn_ne, hm_ne]
              ring
            · simp [hi, hj]
            · simp [hi, hj]
            · simp [hi, hj]
        | inr j =>
          cases v with
          | inl i =>
            simp only [protMat, zVec, projX, projY, q, ← hn_def, ← hm_def]
            by_cases hi : i ∈ SX <;> by_cases hj : j ∈ SY
            · simp only [hi, hj, not_true_eq_false, ↓reduceIte, mul_zero, add_zero]
              dsimp only [β]
              unfold x_nm y_nm D_nm
              field_simp [hDne, hn_ne, hm_ne]
              ring
            · simp [hi, hj]
            · simp [hi, hj]
            · simp [hi, hj]
          | inr j' =>
            simp only [protMat, zVec, projX, projY, q, ← hn_def, ← hm_def]
            by_cases hj : j ∈ SY <;> by_cases hj' : j' ∈ SY
            · by_cases heq : j = j'
              · simp only [hj', not_true_eq_false, and_self, heq, ↓reduceIte, mul_zero, add_zero]
                dsimp only [αY, β]
                unfold y_nm D_nm
                field_simp [hDne, hn_ne, hm_ne]
                ring
              · simp only [hj, hj', not_true_eq_false, and_self, heq, ↓reduceIte, mul_zero, add_zero]
                dsimp only [αY, β]
                unfold y_nm D_nm
                field_simp [hDne, hn_ne, hm_ne]
                ring
            · simp [hj, hj']
            · simp [hj, hj']
            · simp [hj, hj']
  have hsplit : ∑ u, ∑ v, a u * protMat SX SY u v * a v =
      (∑ u, ∑ v, a u * (zVec SX SY u * zVec SX SY v) * a v) +
      αX * (∑ u, ∑ v, a u * projX u v * a v) +
      αY * (∑ u, ∑ v, a u * projY u v * a v) +
      β * (∑ u, ∑ v, a u * (q u * q v) * a v) := by
    have hterm : ∀ u v, a u * protMat SX SY u v * a v =
        a u * (zVec SX SY u * zVec SX SY v) * a v +
        αX * (a u * projX u v * a v) +
        αY * (a u * projY u v * a v) +
        β * (a u * (q u * q v) * a v) := fun u v => by rw [hentry u v]; ring
    simp only [hterm, Finset.sum_add_distrib, ← Finset.mul_sum]
  rw [hsplit]
  have h1 : 0 ≤ ∑ u, ∑ v, a u * (zVec SX SY u * zVec SX SY v) * a v := by
    have hsq : ∑ u, ∑ v, a u * (zVec SX SY u * zVec SX SY v) * a v =
        (∑ u, a u * zVec SX SY u) ^ 2 := by
      rw [sq, Finset.sum_mul]
      refine Finset.sum_congr rfl fun u _ => ?_
      rw [Finset.mul_sum]
      exact Finset.sum_congr rfl fun v _ => by ring
    rw [hsq]; exact sq_nonneg _
  have h4 : 0 ≤ ∑ u, ∑ v, a u * (q u * q v) * a v := by
    have hsq : ∑ u, ∑ v, a u * (q u * q v) * a v = (∑ u, a u * q u) ^ 2 := by
      rw [sq, Finset.sum_mul]
      refine Finset.sum_congr rfl fun u _ => ?_
      rw [Finset.mul_sum]
      exact Finset.sum_congr rfl fun v _ => by ring
    rw [hsq]; exact sq_nonneg _
  have h2 : 0 ≤ ∑ u, ∑ v, a u * projX u v * a v := by
    have hred : ∑ u, ∑ v, a u * projX u v * a v =
        ∑ i ∈ SX, ∑ i' ∈ SX, a (some (Sum.inl i)) *
          ((if i = i' then (1 : ℝ) else 0) - 1 / (n : ℝ)) * a (some (Sum.inl i')) := by
      rw [Fintype.sum_option]
      simp only [projX, mul_zero, zero_mul, Finset.sum_const_zero, zero_add, Fintype.sum_sum_type,
        add_zero]
      have hinner : ∀ i : Fin n₀,
          ∑ v : Option (Var n₀ m₀), a (some (Sum.inl i)) * projX (some (Sum.inl i)) v * a v =
          if i ∈ SX then ∑ i' ∈ SX, a (some (Sum.inl i)) *
            ((if i = i' then (1 : ℝ) else 0) - 1 / (n : ℝ)) * a (some (Sum.inl i')) else 0 := by
        intro i
        rw [Fintype.sum_option]
        simp only [projX, mul_zero, zero_mul, zero_add, Fintype.sum_sum_type, Finset.sum_const_zero,
          add_zero]
        by_cases hi : i ∈ SX
        · simp only [hi, true_and, ↓reduceIte, mul_ite, ite_mul, mul_zero, zero_mul]
          rw [Finset.sum_ite_mem, Finset.univ_inter]
        · simp [hi]
      rw [Finset.sum_congr rfl (fun i _ => hinner i), Finset.sum_ite_mem, Finset.univ_inter]
    rw [hred]
    exact proj_quad_form_nonneg SX (by omega) (fun i => a (some (Sum.inl i)))
  have h3 : 0 ≤ ∑ u, ∑ v, a u * projY u v * a v := by
    have hred : ∑ u, ∑ v, a u * projY u v * a v =
        ∑ j ∈ SY, ∑ j' ∈ SY, a (some (Sum.inr j)) *
          ((if j = j' then (1 : ℝ) else 0) - 1 / (m : ℝ)) * a (some (Sum.inr j')) := by
      rw [Fintype.sum_option]
      simp only [projY, mul_zero, zero_mul, Finset.sum_const_zero, zero_add, Fintype.sum_sum_type]
      have hinner : ∀ j : Fin m₀,
          ∑ v : Option (Var n₀ m₀), a (some (Sum.inr j)) * projY (some (Sum.inr j)) v * a v =
          if j ∈ SY then ∑ j' ∈ SY, a (some (Sum.inr j)) *
            ((if j = j' then (1 : ℝ) else 0) - 1 / (m : ℝ)) * a (some (Sum.inr j')) else 0 := by
        intro j
        rw [Fintype.sum_option]
        simp only [projY, mul_zero, zero_mul, zero_add, Fintype.sum_sum_type, Finset.sum_const_zero]
        by_cases hj : j ∈ SY
        · simp only [hj, true_and, ↓reduceIte, mul_ite, ite_mul, mul_zero, zero_mul]
          rw [Finset.sum_ite_mem, Finset.univ_inter]
        · simp [hj]
      rw [Finset.sum_congr rfl (fun j _ => hinner j), Finset.sum_ite_mem, Finset.univ_inter]
    rw [hred]
    exact proj_quad_form_nonneg SY (by omega) (fun j => a (some (Sum.inr j)))
  have hαX : 0 ≤ αX := div_nonneg (by nlinarith) (le_of_lt hDpos)
  have hαY : 0 ≤ αY := div_nonneg (by nlinarith) (le_of_lt hDpos)
  have hβ : 0 ≤ β := div_nonneg (by linarith) (mul_nonneg (mul_nonneg (by linarith) (by linarith)) (sq_nonneg _))
  linarith [mul_nonneg hαX h2, mul_nonneg hαY h3, mul_nonneg hβ h4]

/-- **Inductive Claim (Part 1, `PROOF.md` §3):**
For all `r ≥ 0`, `S_X ⊆ [n₀]` with `|S_X| ≥ r + 3`, and `S_Y ⊆ [m₀]` with `|S_Y| ≥ r + 1`,
`z(S_X, S_Y) ∈ N_+^r(K_{I_{n₀, m₀}})`. -/
theorem zVec_mem_NPlusIter {n₀ m₀ : ℕ} (r : ℕ) :
    ∀ (SX : Finset (Fin n₀)) (SY : Finset (Fin m₀)),
      r + 3 ≤ SX.card → r + 1 ≤ SY.card →
      zVec SX SY ∈ NPlusIter r (homCone (I_nm n₀ m₀)) := by
  induction r with
  | zero =>
    intro SX SY hn hm
    exact zVec_mem_homCone SX SY hn hm
  | succ r ih =>
    intro SX SY hn hm
    set n := SX.card with hn_def
    set m := SY.card with hm_def
    have hK := isBoxCone_homCone_I_nm n₀ m₀
    have hKr := isBoxCone_NPlusIter hK r
    have hDpos : 0 < D_nm n m := D_nm_pos n m (by omega)
    have hDne : (m : ℝ) * (n : ℝ) * ((n : ℝ) - 1) + 1 ≠ 0 := D_nm_ne_zero n m (by omega)
    have hnR : (4 : ℝ) ≤ (n : ℝ) := by exact_mod_cast (show 4 ≤ n by omega)
    have hmR : (2 : ℝ) ≤ (m : ℝ) := by exact_mod_cast (show 2 ≤ m by omega)
    obtain ⟨hx_pos, hx_lt1⟩ := x_nm_bounds n m (by omega) (by omega)
    obtain ⟨hy_pos, hy_lt1⟩ := y_nm_bounds n m (by omega) (by omega)
    -- Case 1a helper: for `i* ∈ SX`, column `M e_{X_{i*}} ∈ N_+^r(K)` via explicit `{0,1}` average
    have hcol_X : ∀ iStar ∈ SX,
        (fun u => protMat SX SY u (some (Sum.inl iStar))) ∈ NPlusIter r (homCone (I_nm n₀ m₀)) := by
      intro iStar hiStar
      let aVec : Fin m₀ → Option (Var n₀ m₀) → ℝ := fun j0 u =>
        match u with
        | none => 1
        | some (Sum.inl i) => if i ∈ SX then 1 else 0
        | some (Sum.inr j) => if j = j0 then 0 else 1
      let bVec : Fin m₀ → Option (Var n₀ m₀) → ℝ := fun j0 u =>
        match u with
        | none => 1
        | some (Sum.inl i) => if i = iStar then 1 else 0
        | some (Sum.inr j) => if j = j0 then 0 else 1
      have ha_mem : ∀ j0 ∈ SY, aVec j0 ∈ NPlusIter r (homCone (I_nm n₀ m₀)) := by
        intro j0 _
        apply integral_mem_NPlusIter hK _ rfl (fun k => by
          cases k with
          | none => exact Or.inr rfl
          | some a => cases a <;> (dsimp only [aVec]; split_ifs <;> simp)) r
        rw [mem_homCone_I_nm_iff]
        refine ⟨by norm_num, fun a => ?_, ?_, fun i => ?_⟩
        · cases a <;> (dsimp only [aVec]; split_ifs <;> norm_num)
        · simp only [aVec, Finset.sum_ite_mem, Finset.univ_inter, Finset.sum_const, nsmul_eq_mul,
            mul_one, ← hn_def]
          linarith
        · have hsumY : ∑ j : Fin m₀, aVec j0 (some (Sum.inr j)) = (m₀ : ℝ) - 1 := by
            simp only [aVec]
            rw [Finset.sum_ite, Finset.sum_const_zero, zero_add, Finset.sum_const, nsmul_eq_mul,
              mul_one]
            have hf : (Finset.univ.filter (fun j : Fin m₀ => j ≠ j0)).card = m₀ - 1 := by
              have : Finset.univ.filter (fun j : Fin m₀ => j ≠ j0) = Finset.univ.erase j0 := by
                ext j; simp
              rw [this, Finset.card_erase_of_mem (Finset.mem_univ j0), Finset.card_fin]
            have hm0_pos : 1 ≤ m₀ := by
              have := Finset.card_le_univ SY; simp [Fintype.card_fin] at this; omega
            rw [hf, Nat.cast_sub hm0_pos, Nat.cast_one]
          rw [hsumY]
          simp only [aVec, mul_one]
          split_ifs <;> linarith
      have hb_mem : ∀ j0 ∈ SY, bVec j0 ∈ NPlusIter r (homCone (I_nm n₀ m₀)) := by
        intro j0 _
        apply integral_mem_NPlusIter hK _ rfl (fun k => by
          cases k with
          | none => exact Or.inr rfl
          | some a => cases a <;> (dsimp only [bVec]; split_ifs <;> simp)) r
        rw [mem_homCone_I_nm_iff]
        refine ⟨by norm_num, fun a => ?_, ?_, fun i => ?_⟩
        · cases a <;> (dsimp only [bVec]; split_ifs <;> norm_num)
        · simp only [bVec, Finset.sum_ite_eq', Finset.mem_univ, ↓reduceIte, le_refl]
        · have hsumY : ∑ j : Fin m₀, bVec j0 (some (Sum.inr j)) = (m₀ : ℝ) - 1 := by
            simp only [bVec]
            rw [Finset.sum_ite, Finset.sum_const_zero, zero_add, Finset.sum_const, nsmul_eq_mul,
              mul_one]
            have hf : (Finset.univ.filter (fun j : Fin m₀ => j ≠ j0)).card = m₀ - 1 := by
              have : Finset.univ.filter (fun j : Fin m₀ => j ≠ j0) = Finset.univ.erase j0 := by
                ext j; simp
              rw [this, Finset.card_erase_of_mem (Finset.mem_univ j0), Finset.card_fin]
            have hm0_pos : 1 ≤ m₀ := by
              have := Finset.card_le_univ SY; simp [Fintype.card_fin] at this; omega
            rw [hf, Nat.cast_sub hm0_pos, Nat.cast_one]
          rw [hsumY]
          simp only [bVec, mul_one]
          split_ifs <;> linarith
      let wa : ℝ := x_nm n m / ((m : ℝ) * ((n : ℝ) - 1))
      let wb : ℝ := x_nm n m * ((n : ℝ) - 2) / ((m : ℝ) * ((n : ℝ) - 1))
      have hwa : 0 ≤ wa := div_nonneg (le_of_lt hx_pos) (by nlinarith)
      have hwb : 0 ≤ wb := div_nonneg (mul_nonneg (le_of_lt hx_pos) (by linarith)) (by nlinarith)
      have hcomb := hKr.add_mem
        (hKr.sum_mem SY (fun _ => wa) aVec (fun _ _ => hwa) ha_mem)
        (hKr.sum_mem SY (fun _ => wb) bVec (fun _ _ => hwb) hb_mem)
      convert hcomb using 1
      funext u
      have hm_ne : (m : ℝ) ≠ 0 := by linarith
      have hn1_ne : (n : ℝ) - 1 ≠ 0 := by linarith
      cases u with
      | none =>
        simp only [protMat, zVec, hiStar, ↓reduceIte, aVec, bVec, mul_one, Finset.sum_const,
          nsmul_eq_mul, ← hn_def, ← hm_def]
        dsimp only [wa, wb]
        field_simp [hm_ne, hn1_ne]
        ring
      | some u =>
        cases u with
        | inl i =>
          simp only [protMat, aVec, bVec, ← hn_def, ← hm_def]
          by_cases hi : i ∈ SX
          · by_cases heq : i = iStar
            · simp only [hiStar, and_self, heq, ↓reduceIte, mul_one, Finset.sum_const,
                nsmul_eq_mul, ← hm_def]
              dsimp only [wa, wb]
              field_simp [hm_ne, hn1_ne]
              ring
            · simp only [hi, hiStar, and_self, heq, ↓reduceIte, mul_one, mul_zero,
                Finset.sum_const_zero, add_zero, Finset.sum_const, nsmul_eq_mul, ← hm_def]
              dsimp only [wa]
              unfold x_nm D_nm
              field_simp [hDne, hm_ne, hn1_ne]
          · have hne : i ≠ iStar := fun h => hi (h ▸ hiStar)
            simp [hi, hne]
        | inr j =>
          simp only [protMat, aVec, bVec, ← hn_def, ← hm_def]
          by_cases hj : j ∈ SY
          · simp only [hiStar, hj, not_true_eq_false, ↓reduceIte]
            have hsum_ind : ∀ c : ℝ,
                ∑ j0 ∈ SY, c * (if j = j0 then (0 : ℝ) else 1) = c * ((m : ℝ) - 1) := by
              intro c
              rw [← Finset.mul_sum, Finset.sum_ite, Finset.sum_const_zero, zero_add,
                Finset.sum_const, nsmul_eq_mul, mul_one]
              have hf : (SY.filter (fun j0 => j ≠ j0)).card = m - 1 := by
                have : SY.filter (fun j0 => j ≠ j0) = SY.erase j := by
                  ext j0; simp [eq_comm, and_comm]
                rw [this, Finset.card_erase_of_mem hj]
              rw [hf, Nat.cast_sub (by omega : 1 ≤ m), Nat.cast_one]
            rw [hsum_ind wa, hsum_ind wb]
            dsimp only [wa, wb]
            unfold x_nm D_nm
            field_simp [hDne, hm_ne, hn1_ne]
            ring
          · simp only [hiStar, hj, not_true_eq_false, not_false_eq_true, ↓reduceIte]
            have hne : ∀ j0 ∈ SY, j ≠ j0 := fun j0 hj0 h => hj (h ▸ hj0)
            have hsum_all : ∀ c : ℝ,
                ∑ j0 ∈ SY, c * (if j = j0 then (0 : ℝ) else 1) = (m : ℝ) * c := by
              intro c
              have h1 : ∀ j0 ∈ SY, c * (if j = j0 then (0 : ℝ) else 1) = c := fun j0 hj0 => by
                simp only [hne j0 hj0, ↓reduceIte, mul_one]
              rw [Finset.sum_congr rfl h1, Finset.sum_const, nsmul_eq_mul]
            rw [hsum_all wa, hsum_all wb]
            dsimp only [wa, wb]
            field_simp [hm_ne, hn1_ne]
            ring
    -- Case 1b helper: for `i* ∈ SX`, `M (e_0 - e_{X_{i*}}) = (1 - x) z(SX \ {i*}, SY)`
    have hdiff_X : ∀ iStar ∈ SX,
        (fun u => protMat SX SY u none - protMat SX SY u (some (Sum.inl iStar))) ∈
          NPlusIter r (homCone (I_nm n₀ m₀)) := by
      intro iStar hiStar
      let SX' := SX.erase iStar
      have hcard' : SX'.card = n - 1 := Finset.card_erase_of_mem hiStar
      have hIH := ih SX' SY (by omega) (by omega)
      have hscaled := hKr.smul_mem (le_of_lt (show 0 < 1 - x_nm n m by linarith)) hIH
      convert hscaled using 1
      funext u
      have hD'ne : (m : ℝ) * ((n : ℝ) - 1) * (((n : ℝ) - 1) - 1) + 1 ≠ 0 := by
        have h := D_nm_ne_zero (n - 1) m (by omega)
        unfold D_nm at h
        rw [Nat.cast_sub (by omega : 1 ≤ n), Nat.cast_one] at h
        exact h
      have hn1cast : ((n - 1 : ℕ) : ℝ) = (n : ℝ) - 1 := by
        rw [Nat.cast_sub (by omega : 1 ≤ n), Nat.cast_one]
      have h1mx : 1 - x_nm n m = D_nm (n - 1) m / D_nm n m := by
        unfold x_nm D_nm
        rw [hn1cast]
        field_simp [hDne]
        ring
      cases u with
      | none =>
        simp [protMat, zVec, hiStar, ← hn_def, ← hm_def]
      | some u =>
        cases u with
        | inl i =>
          simp only [protMat, zVec, ← hn_def, ← hm_def]
          by_cases hi : i ∈ SX
          · by_cases heq : i = iStar
            · subst heq
              have hnot : i ∉ SX' := Finset.notMem_erase i SX
              simp [hi, hnot]
            · have hmem' : i ∈ SX' := Finset.mem_erase.mpr ⟨heq, hi⟩
              simp only [hi, hiStar, and_self, heq, hmem', hcard', ↓reduceIte]
              rw [h1mx]
              unfold x_nm D_nm
              rw [hn1cast]
              field_simp [hDne, hD'ne]
          · have hnot : i ∉ SX' := fun h => hi (Finset.mem_of_mem_erase h)
            simp [hi, hnot]
        | inr j =>
          simp only [protMat, zVec, ← hn_def, ← hm_def]
          by_cases hj : j ∈ SY
          · simp only [hiStar, hj, not_true_eq_false, hcard', ↓reduceIte]
            rw [h1mx]
            unfold y_nm D_nm
            rw [hn1cast]
            field_simp [hDne, hD'ne]
            ring
          · simp [hiStar, hj]
    -- Case 2a helper: for `j* ∈ SY`, `M e_{Y_{j*}} = y * z(SX, SY \ {j*})`
    have hcol_Y : ∀ jStar ∈ SY,
        (fun u => protMat SX SY u (some (Sum.inr jStar))) ∈ NPlusIter r (homCone (I_nm n₀ m₀)) := by
      intro jStar hjStar
      let SY' := SY.erase jStar
      have hcard' : SY'.card = m - 1 := Finset.card_erase_of_mem hjStar
      have hIH := ih SX SY' (by omega) (by omega)
      have hscaled := hKr.smul_mem (le_of_lt hy_pos) hIH
      convert hscaled using 1
      funext u
      have hD'ne : ((m : ℝ) - 1) * (n : ℝ) * ((n : ℝ) - 1) + 1 ≠ 0 := by
        have h := D_nm_ne_zero n (m - 1) (by omega)
        unfold D_nm at h
        rw [Nat.cast_sub (by omega : 1 ≤ m), Nat.cast_one] at h
        exact h
      have hm1cast : ((m - 1 : ℕ) : ℝ) = (m : ℝ) - 1 := by
        rw [Nat.cast_sub (by omega : 1 ≤ m), Nat.cast_one]
      have hy_eq : y_nm n m = D_nm n (m - 1) / D_nm n m := by
        unfold y_nm D_nm
        rw [hm1cast]
      cases u with
      | none =>
        simp [protMat, zVec, hjStar, ← hn_def, ← hm_def]
      | some u =>
        cases u with
        | inl i =>
          simp only [protMat, zVec, ← hn_def, ← hm_def]
          by_cases hi : i ∈ SX
          · simp only [hi, hjStar, not_true_eq_false, hcard', ↓reduceIte]
            rw [hy_eq]
            unfold x_nm D_nm
            rw [hm1cast]
            field_simp [hDne, hD'ne]
          · simp [hi]
        | inr j =>
          simp only [protMat, zVec, ← hn_def, ← hm_def]
          by_cases hj : j ∈ SY
          · by_cases heq : j = jStar
            · subst heq
              have hnot : j ∉ SY' := Finset.notMem_erase j SY
              simp [hj, hnot]
            · have hmem' : j ∈ SY' := Finset.mem_erase.mpr ⟨heq, hj⟩
              simp only [hj, hjStar, not_true_eq_false, heq, hmem', hcard', ↓reduceIte]
              rw [hy_eq]
              unfold y_nm D_nm
              rw [hm1cast]
              field_simp [hDne, hD'ne]
              ring
          · have hnot : j ∉ SY' := fun h => hj (Finset.mem_of_mem_erase h)
            simp [hj, hjStar, hnot]
    -- Case 2b helper: for `j* ∈ SY`, `M (e_0 - e_{Y_{j*}}) ∈ N_+^r(K)` via ordered pairs in `SX.offDiag`
    have hdiff_Y : ∀ jStar ∈ SY,
        (fun u => protMat SX SY u none - protMat SX SY u (some (Sum.inr jStar))) ∈
          NPlusIter r (homCone (I_nm n₀ m₀)) := by
      intro jStar hjStar
      let cVec : (Fin n₀ × Fin n₀) → Option (Var n₀ m₀) → ℝ := fun ab u =>
        match u with
        | none => 1
        | some (Sum.inl i) => if i = ab.1 ∨ i = ab.2 then 1 else 0
        | some (Sum.inr j) => if j = jStar then 0 else 1
      have hc_mem : ∀ ab ∈ SX.offDiag, cVec ab ∈ NPlusIter r (homCone (I_nm n₀ m₀)) := by
        intro ab hab
        have hne : ab.1 ≠ ab.2 := (Finset.mem_offDiag.mp hab).2.2
        apply integral_mem_NPlusIter hK _ rfl (fun k => by
          cases k with
          | none => exact Or.inr rfl
          | some a => cases a <;> (dsimp only [cVec]; split_ifs <;> simp)) r
        rw [mem_homCone_I_nm_iff]
        refine ⟨by norm_num, fun a => ?_, ?_, fun i => ?_⟩
        · cases a <;> (dsimp only [cVec]; split_ifs <;> norm_num)
        · have hsumX : ∑ i : Fin n₀, cVec ab (some (Sum.inl i)) = 2 := by
            simp only [cVec]
            rw [Finset.sum_ite, Finset.sum_const_zero, add_zero, Finset.sum_const, nsmul_eq_mul,
              mul_one]
            have hf : Finset.univ.filter (fun i : Fin n₀ => i = ab.1 ∨ i = ab.2) = {ab.1, ab.2} := by
              ext i; simp
            rw [hf, Finset.card_pair hne]
            norm_num
          rw [hsumX]
          norm_num
        · have hsumY : ∑ j : Fin m₀, cVec ab (some (Sum.inr j)) = (m₀ : ℝ) - 1 := by
            simp only [cVec]
            rw [Finset.sum_ite, Finset.sum_const_zero, zero_add, Finset.sum_const, nsmul_eq_mul,
              mul_one]
            have hf : (Finset.univ.filter (fun j : Fin m₀ => j ≠ jStar)).card = m₀ - 1 := by
              have : Finset.univ.filter (fun j : Fin m₀ => j ≠ jStar) = Finset.univ.erase jStar := by
                ext j; simp
              rw [this, Finset.card_erase_of_mem (Finset.mem_univ jStar), Finset.card_fin]
            have hm0_pos : 1 ≤ m₀ := by
              have := Finset.card_le_univ SY; simp [Fintype.card_fin] at this; omega
            rw [hf, Nat.cast_sub hm0_pos, Nat.cast_one]
          rw [hsumY]
          simp only [cVec, mul_one]
          split_ifs <;> linarith
      let wc : ℝ := 1 / D_nm n m
      have hwc : 0 ≤ wc := div_nonneg zero_le_one (le_of_lt hDpos)
      have hcomb := hKr.sum_mem SX.offDiag (fun _ => wc) cVec (fun _ _ => hwc) hc_mem
      convert hcomb using 1
      funext u
      have hoff_card : (SX.offDiag.card : ℝ) = (n : ℝ) * ((n : ℝ) - 1) := by
        have h1 : SX.offDiag.card = n * n - n := by
          rw [Finset.offDiag_card]
        have h2 : n * n - n = n * (n - 1) := by
          rw [Nat.mul_sub_left_distrib, mul_one]
        rw [h1, h2, Nat.cast_mul, Nat.cast_sub (by omega : 1 ≤ n), Nat.cast_one]
      have h1my : 1 - y_nm n m = (n : ℝ) * ((n : ℝ) - 1) / D_nm n m := by
        unfold y_nm D_nm
        field_simp [hDne]
        ring
      cases u with
      | none =>
        simp only [protMat, zVec, hjStar, ↓reduceIte, cVec, mul_one, Finset.sum_const, nsmul_eq_mul,
          ← hn_def, ← hm_def]
        rw [h1my, hoff_card]
        dsimp only [wc]
        ring
      | some u =>
        cases u with
        | inl i =>
          simp only [protMat, zVec, cVec, ← hn_def, ← hm_def]
          by_cases hi : i ∈ SX
          · simp only [hi, hjStar, not_true_eq_false, ↓reduceIte]
            rw [← Finset.mul_sum, Finset.sum_ite, Finset.sum_const_zero, add_zero,
              Finset.sum_const, nsmul_eq_mul, mul_one]
            have hfcard : (SX.offDiag.filter (fun ab => i = ab.1 ∨ i = ab.2)).card = 2 * (n - 1) := by
              let A := (SX.erase i).image (fun b => (i, b))
              let B := (SX.erase i).image (fun a => (a, i))
              have hEq : SX.offDiag.filter (fun ab => i = ab.1 ∨ i = ab.2) = A ∪ B := by
                ext ⟨a, b⟩
                simp only [A, B, Finset.mem_filter, Finset.mem_offDiag, Finset.mem_union,
                  Finset.mem_image, Finset.mem_erase]
                constructor
                · rintro ⟨⟨ha, hb, hab⟩, rfl | rfl⟩
                  · exact Or.inl ⟨b, ⟨hab.symm, hb⟩, rfl⟩
                  · exact Or.inr ⟨a, ⟨hab, ha⟩, rfl⟩
                · rintro (⟨b', ⟨hb'ne, hb'⟩, h⟩ | ⟨a', ⟨ha'ne, ha'⟩, h⟩)
                  · rcases Prod.mk.inj h with ⟨rfl, rfl⟩
                    exact ⟨⟨hi, hb', hb'ne.symm⟩, Or.inl rfl⟩
                  · rcases Prod.mk.inj h with ⟨rfl, rfl⟩
                    exact ⟨⟨ha', hi, ha'ne⟩, Or.inr rfl⟩
              have hdisj : Disjoint A B := by
                rw [Finset.disjoint_left]
                intro ab hA hB
                simp only [A, B, Finset.mem_image, Finset.mem_erase] at hA hB
                obtain ⟨b', ⟨hb'ne, _⟩, rfl⟩ := hA
                obtain ⟨a', ⟨ha'ne, _⟩, h⟩ := hB
                rcases Prod.mk.inj h with ⟨_, h2⟩
                exact hb'ne h2.symm
              have hA : A.card = n - 1 := by
                rw [Finset.card_image_of_injective _ (fun _ _ h => (Prod.mk.inj h).2),
                  Finset.card_erase_of_mem hi]
              have hB : B.card = n - 1 := by
                rw [Finset.card_image_of_injective _ (fun _ _ h => (Prod.mk.inj h).1),
                  Finset.card_erase_of_mem hi]
              rw [hEq, Finset.card_union_of_disjoint hdisj, hA, hB]
              omega
            rw [hfcard, Nat.cast_mul, Nat.cast_ofNat, Nat.cast_sub (by omega : 1 ≤ n), Nat.cast_one]
            dsimp only [wc]
            unfold x_nm D_nm
            field_simp [hDne]
            ring
          · simp only [hi, not_false_eq_true, ↓reduceIte, sub_self]
            symm
            apply Finset.sum_eq_zero
            intro ab hab
            have hmem := Finset.mem_offDiag.mp hab
            have hnot : ¬ (i = ab.1 ∨ i = ab.2) := by
              rintro (rfl | rfl)
              · exact hi hmem.1
              · exact hi hmem.2.1
            simp [hnot]
        | inr j =>
          simp only [protMat, zVec, cVec, ← hn_def, ← hm_def]
          by_cases hj : j ∈ SY
          · by_cases heq : j = jStar
            · subst heq; simp [hj]
            · simp only [hj, hjStar, not_true_eq_false, heq, ↓reduceIte, mul_one,
                Finset.sum_const, nsmul_eq_mul]
              rw [hoff_card]
              dsimp only [wc]
              have h2 : y_nm n m - (2 * y_nm n m - 1) = 1 - y_nm n m := by ring
              rw [h2, h1my]
              ring
          · have hne : j ≠ jStar := fun h => hj (h ▸ hjStar)
            simp only [hj, hjStar, not_false_eq_true, hne, ↓reduceIte, mul_one,
              Finset.sum_const, nsmul_eq_mul]
            rw [hoff_card]
            dsimp only [wc]
            rw [h1my]
            ring
    -- Also `z = M e_0 ∈ N_+^r(K)` by adding `M e_{X_{i*}}` and `M (e_0 - e_{X_{i*}})`
    have hz_mem_prev : zVec SX SY ∈ NPlusIter r (homCone (I_nm n₀ m₀)) := by
      have hneSX : SX.Nonempty := Finset.card_pos.mp (by omega)
      obtain ⟨iStar, hiStar⟩ := hneSX
      have hadd := hKr.add_mem (hcol_X iStar hiStar) (hdiff_X iStar hiStar)
      convert hadd using 1
      funext u
      simp only [protMat]
      cases u <;> ring
    -- Assemble the `LS_+` protection matrix `protMat SX SY`
    refine ⟨protMat SX SY, ?_⟩
    exact {
      psd := protMat_isPSD SX SY (by omega) (by omega)
      col_zero := fun k => by cases k <;> rfl
      diag_eq := fun k => by
        cases k with
        | none => rfl
        | some a =>
          cases a with
          | inl i =>
            simp only [protMat, zVec]
            by_cases hi : i ∈ SX <;> simp [hi]
          | inr j =>
            simp only [protMat, zVec]
            by_cases hj : j ∈ SY <;> simp [hj]
      col_mem := fun k => by
        cases k with
        | none =>
          convert hz_mem_prev using 1
          funext u; cases u <;> rfl
        | some a =>
          cases a with
          | inl i =>
            by_cases hi : i ∈ SX
            · exact hcol_X i hi
            · convert hKr.zero_mem using 1
              funext u
              cases u with
              | none => simp [protMat, zVec, hi]
              | some u => cases u <;> simp [protMat, hi]
          | inr j =>
            by_cases hj : j ∈ SY
            · exact hcol_Y j hj
            · convert hz_mem_prev using 1
              funext u
              cases u with
              | none => simp [protMat, zVec, hj]
              | some u =>
                cases u with
                | inl i =>
                  by_cases hi : i ∈ SX <;> simp [protMat, zVec, hi, hj]
                | inr j' =>
                  by_cases hj' : j' ∈ SY <;> simp [protMat, zVec, hj, hj']
      diff_mem := fun k => by
        cases k with
        | none =>
          convert hKr.zero_mem using 1
          funext u; ring
        | some a =>
          cases a with
          | inl i =>
            by_cases hi : i ∈ SX
            · exact hdiff_X i hi
            · convert hz_mem_prev using 1
              funext u
              cases u with
              | none => simp [protMat, zVec, hi]
              | some u => cases u <;> simp [protMat, zVec, hi]
          | inr j =>
            by_cases hj : j ∈ SY
            · exact hdiff_Y j hj
            · convert hKr.zero_mem using 1
              funext u
              cases u with
              | none => simp [protMat, zVec, hj]
              | some u =>
                cases u with
                | inl i =>
                  by_cases hi : i ∈ SX <;> simp [protMat, zVec, hi, hj]
                | inr j' =>
                  by_cases hj' : j' ∈ SY <;> simp [protMat, zVec, hj, hj']
      zero_pin := fun k hk u => by
        cases k with
        | none => simp [zVec] at hk
        | some a =>
          cases a with
          | inl i =>
            have hi : i ∉ SX := by
              intro hmem
              simp [zVec, hmem, ← hn_def, ← hm_def] at hk
              linarith
            cases u with
            | none => simp [protMat, zVec, hi]
            | some u => cases u <;> simp [protMat, hi]
          | inr j =>
            exfalso
            simp only [zVec, ← hn_def, ← hm_def] at hk
            split_ifs at hk <;> linarith
      one_pin := fun k hk u => by
        cases k with
        | none => cases u <;> rfl
        | some a =>
          cases a with
          | inl i =>
            exfalso
            simp only [zVec, ← hn_def, ← hm_def] at hk
            split_ifs at hk <;> linarith
          | inr j =>
            have hj : j ∉ SY := by
              intro hmem
              simp [zVec, hmem, ← hn_def, ← hm_def] at hk
              linarith
            cases u with
            | none => simp [protMat, zVec, hj]
            | some u =>
              cases u with
              | inl i =>
                by_cases hi : i ∈ SX <;> simp [protMat, zVec, hi, hj]
              | inr j' =>
                by_cases hj' : j' ∈ SY <;> simp [protMat, zVec, hj, hj']
    }

/-- **Part 1a:** `(1, p_{n,m}) ∈ N_+^r(K_{I_{n,m}})` for all `r ≥ 0`, `m ≥ r + 1`, `n ≥ r + 3`. -/
theorem point_mem_NPlusIter (r n m : ℕ) (hn : r + 3 ≤ n) (hm : r + 1 ≤ m) :
    liftPoint (p_nm n m) ∈ NPlusIter r (homCone (I_nm n m)) := by
  rw [← zVec_univ]
  exact zVec_mem_NPlusIter r Finset.univ Finset.univ (by simpa) (by simpa)

/-- **Part 1b (`LS_+`-Rank Lower Bound for Deriving `C ≥ 0`):**
No syntactic `LS_+` derivation from `I_{n,m}` of rank `≤ r` can derive `C ≥ 0`. -/
theorem no_lsPlus_deriv_targetC (r n m : ℕ) (hn : r + 3 ≤ n) (hm : r + 1 ≤ m) :
    ¬ LSPlusDeriv (I_nm n m) r (targetC n m) := by
  intro hd
  have hnonneg := hd.sound (liftPoint (p_nm n m)) (point_mem_NPlusIter r n m hn hm)
  have hneg := homEval_targetC_p_nm_neg n m (by omega)
  linarith

/-- **Part 1c (`LS_+`-Rank Lower Bound for Point Elimination):**
No syntactic `LS_+` derivation from `I_{n,m}` of rank `≤ r` can derive any inequality eliminating
`p_{n,m}`. -/
theorem no_lsPlus_elim_p_nm (r n m : ℕ) (hn : r + 3 ≤ n) (hm : r + 1 ≤ m)
    (h : AffIneq (Var n m)) (helim : homEval h (liftPoint (p_nm n m)) < 0) :
    ¬ LSPlusDeriv (I_nm n m) r h := by
  intro hd
  have hnonneg := hd.sound (liftPoint (p_nm n m)) (point_mem_NPlusIter r n m hn hm)
  linarith

/-! ### 5. Part 2: Rank-1 Non-Commutative `LS_0` Deduction Refutation -/

private lemma listSum_const {ι : Type*} (qs : List (NCQuad ι)) :
    (NCQuad.listSum qs).const = (qs.map NCQuad.const).sum := by
  induction qs with
  | nil => rfl
  | cons q qs ih => simp [NCQuad.listSum, NCQuad.add, ih]

private lemma listSum_lin {ι : Type*} (qs : List (NCQuad ι)) (a : ι) :
    (NCQuad.listSum qs).lin a = (qs.map (fun q => q.lin a)).sum := by
  induction qs with
  | nil => rfl
  | cons q qs ih => simp [NCQuad.listSum, NCQuad.add, ih]

private lemma listSum_quad {ι : Type*} (qs : List (NCQuad ι)) (a b : ι) :
    (NCQuad.listSum qs).quad a b = (qs.map (fun q => q.quad a b)).sum := by
  induction qs with
  | nil => rfl
  | cons q qs ih => simp [NCQuad.listSum, NCQuad.add, ih]

private lemma list_finRange_map_sum {n : ℕ} (f : Fin n → ℝ) :
    ((List.finRange n).map f).sum = ∑ i : Fin n, f i :=
  (Fin.sum_univ_def f).symm

/-- **Part 2 (Rank-1 Non-Commutative `LS_0` Deduction Refutation):**
For all `n ≥ 1`, `m ≥ 0`, and every real `ε > 0`, the system
`I_{n,m} ∪ {∑_j Y_j - (m - 1) - ε ≥ 0}` has a **rank-1** non-commutative `N_0`-cut refutation
(deriving `-1 ≥ 0`, i.e., `0 ≥ 1`). -/
theorem rank1_ls0_deduction_refutation (n m : ℕ) (hn : 1 ≤ n) (ε : ℝ) (hε : 0 < ε) :
    Nonempty (N0CutWitness (I_nm n m ∪ {ineqNegC n m ε}) (botIneq (Var n m))) := by
  have hinv_nn : 0 ≤ 1 / ε := div_nonneg zero_le_one (le_of_lt hε)
  have hε_ne : ε ≠ 0 := ne_of_gt hε
  let x0 : Var n m := Sum.inl ⟨0, by omega⟩
  let clauseTerms : List (LiftedTerm (Var n m)) :=
    (List.finRange n).map fun i =>
      ⟨ineqClause n m i, Sum.inl i, true, 1 / ε, hinv_nn⟩
  let negCTerms : List (LiftedTerm (Var n m)) :=
    (List.finRange n).map fun i =>
      ⟨ineqNegC n m ε, Sum.inl i, true, 1 / ε, hinv_nn⟩
  let orTermPos : LiftedTerm (Var n m) := ⟨ineqOr n m, x0, true, 1, zero_le_one⟩
  let orTermNeg : LiftedTerm (Var n m) := ⟨ineqOr n m, x0, false, 1, zero_le_one⟩
  let terms : List (LiftedTerm (Var n m)) := clauseTerms ++ negCTerms ++ [orTermPos, orTermNeg]
  let lam : Var n m → ℝ
    | Sum.inl _ => 1 / ε
    | Sum.inr _ => 0
  refine ⟨⟨terms, ?_, lam, ?_⟩⟩
  · intro t ht
    simp only [terms, List.mem_append, List.mem_cons, List.not_mem_nil, or_false,
      clauseTerms, negCTerms, List.mem_map] at ht
    rcases ht with (⟨i, _, rfl⟩ | ⟨i, _, rfl⟩) | rfl | rfl
    · exact Or.inl (Or.inr (Or.inl ⟨i, rfl⟩))
    · exact Or.inr rfl
    · exact Or.inl (Or.inl rfl)
    · exact Or.inl (Or.inl rfl)
  · ext
    · -- Constant term: `-1`
      simp only [NCQuad.ofAff, botIneq, NCQuad.add, NCQuad.sumSqSub, listSum_const, List.map_map,
        terms, List.map_append, List.sum_append, clauseTerms, negCTerms, orTermPos, orTermNeg,
        Function.comp_def, LiftedTerm.toNCQuad, NCQuad.smul, NCQuad.mulVar, NCQuad.mulOneSubVar,
        ineqOr, ↓reduceIte, Bool.false_eq_true, mul_zero, one_mul, List.map_cons, List.map_nil,
        List.sum_cons, List.sum_nil, add_zero, list_finRange_map_sum, Finset.sum_const_zero,
        zero_add]
    · -- Linear term at `a : Var n m`: `0`
      rename_i a
      simp only [NCQuad.ofAff, botIneq, NCQuad.add, NCQuad.sumSqSub, listSum_lin, List.map_map,
        terms, List.map_append, List.sum_append, clauseTerms, negCTerms, orTermPos, orTermNeg,
        Function.comp_def, LiftedTerm.toNCQuad, NCQuad.smul, NCQuad.mulVar, NCQuad.mulOneSubVar,
        ↓reduceIte, Bool.false_eq_true, List.map_cons, List.map_nil, List.sum_cons, List.sum_nil,
        add_zero, list_finRange_map_sum]
      cases a with
      | inl i =>
        simp only [ineqClause, ineqNegC, ineqOr, lam, Sum.inl.injEq, mul_ite, mul_zero, one_mul,
          Finset.sum_ite_eq, Finset.mem_univ, ↓reduceIte]
        field_simp [hε_ne]
        ring
      | inr j =>
        simp [ineqOr, lam, x0]
    · -- Non-commutative quadratic term at `(a, b)`: `0`
      rename_i a b
      simp only [NCQuad.ofAff, botIneq, NCQuad.add, NCQuad.sumSqSub, listSum_quad, List.map_map,
        terms, List.map_append, List.sum_append, clauseTerms, negCTerms, orTermPos, orTermNeg,
        Function.comp_def, LiftedTerm.toNCQuad, NCQuad.smul, NCQuad.mulVar, NCQuad.mulOneSubVar,
        ↓reduceIte, Bool.false_eq_true, List.map_cons, List.map_nil, List.sum_cons, List.sum_nil,
        add_zero, list_finRange_map_sum]
      cases b with
      | inl k =>
        cases a with
        | inl i =>
          simp only [ineqClause, ineqNegC, ineqOr, lam, Sum.inl.injEq, mul_ite, mul_zero, one_mul,
            Finset.sum_ite_eq, Finset.mem_univ, ↓reduceIte, add_zero]
          split_ifs <;> ring
        | inr j =>
          simp only [ineqClause, ineqNegC, ineqOr, lam, Sum.inl.injEq, mul_ite, mul_zero, one_mul,
            Finset.sum_ite_eq, Finset.mem_univ, ↓reduceIte, reduceCtorEq]
          ring
      | inr j =>
        cases a <;> simp [lam, x0]

/-- **Part 2 Corollary:** Rank-1 `LS_+` deduction refutation for every `ε > 0`. -/
theorem rank1_lsPlus_deduction_refutation (n m : ℕ) (hn : 1 ≤ n) (ε : ℝ) (hε : 0 < ε) :
    LSPlusDeriv (I_nm n m ∪ {ineqNegC n m ε}) 1 (botIneq (Var n m)) := by
  obtain ⟨w⟩ := rank1_ls0_deduction_refutation n m hn ε hε
  exact .cut (fun g hg => .init hg) ⟨w.toNPlusCut⟩

/-! ### 6. Part 3: Polynomial Tree-Like Non-Commutative `LS_0` Derivation of `C ≥ 0` -/

/-- Intermediate inequalities `H_k := C + ∑_{i ≥ k} X_i ≥ 0` for `0 ≤ k ≤ n` (`PROOF.md` §5;
0-indexed so `H_0 = C + ∑_{i=0}^{n-1} X_i` and `H_n = C`). -/
def ineqH (n m k : ℕ) : AffIneq (Var n m)
  | none => (m : ℝ) - 1
  | some (Sum.inl i) => if k ≤ i.val then 1 else 0
  | some (Sum.inr _) => -1

lemma ineqH_n_eq_targetC (n m : ℕ) : ineqH n m n = targetC n m := by
  funext u
  cases u with
  | none => rfl
  | some a =>
    cases a with
    | inl i =>
      have hnot : ¬ (n ≤ i.val) := Nat.not_le.mpr i.isLt
      simp [ineqH, targetC, hnot]
    | inr j => rfl

lemma ineqH_coeff_bound (n m k : ℕ) (hm : 1 ≤ m) (u : Option (Var n m)) :
    |ineqH n m k u| ≤ max (1 : ℝ) ((m : ℝ) - 1) := by
  have hm1 : (0 : ℝ) ≤ (m : ℝ) - 1 := by
    have : (1 : ℝ) ≤ (m : ℝ) := by exact_mod_cast hm
    linarith
  cases u with
  | none =>
    simp only [ineqH, abs_of_nonneg hm1]
    exact le_max_right _ _
  | some a =>
    cases a with
    | inl i =>
      simp only [ineqH]
      split_ifs <;> simp
    | inr j =>
      simp [ineqH]

/-- Node 0 non-commutative `N_0`-cut deriving `H_0` from `g_or` and `1 - Y_j` (`2(m + 1)` terms). -/
def node0Cut (n m : ℕ) (hn : 1 ≤ n) : N0CutWitness (I_nm n m) (ineqH n m 0) :=
  let x0 : Var n m := Sum.inl ⟨0, by omega⟩
  let orPos : LiftedTerm (Var n m) := ⟨ineqOr n m, x0, true, 1, zero_le_one⟩
  let orNeg : LiftedTerm (Var n m) := ⟨ineqOr n m, x0, false, 1, zero_le_one⟩
  let yPos : List (LiftedTerm (Var n m)) :=
    (List.finRange m).map fun j => ⟨ineqBoxHi (Sum.inr j), x0, true, 1, zero_le_one⟩
  let yNeg : List (LiftedTerm (Var n m)) :=
    (List.finRange m).map fun j => ⟨ineqBoxHi (Sum.inr j), x0, false, 1, zero_le_one⟩
  { terms := [orPos, orNeg] ++ yPos ++ yNeg
    terms_mem := by
      intro t ht
      simp only [List.mem_append, List.mem_cons, List.not_mem_nil, or_false,
        yPos, yNeg, List.mem_map] at ht
      rcases ht with ((rfl | rfl) | ⟨j, _, rfl⟩) | ⟨j, _, rfl⟩
      · exact Or.inl rfl
      · exact Or.inl rfl
      · exact Or.inr (Or.inr (Or.inr ⟨Sum.inr j, rfl⟩))
      · exact Or.inr (Or.inr (Or.inr ⟨Sum.inr j, rfl⟩))
    lam := fun _ => 0
    exact_nc := by
      ext
      · simp only [NCQuad.ofAff, ineqH, NCQuad.add, NCQuad.sumSqSub, listSum_const, List.map_map,
          List.map_append, List.sum_append, orPos, orNeg, yPos, yNeg, List.map_cons, List.map_nil,
          List.sum_cons, List.sum_nil, add_zero, Function.comp_def, LiftedTerm.toNCQuad,
          NCQuad.smul, NCQuad.mulVar, NCQuad.mulOneSubVar, ineqOr, ineqBoxHi, ↓reduceIte,
          Bool.false_eq_true, one_mul, mul_zero, list_finRange_map_sum, Finset.sum_const_zero,
          Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
        ring
      · rename_i a
        simp only [NCQuad.ofAff, ineqH, NCQuad.add, NCQuad.sumSqSub, listSum_lin, List.map_map,
          List.map_append, List.sum_append, orPos, orNeg, yPos, yNeg, List.map_cons, List.map_nil,
          List.sum_cons, List.sum_nil, add_zero, neg_zero, Function.comp_def, LiftedTerm.toNCQuad,
          NCQuad.smul, NCQuad.mulVar, NCQuad.mulOneSubVar, ↓reduceIte, Bool.false_eq_true, one_mul,
          list_finRange_map_sum]
        cases a with
        | inl i =>
          simp only [ineqOr, ineqBoxHi, zero_le, ↓reduceIte, x0, Sum.inl.injEq, reduceCtorEq,
            Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
          split_ifs <;> ring
        | inr j =>
          simp only [ineqOr, ineqBoxHi, x0, reduceCtorEq, ↓reduceIte, sub_zero,
            Finset.sum_const_zero, Sum.inr.injEq, Finset.sum_ite_eq, Finset.mem_univ, zero_add]
      · rename_i a b
        simp only [NCQuad.ofAff, ineqH, NCQuad.add, NCQuad.sumSqSub, listSum_quad, List.map_map,
          List.map_append, List.sum_append, orPos, orNeg, yPos, yNeg, List.map_cons, List.map_nil,
          List.sum_cons, List.sum_nil, add_zero, ite_self, Function.comp_def, LiftedTerm.toNCQuad,
          NCQuad.smul, NCQuad.mulVar, NCQuad.mulOneSubVar, ↓reduceIte, Bool.false_eq_true, one_mul,
          list_finRange_map_sum, Finset.sum_neg_distrib]
        ring }

/-- Node `k + 1` non-commutative `N_0`-cut deriving `H_{k+1}` from `H_k` (used strictly once),
`g_k`, and `X_i` (`i > k`), with `λ_{X_k} = 2` (`n - k + 1` lifted terms). -/
def nodeStepCut (n m k : ℕ) (hk : k < n) :
    N0CutWitness ({ineqH n m k} ∪ I_nm n m) (ineqH n m (k + 1)) :=
  let xk : Var n m := Sum.inl ⟨k, hk⟩
  let hPrevTerm : LiftedTerm (Var n m) := ⟨ineqH n m k, xk, false, 1, zero_le_one⟩
  let clauseTerm : LiftedTerm (Var n m) := ⟨ineqClause n m ⟨k, hk⟩, xk, true, 1, zero_le_one⟩
  let tailVars : List (Fin n) := (List.finRange n).filter (fun i => decide (k + 1 ≤ i.val))
  let tailTerms : List (LiftedTerm (Var n m)) :=
    tailVars.map fun i => ⟨ineqBoxLo (Sum.inl i), xk, true, 1, zero_le_one⟩
  let lam : Var n m → ℝ := fun v => if v = xk then 2 else 0
  { terms := [hPrevTerm, clauseTerm] ++ tailTerms
    terms_mem := by
      intro t ht
      simp only [List.mem_append, List.mem_cons, List.not_mem_nil, or_false,
        tailTerms, List.mem_map] at ht
      rcases ht with (rfl | rfl) | ⟨i, _, rfl⟩
      · exact Or.inl rfl
      · exact Or.inr (Or.inr (Or.inl ⟨⟨k, hk⟩, rfl⟩))
      · exact Or.inr (Or.inr (Or.inr (Or.inl ⟨Sum.inl i, rfl⟩)))
    lam := lam
    exact_nc := by
      ext
      · simp only [NCQuad.ofAff, ineqH, NCQuad.add, NCQuad.sumSqSub, listSum_const, List.map_map,
          List.map_append, List.sum_append, List.map_cons, List.map_nil, List.sum_cons,
          List.sum_nil, add_zero, hPrevTerm, clauseTerm, tailTerms, Function.comp_def,
          LiftedTerm.toNCQuad, NCQuad.smul, NCQuad.mulVar, NCQuad.mulOneSubVar, ↓reduceIte,
          Bool.false_eq_true, one_mul, mul_zero]
        have htail0 : (tailVars.map (fun _ => (0 : ℝ))).sum = 0 := by
          simp
        rw [htail0]
        ring
      · rename_i a
        simp only [NCQuad.ofAff, ineqH, NCQuad.add, NCQuad.sumSqSub, listSum_lin, List.map_map,
          List.map_append, List.sum_append, List.map_cons, List.map_nil, List.sum_cons,
          List.sum_nil, add_zero, hPrevTerm, clauseTerm, tailTerms, lam, Function.comp_def]
        have htail0 : (tailVars.map (fun i =>
            (LiftedTerm.toNCQuad ⟨ineqBoxLo (Sum.inl i), xk, true, 1, zero_le_one⟩).lin a)).sum = 0 := by
          apply List.sum_eq_zero
          intro r hr
          rw [List.mem_map] at hr
          obtain ⟨i, _, rfl⟩ := hr
          simp [LiftedTerm.toNCQuad, NCQuad.smul, NCQuad.mulVar, ineqBoxLo]
        rw [htail0, add_zero]
        cases a with
        | inl i =>
          simp only [LiftedTerm.toNCQuad, NCQuad.smul, NCQuad.mulVar, NCQuad.mulOneSubVar,
            ineqH, ineqClause, ↓reduceIte, Bool.false_eq_true, one_mul, xk, Sum.inl.injEq]
          by_cases hik : i.val = k
          · have heq : i = ⟨k, hk⟩ := Fin.ext hik
            have h1 : k ≤ i.val := by omega
            have h2 : ¬ (k + 1 ≤ i.val) := by omega
            simp [heq]
            ring
          · have hne : i ≠ ⟨k, hk⟩ := fun h => hik (congrArg Fin.val h)
            have hiff : k + 1 ≤ i.val ↔ k ≤ i.val := by omega
            simp only [hne, ↓reduceIte, hiff, sub_zero, add_zero, neg_zero]
        | inr j =>
          simp [LiftedTerm.toNCQuad, NCQuad.smul, NCQuad.mulVar, NCQuad.mulOneSubVar,
            ineqH, ineqClause, xk]
      · rename_i a b
        simp only [NCQuad.ofAff, ineqH, NCQuad.add, NCQuad.sumSqSub, listSum_quad, List.map_map,
          List.map_append, List.sum_append, List.map_cons, List.map_nil, List.sum_cons,
          List.sum_nil, add_zero, hPrevTerm, clauseTerm, tailTerms, lam, Function.comp_def]
        have htail : (tailVars.map (fun i =>
            (LiftedTerm.toNCQuad ⟨ineqBoxLo (Sum.inl i), xk, true, 1, zero_le_one⟩).quad a b)).sum =
            if b = xk then (match a with | Sum.inl i => if k + 1 ≤ i.val then 1 else 0 | Sum.inr _ => 0)
            else 0 := by
          have hmap : tailVars.map (fun i =>
              (LiftedTerm.toNCQuad ⟨ineqBoxLo (Sum.inl i), xk, true, 1, zero_le_one⟩).quad a b) =
              tailVars.map (fun i => if b = xk then (if a = Sum.inl i then (1 : ℝ) else 0) else 0) := by
            refine List.map_congr_left fun i _ => ?_
            simp [LiftedTerm.toNCQuad, NCQuad.smul, NCQuad.mulVar, ineqBoxLo]
          rw [hmap]
          by_cases hbx : b = xk
          · simp only [hbx, ↓reduceIte]
            cases a with
            | inr j =>
              apply List.sum_eq_zero
              intro r hr; rw [List.mem_map] at hr; obtain ⟨i, _, rfl⟩ := hr; simp
            | inl i =>
              have hnodup : tailVars.Nodup := (List.nodup_finRange n).filter _
              have hmem_iff : ∀ i' : Fin n, i' ∈ tailVars ↔ k + 1 ≤ i'.val := fun i' => by
                simp [tailVars, List.mem_finRange]
              by_cases hi : k + 1 ≤ i.val
              · simp only [hi, ↓reduceIte]
                have himem : i ∈ tailVars := (hmem_iff i).mpr hi
                have hmap2 : tailVars.map (fun i' => if (Sum.inl i : Var n m) = Sum.inl i' then (1 : ℝ) else 0) =
                    tailVars.map (fun i' => if i = i' then (1 : ℝ) else 0) :=
                  List.map_congr_left fun i' _ => by simp
                rw [hmap2]
                have hsum1 : ∀ l : List (Fin n), l.Nodup → i ∈ l →
                    (l.map (fun i' => if i = i' then (1 : ℝ) else 0)).sum = 1 := by
                  intro l hnd hmem
                  induction l with
                  | nil => cases hmem
                  | cons x xs ih =>
                    rw [List.nodup_cons] at hnd
                    simp only [List.map_cons, List.sum_cons]
                    rcases List.mem_cons.mp hmem with rfl | hxs
                    · have h0 : (xs.map (fun i' => if i = i' then (1 : ℝ) else 0)).sum = 0 := by
                        apply List.sum_eq_zero
                        intro r hr; rw [List.mem_map] at hr; obtain ⟨y, hy, rfl⟩ := hr
                        have hne : i ≠ y := fun h => hnd.1 (h ▸ hy)
                        simp [hne]
                      simp [h0]
                    · have hne : i ≠ x := fun h => hnd.1 (h ▸ hxs)
                      simp [hne, ih hnd.2 hxs]
                exact hsum1 tailVars hnodup himem
              · simp only [hi, ↓reduceIte]
                apply List.sum_eq_zero
                intro r hr; rw [List.mem_map] at hr; obtain ⟨i', hi', rfl⟩ := hr
                have hne : i ≠ i' := fun h => hi (h ▸ ((hmem_iff i').mp hi'))
                simp [hne]
          · simp only [hbx, ↓reduceIte]
            apply List.sum_eq_zero
            intro r hr; rw [List.mem_map] at hr; obtain ⟨i, _, rfl⟩ := hr; rfl
        rw [htail]
        by_cases hbx : b = xk
        · subst hbx
          cases a with
          | inl i =>
            simp only [LiftedTerm.toNCQuad, NCQuad.smul, NCQuad.mulVar, NCQuad.mulOneSubVar,
              ineqH, ineqClause, ↓reduceIte, Bool.false_eq_true, one_mul, xk, Sum.inl.injEq]
            by_cases hik : i.val = k
            · have heq : i = ⟨k, hk⟩ := Fin.ext hik
              have h1 : k ≤ i.val := by omega
              have h2 : ¬ (k + 1 ≤ i.val) := by omega
              simp [heq]
              ring
            · have hne : i ≠ ⟨k, hk⟩ := fun h => hik (congrArg Fin.val h)
              have hiff : k + 1 ≤ i.val ↔ k ≤ i.val := by omega
              simp only [hne, ↓reduceIte, hiff]
              split_ifs <;> ring
          | inr j =>
            simp [LiftedTerm.toNCQuad, NCQuad.smul, NCQuad.mulVar, NCQuad.mulOneSubVar,
              ineqH, ineqClause, xk]
        · have hab_ne : a = b → a ≠ xk := fun h heq => hbx (h.symm.trans heq)
          simp only [LiftedTerm.toNCQuad, NCQuad.smul, NCQuad.mulVar, NCQuad.mulOneSubVar,
            hbx, ↓reduceIte, Bool.false_eq_true, mul_zero, neg_zero, add_zero]
          split_ifs with hab hax
          · exact absurd hax (hab_ne hab)
          · ring
          · ring }

/-- Constructive tree-like non-commutative `LS_0` derivation of `H_k` (`0 ≤ k ≤ n`). -/
def treeDerivH (n m : ℕ) (hn : 1 ≤ n) : ∀ k : ℕ, k ≤ n → TreeLS0Deriv (I_nm n m) (ineqH n m k)
  | 0, _ =>
    let w := node0Cut n m hn
    .node [] (fun i => Fin.elim0 i)
      { terms := w.terms
        terms_mem := fun t ht => Or.inr (w.terms_mem t ht)
        lam := w.lam
        exact_nc := w.exact_nc }
  | k + 1, hk =>
    let prev := treeDerivH n m hn k (by omega)
    let w := nodeStepCut n m k (by omega)
    .node [ineqH n m k]
      (fun i => match i with | ⟨0, _⟩ => prev)
      { terms := w.terms
        terms_mem := fun t ht => by
          rcases w.terms_mem t ht with h1 | h2
          · exact Or.inl (by simpa using h1)
          · exact Or.inr h2
        lam := w.lam
        exact_nc := w.exact_nc }

private lemma tailVars_length (n k : ℕ) (hk : k < n) :
    ((List.finRange n).filter (fun i : Fin n => decide (k + 1 ≤ i.val))).length = n - (k + 1) := by
  have hnodup : ((List.finRange n).filter (fun i : Fin n => decide (k + 1 ≤ i.val))).Nodup :=
    (List.nodup_finRange n).filter _
  rw [← List.toFinset_card_of_nodup hnodup]
  have hset : ((List.finRange n).filter (fun i : Fin n => decide (k + 1 ≤ i.val))).toFinset =
      Finset.univ.filter (fun i : Fin n => k + 1 ≤ i.val) := by
    ext i; simp
  rw [hset]
  have hbij : (Finset.univ.filter (fun i : Fin n => k + 1 ≤ i.val)).card =
      (Finset.range (n - (k + 1))).card := by
    refine Finset.card_bij (fun i _ => i.val - (k + 1)) ?_ ?_ ?_
    · intro i hi
      simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hi
      simp only [Finset.mem_range]
      omega
    · intro i₁ hi₁ i₂ hi₂ h
      simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hi₁ hi₂
      exact Fin.ext (by omega)
    · intro t ht
      simp only [Finset.mem_range] at ht
      refine ⟨⟨k + 1 + t, by omega⟩, ?_, by simp⟩
      simp only [Finset.mem_filter, Finset.mem_univ, true_and]
      omega
  rw [hbij, Finset.card_range]

lemma treeDerivH_cutNodes (n m : ℕ) (hn : 1 ≤ n) (k : ℕ) (hk : k ≤ n) :
    (treeDerivH n m hn k hk).cutNodes = k + 1 := by
  induction k with
  | zero =>
    simp [treeDerivH, TreeLS0Deriv.cutNodes]
  | succ k ih =>
    have hsum1 : ∑ i : Fin 1,
        (match i with | ⟨0, _⟩ => treeDerivH n m hn k (by omega)).cutNodes =
        (treeDerivH n m hn k (by omega)).cutNodes := by
      rw [Fin.sum_univ_one]
    change 1 + ∑ i : Fin 1,
      (match i with | ⟨0, _⟩ => treeDerivH n m hn k (by omega)).cutNodes = k + 1 + 1
    rw [hsum1, ih (by omega)]
    omega

lemma treeDerivH_rank (n m : ℕ) (hn : 1 ≤ n) (k : ℕ) (hk : k ≤ n) :
    (treeDerivH n m hn k hk).rank = k + 1 := by
  induction k with
  | zero =>
    simp [treeDerivH, TreeLS0Deriv.rank]
  | succ k ih =>
    simp only [treeDerivH, TreeLS0Deriv.rank, List.length_cons, List.length_nil,
      List.finRange_succ, List.finRange_zero, List.map_cons, List.map_nil, List.foldr_cons,
      List.foldr_nil, Nat.max_zero]
    rw [ih (by omega)]
    omega

lemma treeDerivH_totalLiftedTerms (n m : ℕ) (hn : 1 ≤ n) (k : ℕ) (hk : k ≤ n) :
    2 * (treeDerivH n m hn k hk).totalLiftedTerms =
      4 * (m + 1) + k * (2 * n + 3 - k) := by
  induction k with
  | zero =>
    simp only [treeDerivH, TreeLS0Deriv.totalLiftedTerms, node0Cut, List.length_append,
      List.length_cons, List.length_nil, List.length_map, List.length_finRange,
      Finset.univ_eq_empty, Finset.sum_empty, add_zero]
    omega
  | succ k ih =>
    have hprev := ih (by omega)
    have htail := tailVars_length n k (by omega)
    have hsum1 : ∑ i : Fin 1,
        (match i with | ⟨0, _⟩ => treeDerivH n m hn k (by omega)).totalLiftedTerms =
        (treeDerivH n m hn k (by omega)).totalLiftedTerms := by
      rw [Fin.sum_univ_one]
    have hstep : (treeDerivH n m hn (k + 1) hk).totalLiftedTerms =
        (nodeStepCut n m k (by omega)).terms.length +
          ∑ i : Fin 1, (match i with | ⟨0, _⟩ => treeDerivH n m hn k (by omega)).totalLiftedTerms := rfl
    rw [hstep, hsum1]
    simp only [nodeStepCut, List.length_append, List.length_cons, List.length_nil, List.length_map]
    rw [htail]
    have hmul1 : k * (2 * n + 3 - k) + 2 * (n - k + 1) = (k + 1) * (2 * n + 3 - (k + 1)) := by
      zify [show k + 1 ≤ 2 * n + 3 by omega, show k ≤ 2 * n + 3 by omega,
        show k ≤ n by omega]
      ring
    omega

lemma treeDerivH_coeffsBoundedBy (n m : ℕ) (hn : 1 ≤ n) (hm : 1 ≤ m) (k : ℕ) (hk : k ≤ n) :
    (treeDerivH n m hn k hk).coeffsBoundedBy (max (1 : ℝ) ((m : ℝ) - 1)) := by
  induction k with
  | zero =>
    exact ⟨ineqH_coeff_bound n m 0 hm, fun i => Fin.elim0 i⟩
  | succ k ih =>
    refine ⟨ineqH_coeff_bound n m (k + 1) hm, fun i => ?_⟩
    fin_cases i
    exact ih (by omega)

private lemma tree_cutNodes_cast {ι : Type*} [DecidableEq ι] {I : Set (AffIneq ι)}
    {g₁ g₂ : AffIneq ι} (heq : g₁ = g₂) (d : TreeLS0Deriv I g₁) :
    (heq ▸ d).cutNodes = d.cutNodes := by subst heq; rfl

private lemma tree_rank_cast {ι : Type*} [DecidableEq ι] {I : Set (AffIneq ι)}
    {g₁ g₂ : AffIneq ι} (heq : g₁ = g₂) (d : TreeLS0Deriv I g₁) :
    (heq ▸ d).rank = d.rank := by subst heq; rfl

private lemma tree_totalLiftedTerms_cast {ι : Type*} [DecidableEq ι] {I : Set (AffIneq ι)}
    {g₁ g₂ : AffIneq ι} (heq : g₁ = g₂) (d : TreeLS0Deriv I g₁) :
    (heq ▸ d).totalLiftedTerms = d.totalLiftedTerms := by subst heq; rfl

private lemma tree_coeffsBoundedBy_cast {ι : Type*} [DecidableEq ι] {I : Set (AffIneq ι)}
    {g₁ g₂ : AffIneq ι} (heq : g₁ = g₂) (B : ℝ) (d : TreeLS0Deriv I g₁) :
    (heq ▸ d).coeffsBoundedBy B ↔ d.coeffsBoundedBy B := by subst heq; rfl

/-- **Part 3 (Polynomial Tree-Like Non-Commutative `LS_0` Derivation of `C ≥ 0`):**
Explicit tree-like `LS_0` derivation of `targetC n m` from `I_{n,m}` of rank `n + 1`, with
`n + 1` interior `N_0`-cut nodes, `2(m + 1) + n(n + 3)/2` total lifted-axiom terms, and derived
coefficient magnitude at most `max 1 (m - 1)`. -/
def treeLS0_deriv_targetC (n m : ℕ) (hn : 1 ≤ n) : TreeLS0Deriv (I_nm n m) (targetC n m) :=
  ineqH_n_eq_targetC n m ▸ treeDerivH n m hn n le_rfl

theorem treeLS0_deriv_targetC_bounds (n m : ℕ) (hn : 1 ≤ n) (hm : 1 ≤ m) :
    (treeLS0_deriv_targetC n m hn).cutNodes = n + 1 ∧
    (treeLS0_deriv_targetC n m hn).rank = n + 1 ∧
    (treeLS0_deriv_targetC n m hn).totalLiftedTerms = 2 * (m + 1) + n * (n + 3) / 2 ∧
    (treeLS0_deriv_targetC n m hn).coeffsBoundedBy (max (1 : ℝ) ((m : ℝ) - 1)) := by
  have h1 := tree_cutNodes_cast (ineqH_n_eq_targetC n m) (treeDerivH n m hn n le_rfl)
  have h2 := tree_rank_cast (ineqH_n_eq_targetC n m) (treeDerivH n m hn n le_rfl)
  have h3 := tree_totalLiftedTerms_cast (ineqH_n_eq_targetC n m) (treeDerivH n m hn n le_rfl)
  have h4 := tree_coeffsBoundedBy_cast (ineqH_n_eq_targetC n m) (max (1 : ℝ) ((m : ℝ) - 1))
    (treeDerivH n m hn n le_rfl)
  refine ⟨h1.trans (treeDerivH_cutNodes n m hn n le_rfl),
    h2.trans (treeDerivH_rank n m hn n le_rfl), ?_,
    h4.mpr (treeDerivH_coeffsBoundedBy n m hn hm n le_rfl)⟩
  unfold treeLS0_deriv_targetC
  rw [h3]
  have htwice := treeDerivH_totalLiftedTerms n m hn n le_rfl
  have hsub : 2 * n + 3 - n = n + 3 := by omega
  rw [hsub] at htwice
  have heven : 2 ∣ n * (n + 3) := by
    rcases Nat.even_or_odd n with ⟨k, rfl⟩ | ⟨k, rfl⟩
    · exact ⟨k * (k + k + 3), by ring⟩
    · exact ⟨(2 * k + 1) * (k + 2), by ring⟩
  omega

/-! ### 7. Main Combined Theorem & Corollary (`n = m + 2`, `r = m - 1`) -/

/-- **Main Corollary (Negative Resolution of TR07-107 §3.5 & §7 for `n = m + 2`, `r = m - 1`):**
For every `m ≥ 1`, let `n = m + 2` (`N = n + m = 2m + 2` variables). Then on `I_{m+2, m}`:
1. `(1, p_{m+2, m}) ∈ N_+^{m-1}(K_{I_{m+2, m}})` and `C(p_{m+2, m}) < 0`, so **no** syntactic `LS_+`
   derivation of rank `≤ m - 1` can derive `C ≥ 0` or eliminate `p_{m+2, m}` (rank `≥ m = Ω(N)`).
2. For every `ε > 0`, `I_{m+2, m} ∪ {∑_j Y_j ≥ m - 1 + ε}` has a **rank-1** non-commutative `LS_0`
   (hence `LS_+`) refutation (disproving any rank-efficient deduction theorem for `LS_+`).
3. There exists a strictly **tree-like** non-commutative `LS_0` (hence `LS_+`) derivation of
   `C ≥ 0` from `I_{m+2, m}` with `m + 3` `N_0`-cut nodes, `2(m + 1) + (m + 2)(m + 5)/2` lifted
   terms, rank `m + 3`, and derived coefficients bounded by `max(1, m - 1)`, which also eliminates
   `p_{m+2, m}` in polynomial tree-size (disproving the tree-size/rank trade-off for both arbitrary
   `LS_+` derivations and `LS_+` point eliminations). -/
theorem pitassi_segerlind_tr07_107_disproof (m : ℕ) (hm : 1 ≤ m) :
    -- (1) Linear `LS_+`-rank lower bound `≥ m` for deriving `C` and eliminating `p_{m+2, m}`:
    (liftPoint (p_nm (m + 2) m) ∈ NPlusIter (m - 1) (homCone (I_nm (m + 2) m))) ∧
    (homEval (targetC (m + 2) m) (liftPoint (p_nm (m + 2) m)) < 0) ∧
    (¬ LSPlusDeriv (I_nm (m + 2) m) (m - 1) (targetC (m + 2) m)) ∧
    (∀ h : AffIneq (Var (m + 2) m),
      homEval h (liftPoint (p_nm (m + 2) m)) < 0 → ¬ LSPlusDeriv (I_nm (m + 2) m) (m - 1) h) ∧
    -- (2) Rank-1 non-commutative `LS_0` (and `LS_+`) deduction refutation for every `ε > 0`:
    (∀ ε : ℝ, 0 < ε →
      Nonempty (N0CutWitness (I_nm (m + 2) m ∪ {ineqNegC (m + 2) m ε}) (botIneq (Var (m + 2) m))) ∧
      LSPlusDeriv (I_nm (m + 2) m ∪ {ineqNegC (m + 2) m ε}) 1 (botIneq (Var (m + 2) m))) ∧
    -- (3) Polynomial tree-like non-commutative `LS_0` (and `LS_+`) derivation of `C`:
    (∃ d : TreeLS0Deriv (I_nm (m + 2) m) (targetC (m + 2) m),
      d.cutNodes = m + 3 ∧
      d.rank = m + 3 ∧
      d.totalLiftedTerms = 2 * (m + 1) + (m + 2) * (m + 5) / 2 ∧
      d.coeffsBoundedBy (max (1 : ℝ) ((m : ℝ) - 1)) ∧
      LSPlusDeriv (I_nm (m + 2) m) (m + 3) (targetC (m + 2) m)) := by
  have hn : (m - 1) + 3 ≤ m + 2 := by omega
  have hm' : (m - 1) + 1 ≤ m := by omega
  refine ⟨point_mem_NPlusIter (m - 1) (m + 2) m hn hm',
    homEval_targetC_p_nm_neg (m + 2) m (by omega),
    no_lsPlus_deriv_targetC (m - 1) (m + 2) m hn hm',
    fun h helim => no_lsPlus_elim_p_nm (m - 1) (m + 2) m hn hm' h helim,
    fun ε hε => ⟨rank1_ls0_deduction_refutation (m + 2) m (by omega) ε hε,
      rank1_lsPlus_deduction_refutation (m + 2) m (by omega) ε hε⟩,
    ?_⟩
  refine ⟨treeLS0_deriv_targetC (m + 2) m (by omega), ?_⟩
  obtain ⟨hcut, hrank, hterms, hcoeff⟩ := treeLS0_deriv_targetC_bounds (m + 2) m (by omega) hm
  refine ⟨by omega, by omega, by simpa [show m + 2 + 3 = m + 5 by omega] using hterms, hcoeff, ?_⟩
  have hd := (treeLS0_deriv_targetC (m + 2) m (by omega)).toLSPlusDeriv
  rwa [hrank] at hd

end

end OpenMath.PitassiSegerlind2007LsPlus
