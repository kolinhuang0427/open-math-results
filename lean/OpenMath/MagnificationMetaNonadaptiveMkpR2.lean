import Mathlib.Analysis.Complex.ExponentialBounds
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Combinatorics.SimpleGraph.Clique
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.ZMod.Basic
import Mathlib.GroupTheory.Perm.Fin
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
# Refutation of `magnification-meta-nonadaptive-mkp-r2`

Lean 4 formalization of the counterexample refuting the conjecture
`magnification-meta-nonadaptive-mkp-r2` (`CONJECTURE.md` / `COUNTEREXAMPLE.md`):

> For every integer `N ≥ 2`, every integer `T` with `1 ≤ T ≤ N - 1`, and every
> non-adaptive `T`-query selector `φ : [N] → ([N] choose ≤ T)`, the independence
> number `α(G_φ)` of the inversion conflict graph `G_φ` satisfies
> `2^N · α(G_φ)^2 ≤ I_N^2 · (T + 1)^N`,
> where `I_N = |{π ∈ S_N : π ∘ π = id}|` is the `N`-th involution number.

We formalize verbatim:
- Non-adaptive `T`-query selectors `φ : Fin N → Finset (Fin N)` with `∀ y, (φ y).card ≤ T`.
- The inversion conflict simple graph `conflictGraph φ : SimpleGraph (Equiv.Perm (Fin N))`
  and its independence number `(conflictGraph φ).indepNum`.
- Involution numbers `involutionNumber N = |{π ∈ Equiv.Perm (Fin N) : π * π = 1}|`.

We then prove:
- Exact recurrence `I_{N+2} = I_{N+1} + (N + 1) I_N`, exact closed-form ratio
  `I_N / N! = ∑_{k=0}^{⌊N/2⌋} 1 / ((N - 2k)! · 2^k · k!)`, and **Lemmas 5–6**
  (`I_N^2 · N^N < (N!)^2 · exp(2 √N) · e^N` and `2 < e < 87 / 32`).
- General hypercube-derangement induced-matching XOR coding construction for `(C, n, m, k_max)`:
  - **Lemma 1:** Exact query count `|φ(y)| = T = m (C^n - (C - 1)^n)` with `1 ≤ T ≤ N - 1`.
  - **Lemma 2:** Exact partition of the miss-graph `H` into `R = C(C, 2)^n` induced matchings.
  - **Lemma 3:** Every fiber of the group-sum advice map `Φ : 𝒮 → (ℤ_U)^𝒫` is an independent
    set in `G_φ`, giving `|𝒮| ≤ U^R · α(G_φ)` with `U ≤ (k_max + 1) · m^(2 k_max)`.
  - **Lemma 4:** Exact union bound `N! ≤ |𝒮| + |H| · C(m, r)^2 · r! · (N - r)!` (`r = k_max + 1`).
- **Concrete Refutation (`(C, n, μ, k_max) = (16, 10, 16, 57)`):**
  With `N = 16^11 · 15^10` and `T = 16 · 15^10 · (16^10 - 15^10) < N / 2`,
  `(involutionNumber N)^2 * (T + 1)^N < 2^N * (independenceNumber φ)^2`,
  refuting `ConjectureStatement`.
-/

open scoped BigOperators Classical

namespace OpenMath.MagnificationMetaNonadaptiveMkpR2

/-! ## Section 1: Formal Definitions from `CONJECTURE.md` -/

section CoreDefinitions

/-- A map `φ : Fin N → Finset (Fin N)` is a non-adaptive `T`-query selector iff every target
`y ∈ [N]` is assigned a query subset `φ(y) ⊆ [N]` of cardinality `≤ T`. -/
def IsTQuerySelector {N : ℕ} (T : ℕ) (φ : Fin N → Finset (Fin N)) : Prop :=
  ∀ y : Fin N, (φ y).card ≤ T

/-- The inversion conflict graph `G_φ = (S_N, E_φ)` (`GGK24`, `Def. 4.1`):
two distinct permutations `π, τ ∈ S_N` are adjacent iff there exists `y ∈ [N]` such that
`π|_{φ(y)} = τ|_{φ(y)}` and `π⁻¹(y) ≠ τ⁻¹(y)`. -/
def conflictGraph {N : ℕ} (φ : Fin N → Finset (Fin N)) : SimpleGraph (Equiv.Perm (Fin N)) where
  Adj π τ := π ≠ τ ∧ ∃ y : Fin N, (∀ x ∈ φ y, π x = τ x) ∧ π.symm y ≠ τ.symm y
  symm := ⟨fun _ _ ⟨hne, y, hagree, hneinv⟩ =>
    ⟨hne.symm, y, fun x hx => (hagree x hx).symm, hneinv.symm⟩⟩
  loopless := ⟨fun _ ⟨hne, _⟩ => hne rfl⟩

/-- A permutation bucket `B ⊆ S_N` is an independent set in `G_φ`. -/
def IsIndependentSet {N : ℕ} (φ : Fin N → Finset (Fin N))
    (B : Finset (Equiv.Perm (Fin N))) : Prop :=
  (conflictGraph φ).IsIndepSet (B : Set (Equiv.Perm (Fin N)))

lemma isIndependentSet_iff {N : ℕ} (φ : Fin N → Finset (Fin N))
    (B : Finset (Equiv.Perm (Fin N))) :
    IsIndependentSet φ B ↔
      ∀ π ∈ B, ∀ τ ∈ B, ∀ y : Fin N, (∀ x ∈ φ y, π x = τ x) → π.symm y = τ.symm y := by
  constructor
  · intro hInd π hπ τ hτ y hagree
    by_contra hneinv
    have hne : π ≠ τ := fun heq => hneinv (by rw [heq])
    exact hInd hπ hτ hne ⟨hne, y, hagree, hneinv⟩
  · intro hDec π hπ τ hτ hne ⟨_, y, hagree, hneinv⟩
    exact hneinv (hDec π hπ τ hτ y hagree)

/-- Fidelity check: `B` is an independent set in `G_φ` iff every `y ∈ [N]` admits a deterministic
decoder `R_y` recovering `π⁻¹(y)` from `π|_{φ(y)}` for all `π ∈ B`. -/
lemma isIndependentSet_iff_exists_decoder {N : ℕ} (φ : Fin N → Finset (Fin N))
    (B : Finset (Equiv.Perm (Fin N))) :
    IsIndependentSet φ B ↔
      ∀ y : Fin N, ∃ R : ({ x : Fin N // x ∈ φ y } → Fin N) → Fin N,
        ∀ π ∈ B, R (fun x => π x.1) = π.symm y := by
  rw [isIndependentSet_iff]
  constructor
  · intro h y
    refine ⟨fun f =>
      if hex : ∃ π ∈ B, (fun x : { x : Fin N // x ∈ φ y } => π x.1) = f then
        hex.choose.symm y
      else y, fun π hπ => ?_⟩
    have hex : ∃ σ ∈ B, (fun x : { x : Fin N // x ∈ φ y } => σ x.1) = fun x => π x.1 :=
      ⟨π, hπ, rfl⟩
    dsimp only
    simp only [hex, ↓reduceDIte]
    obtain ⟨hσB, hσeq⟩ := hex.choose_spec
    exact h hex.choose hσB π hπ y (fun x hx => congrFun hσeq ⟨x, hx⟩)
  · intro h π hπ τ hτ y hagree
    obtain ⟨R, hR⟩ := h y
    have hfun : (fun x : { x : Fin N // x ∈ φ y } => π x.1) = fun x => τ x.1 := by
      funext x
      exact hagree x.1 x.2
    rw [← hR π hπ, ← hR τ hτ, hfun]

/-- Independence number `α(G_φ)` of the inversion conflict graph `G_φ`. -/
noncomputable def independenceNumber {N : ℕ} (φ : Fin N → Finset (Fin N)) : ℕ :=
  (conflictGraph φ).indepNum

lemma card_le_independenceNumber {N : ℕ} {φ : Fin N → Finset (Fin N)}
    {B : Finset (Equiv.Perm (Fin N))} (hB : IsIndependentSet φ B) :
    B.card ≤ independenceNumber φ :=
  SimpleGraph.IsIndepSet.card_le_indepNum hB

/-- Involution number `I_N := |{π ∈ S_N : π ∘ π = id}|` (`OEIS A000085`). -/
def involutionNumber (N : ℕ) : ℕ :=
  (Finset.univ.filter (fun π : Equiv.Perm (Fin N) => π * π = 1)).card

lemma perm_mul_self_eq_one_iff {α : Type*} (π : Equiv.Perm α) :
    π * π = 1 ↔ ∀ x : α, π (π x) = x := by
  constructor
  · intro h x
    exact Equiv.Perm.ext_iff.mp h x
  · intro h
    ext x
    exact h x

/-- Exact statement of Conjecture `magnification-meta-nonadaptive-mkp-r2` from `CONJECTURE.md`. -/
def ConjectureStatement : Prop :=
  ∀ (N T : ℕ), 2 ≤ N → 1 ≤ T → T ≤ N - 1 →
    ∀ (φ : Fin N → Finset (Fin N)), IsTQuerySelector T φ →
      2 ^ N * (independenceNumber φ) ^ 2 ≤ (involutionNumber N) ^ 2 * (T + 1) ^ N

/-! ### Anti-Vacuity Sanity Checks -/

lemma involutionNumber_zero : involutionNumber 0 = 1 := by decide
lemma involutionNumber_one : involutionNumber 1 = 1 := by decide
lemma involutionNumber_two : involutionNumber 2 = 2 := by decide
lemma involutionNumber_three : involutionNumber 3 = 4 := by decide
lemma involutionNumber_four : involutionNumber 4 = 10 := by decide

/-- Anti-vacuity sanity check: at `T = 1`, the identity selector `φ(y) = {y}` makes the set of
all involutions an independent set, so `I_N ≤ α(G_φ)`. -/
lemma involutionNumber_le_independenceNumber_singleton (N : ℕ) :
    involutionNumber N ≤ independenceNumber (fun y : Fin N => ({y} : Finset (Fin N))) := by
  apply card_le_independenceNumber
  rw [isIndependentSet_iff]
  intro π hπ τ hτ y hagree
  rw [Finset.mem_filter] at hπ hτ
  have hy : π y = τ y := hagree y (Finset.mem_singleton_self y)
  have hπinv : π.symm y = π y := by
    apply π.injective
    simp [(perm_mul_self_eq_one_iff π).mp hπ.2 y]
  have hτinv : τ.symm y = τ y := by
    apply τ.injective
    simp [(perm_mul_self_eq_one_iff τ).mp hτ.2 y]
  rw [hπinv, hτinv, hy]

end CoreDefinitions

/-! ## Section 2: Involution Recurrence, Explicit Formula, and Lemmas 5–6 -/

section InvolutionsAndAnalytic

private lemma card_involutions_congr {α β : Type*} [Fintype α] [Fintype β]
    [DecidableEq α] [DecidableEq β] (e : α ≃ β) :
    Fintype.card { π : Equiv.Perm α // π * π = 1 } =
      Fintype.card { σ : Equiv.Perm β // σ * σ = 1 } := by
  refine Fintype.card_congr ?_
  exact
    { toFun := fun ⟨π, hπ⟩ =>
        ⟨e.permCongr π, by
          rw [perm_mul_self_eq_one_iff] at hπ ⊢
          intro y
          simp [Equiv.permCongr_apply, hπ]⟩
      invFun := fun ⟨σ, hσ⟩ =>
        ⟨e.symm.permCongr σ, by
          rw [perm_mul_self_eq_one_iff] at hσ ⊢
          intro x
          simp [Equiv.permCongr_apply, hσ]⟩
      left_inv := fun ⟨π, _⟩ => Subtype.ext (by ext x; simp)
      right_inv := fun ⟨σ, _⟩ => Subtype.ext (by ext y; simp) }

private lemma card_involutions_fix_last (N : ℕ) :
    Fintype.card { π : Equiv.Perm (Fin (N + 2)) //
        π * π = 1 ∧ π (Fin.last (N + 1)) = Fin.last (N + 1) } =
      involutionNumber (N + 1) := by
  let a : Fin (N + 2) := Fin.last (N + 1)
  let eSub : { x : Fin (N + 2) // x ≠ a } ≃ Fin (N + 1) :=
    { toFun := fun ⟨x, hx⟩ => x.castPred hx
      invFun := fun i => ⟨i.castSucc, Fin.castSucc_ne_last i⟩
      left_inv := fun ⟨x, hx⟩ => Subtype.ext (Fin.castSucc_castPred x hx)
      right_inv := fun i => Fin.castPred_castSucc }
  let eInv :
      { π : Equiv.Perm (Fin (N + 2)) // π * π = 1 ∧ π a = a } ≃
        { σ : Equiv.Perm { x : Fin (N + 2) // x ≠ a } // σ * σ = 1 } :=
    { toFun := fun ⟨π, hπ, hfix⟩ =>
        have hinv : ∀ x, π (π x) = x := (perm_mul_self_eq_one_iff π).mp hπ
        let f : { x : Fin (N + 2) // x ≠ a } → { x : Fin (N + 2) // x ≠ a } :=
          fun x => ⟨π x.1, fun h => x.2 (π.injective (h.trans hfix.symm))⟩
        let σ : Equiv.Perm { x : Fin (N + 2) // x ≠ a } :=
          { toFun := f
            invFun := f
            left_inv := fun x => Subtype.ext (hinv x.1)
            right_inv := fun x => Subtype.ext (hinv x.1) }
        ⟨σ, (perm_mul_self_eq_one_iff σ).mpr fun x => Subtype.ext (hinv x.1)⟩
      invFun := fun ⟨σ, hσ⟩ =>
        have hinv : ∀ x, σ (σ x) = x := (perm_mul_self_eq_one_iff σ).mp hσ
        let g : Fin (N + 2) → Fin (N + 2) := fun x =>
          if h : x = a then a else (σ ⟨x, h⟩).1
        have hg_inv : ∀ x, g (g x) = x := fun x => by
          by_cases h : x = a
          · simp [g, h]
          · have hne : (σ ⟨x, h⟩).1 ≠ a := (σ ⟨x, h⟩).2
            simp only [g, h, ↓reduceDIte, hne]
            exact congrArg Subtype.val (hinv ⟨x, h⟩)
        let π : Equiv.Perm (Fin (N + 2)) :=
          { toFun := g
            invFun := g
            left_inv := hg_inv
            right_inv := hg_inv }
        ⟨π, (perm_mul_self_eq_one_iff π).mpr hg_inv, by simp [π, g]⟩
      left_inv := fun ⟨π, hπ, hfix⟩ => by
        apply Subtype.ext
        ext x
        by_cases h : x = a
        · simp [h, hfix]
        · simp [h]
      right_inv := fun ⟨σ, _⟩ => by
        apply Subtype.ext
        ext x
        simp [x.2] }
  rw [Fintype.card_congr eInv, card_involutions_congr eSub, involutionNumber, Fintype.card_subtype]

private lemma card_involutions_swap_last (N : ℕ) (i : Fin (N + 1)) :
    Fintype.card { π : Equiv.Perm (Fin (N + 2)) //
        π * π = 1 ∧ π (Fin.last (N + 1)) = i.castSucc } =
      involutionNumber N := by
  let a : Fin (N + 2) := Fin.last (N + 1)
  let b : Fin (N + 2) := i.castSucc
  have hab : b ≠ a := Fin.castSucc_ne_last i
  have hba : a ≠ b := hab.symm
  let Rem := { x : Fin (N + 2) // x ≠ a ∧ x ≠ b }
  have hcardRem : Fintype.card Rem = N := by
    have hcard : (Finset.univ.filter (fun x : Fin (N + 2) => x ≠ a ∧ x ≠ b)).card = N := by
      have hsub : Finset.univ.filter (fun x : Fin (N + 2) => x ≠ a ∧ x ≠ b) =
          (Finset.univ.erase a).erase b := by
        ext x
        simp [and_comm]
      rw [hsub, Finset.card_erase_of_mem (Finset.mem_erase.mpr ⟨hab, Finset.mem_univ b⟩),
        Finset.card_erase_of_mem (Finset.mem_univ a), Finset.card_fin]
      omega
    rwa [← Fintype.card_subtype] at hcard
  let eRem : Rem ≃ Fin N := Fintype.equivFinOfCardEq hcardRem
  let eInv :
      { π : Equiv.Perm (Fin (N + 2)) // π * π = 1 ∧ π a = b } ≃
        { σ : Equiv.Perm Rem // σ * σ = 1 } :=
    { toFun := fun ⟨π, hπ, hswap⟩ =>
        have hinv : ∀ x, π (π x) = x := (perm_mul_self_eq_one_iff π).mp hπ
        have hswap' : π b = a := by rw [← hswap, hinv]
        let f : Rem → Rem := fun x =>
          ⟨π x.1,
            ⟨fun h => x.2.2 (π.injective (h.trans hswap'.symm)),
             fun h => x.2.1 (π.injective (h.trans hswap.symm))⟩⟩
        let σ : Equiv.Perm Rem :=
          { toFun := f
            invFun := f
            left_inv := fun x => Subtype.ext (hinv x.1)
            right_inv := fun x => Subtype.ext (hinv x.1) }
        ⟨σ, (perm_mul_self_eq_one_iff σ).mpr fun x => Subtype.ext (hinv x.1)⟩
      invFun := fun ⟨σ, hσ⟩ =>
        have hinv : ∀ x, σ (σ x) = x := (perm_mul_self_eq_one_iff σ).mp hσ
        let g : Fin (N + 2) → Fin (N + 2) := fun x =>
          if h1 : x = a then b else if h2 : x = b then a else (σ ⟨x, h1, h2⟩).1
        have hg_inv : ∀ x, g (g x) = x := fun x => by
          by_cases h1 : x = a
          · simp [g, h1, hab]
          · by_cases h2 : x = b
            · simp [g, h2]
            · have hne1 : (σ ⟨x, h1, h2⟩).1 ≠ a := (σ ⟨x, h1, h2⟩).2.1
              have hne2 : (σ ⟨x, h1, h2⟩).1 ≠ b := (σ ⟨x, h1, h2⟩).2.2
              simp only [g, h1, h2, hne1, hne2, ↓reduceDIte]
              exact congrArg Subtype.val (hinv ⟨x, h1, h2⟩)
        let π : Equiv.Perm (Fin (N + 2)) :=
          { toFun := g
            invFun := g
            left_inv := hg_inv
            right_inv := hg_inv }
        ⟨π, (perm_mul_self_eq_one_iff π).mpr hg_inv, by simp [π, g]⟩
      left_inv := fun ⟨π, hπ, hswap⟩ => by
        have hinv : ∀ x, π (π x) = x := (perm_mul_self_eq_one_iff π).mp hπ
        have hswap' : π b = a := by rw [← hswap, hinv]
        apply Subtype.ext
        ext x
        by_cases h1 : x = a
        · simp [h1, hswap]
        · by_cases h2 : x = b
          · simp [h2, hab, hswap']
          · simp [h1, h2]
      right_inv := fun ⟨σ, _⟩ => by
        apply Subtype.ext
        ext x
        simp [x.2.1, x.2.2] }
  rw [Fintype.card_congr eInv, card_involutions_congr eRem, involutionNumber, Fintype.card_subtype]

/-- Exact recurrence for involution numbers: `I_{N + 2} = I_{N + 1} + (N + 1) · I_N`. -/
lemma involutionNumber_add_two (N : ℕ) :
    involutionNumber (N + 2) = involutionNumber (N + 1) + (N + 1) * involutionNumber N := by
  change (Finset.univ.filter (fun π : Equiv.Perm (Fin (N + 2)) => π * π = 1)).card = _
  have hfib :=
    Finset.card_eq_sum_card_fiberwise
      (f := fun π : Equiv.Perm (Fin (N + 2)) => π (Fin.last (N + 1)))
      (s := Finset.univ.filter (fun π : Equiv.Perm (Fin (N + 2)) => π * π = 1))
      (t := (Finset.univ : Finset (Fin (N + 2))))
      (fun _ _ => Finset.mem_univ _)
  rw [hfib, Fin.sum_univ_castSucc]
  have hlast :
      ((Finset.univ.filter (fun π : Equiv.Perm (Fin (N + 2)) => π * π = 1)).filter
        (fun π => π (Fin.last (N + 1)) = Fin.last (N + 1))).card = involutionNumber (N + 1) := by
    rw [Finset.filter_filter, ← Fintype.card_subtype]
    exact card_involutions_fix_last N
  have hcast : ∀ i : Fin (N + 1),
      ((Finset.univ.filter (fun π : Equiv.Perm (Fin (N + 2)) => π * π = 1)).filter
        (fun π => π (Fin.last (N + 1)) = i.castSucc)).card = involutionNumber N := by
    intro i
    rw [Finset.filter_filter, ← Fintype.card_subtype]
    exact card_involutions_swap_last N i
  simp_rw [hcast]
  rw [hlast, Finset.sum_const, Finset.card_univ, Fintype.card_fin, smul_eq_mul, add_comm]

/-- Exponential-generating-function sum `∑_{k=0}^{⌊N/2⌋} 1 / ((N - 2k)! · 2^k · k!)`. -/
noncomputable def invRatioSum (N : ℕ) : ℝ :=
  ∑ k ∈ Finset.range (N / 2 + 1),
    (1 : ℝ) / (((N - 2 * k).factorial : ℝ) * (2 : ℝ) ^ k * (k.factorial : ℝ))

private lemma invRatioSum_recurrence (N : ℕ) :
    ((N + 2 : ℕ) : ℝ) * invRatioSum (N + 2) = invRatioSum (N + 1) + invRatioSum N := by
  unfold invRatioSum
  rw [Finset.mul_sum]
  have hdiv2 : (N + 2) / 2 + 1 = N / 2 + 2 := by omega
  rw [hdiv2]
  have hsplit : ∀ k ∈ Finset.range (N / 2 + 2),
      ((N + 2 : ℕ) : ℝ) *
        (1 / (((N + 2 - 2 * k).factorial : ℝ) * (2 : ℝ) ^ k * (k.factorial : ℝ))) =
      ((N + 2 - 2 * k : ℕ) : ℝ) /
        (((N + 2 - 2 * k).factorial : ℝ) * (2 : ℝ) ^ k * (k.factorial : ℝ)) +
      ((2 * k : ℕ) : ℝ) /
        (((N + 2 - 2 * k).factorial : ℝ) * (2 : ℝ) ^ k * (k.factorial : ℝ)) := by
    intro k hk
    rw [Finset.mem_range] at hk
    have hle : 2 * k ≤ N + 2 := by omega
    have hadd : ((N + 2 : ℕ) : ℝ) = ((N + 2 - 2 * k : ℕ) : ℝ) + ((2 * k : ℕ) : ℝ) := by
      exact_mod_cast (Nat.sub_add_cancel hle).symm
    rw [hadd, mul_one_div, add_div]
  rw [Finset.sum_congr rfl hsplit, Finset.sum_add_distrib]
  have hfirst :
      (∑ k ∈ Finset.range (N / 2 + 2),
        ((N + 2 - 2 * k : ℕ) : ℝ) /
          (((N + 2 - 2 * k).factorial : ℝ) * (2 : ℝ) ^ k * (k.factorial : ℝ))) =
      ∑ k ∈ Finset.range ((N + 1) / 2 + 1),
        (1 : ℝ) / (((N + 1 - 2 * k).factorial : ℝ) * (2 : ℝ) ^ k * (k.factorial : ℝ)) := by
    have hterm_lt : ∀ k : ℕ, 2 * k ≤ N + 1 →
        ((N + 2 - 2 * k : ℕ) : ℝ) /
          (((N + 2 - 2 * k).factorial : ℝ) * (2 : ℝ) ^ k * (k.factorial : ℝ)) =
        (1 : ℝ) / (((N + 1 - 2 * k).factorial : ℝ) * (2 : ℝ) ^ k * (k.factorial : ℝ)) := by
      intro k hk
      have hsucc : N + 2 - 2 * k = (N + 1 - 2 * k) + 1 := by omega
      rw [hsucc, Nat.factorial_succ]
      push_cast
      have hne : ((N + 1 - 2 * k : ℕ) : ℝ) + 1 ≠ 0 := by positivity
      have hden : (((N + 1 - 2 * k).factorial : ℝ) * (2 : ℝ) ^ k * (k.factorial : ℝ)) ≠ 0 := by
        positivity
      field_simp
    rcases Nat.even_or_odd N with ⟨m, rfl⟩ | ⟨m, rfl⟩
    · have h1 : (m + m) / 2 + 2 = m + 2 := by omega
      have h2 : (m + m + 1) / 2 + 1 = m + 1 := by omega
      rw [h1, h2, Finset.sum_range_succ]
      have htop : m + m + 2 - 2 * (m + 1) = 0 := by omega
      rw [htop, Nat.cast_zero, zero_div, add_zero]
      refine Finset.sum_congr rfl fun k hk => ?_
      rw [Finset.mem_range] at hk
      exact hterm_lt k (by omega)
    · have h1 : (2 * m + 1) / 2 + 2 = m + 2 := by omega
      have h2 : (2 * m + 1 + 1) / 2 + 1 = m + 2 := by omega
      rw [h1, h2]
      refine Finset.sum_congr rfl fun k hk => ?_
      rw [Finset.mem_range] at hk
      exact hterm_lt k (by omega)
  have hsecond :
      (∑ k ∈ Finset.range (N / 2 + 2),
        ((2 * k : ℕ) : ℝ) /
          (((N + 2 - 2 * k).factorial : ℝ) * (2 : ℝ) ^ k * (k.factorial : ℝ))) =
      ∑ j ∈ Finset.range (N / 2 + 1),
        (1 : ℝ) / (((N - 2 * j).factorial : ℝ) * (2 : ℝ) ^ j * (j.factorial : ℝ)) := by
    rw [Finset.sum_range_succ']
    simp only [mul_zero, Nat.cast_zero, zero_div, add_zero]
    refine Finset.sum_congr rfl fun j _ => ?_
    have hsub : N + 2 - 2 * (j + 1) = N - 2 * j := by omega
    rw [hsub, pow_succ, Nat.factorial_succ]
    push_cast
    have hj1 : ((j : ℝ) + 1) ≠ 0 := by positivity
    have hden : (((N - 2 * j).factorial : ℝ) * (2 : ℝ) ^ j * (j.factorial : ℝ)) ≠ 0 := by
      positivity
    field_simp
  rw [hfirst, hsecond]

/-- Exact closed-form formula `I_N / N! = ∑_{k=0}^{⌊N/2⌋} 1 / ((N - 2k)! · 2^k · k!)`. -/
lemma involutionNumber_div_factorial (N : ℕ) :
    (involutionNumber N : ℝ) / (N.factorial : ℝ) = invRatioSum N := by
  induction N using Nat.twoStepInduction with
  | zero =>
    rw [involutionNumber_zero]
    unfold invRatioSum
    norm_num
  | one =>
    rw [involutionNumber_one]
    unfold invRatioSum
    norm_num
  | more N ih0 ih1 =>
    have hrec := invRatioSum_recurrence N
    rw [← ih0, ← ih1] at hrec
    have hmul :
        ((N + 2 : ℕ) : ℝ) * ((involutionNumber (N + 2) : ℝ) / ((N + 2).factorial : ℝ)) =
          (involutionNumber (N + 1) : ℝ) / ((N + 1).factorial : ℝ) +
            (involutionNumber N : ℝ) / (N.factorial : ℝ) := by
      rw [involutionNumber_add_two N]
      have hf1 : (N + 2).factorial = (N + 2) * (N + 1).factorial := Nat.factorial_succ (N + 1)
      have hf2 : (N + 1).factorial = (N + 1) * N.factorial := Nat.factorial_succ N
      rw [hf1]
      push_cast
      have hne2 : ((N : ℝ) + 2) ≠ 0 := by positivity
      have hne1 : ((N : ℝ) + 1) ≠ 0 := by positivity
      have hnf : (N.factorial : ℝ) ≠ 0 := by positivity
      have hn1f : ((N + 1).factorial : ℝ) = ((N : ℝ) + 1) * (N.factorial : ℝ) := by
        exact_mod_cast hf2
      rw [hn1f]
      field_simp
    have hne : ((N + 2 : ℕ) : ℝ) ≠ 0 := by positivity
    exact mul_left_cancel₀ hne (hmul.trans hrec.symm)

private lemma sum_range_lt_exp {y : ℝ} (hy : 0 < y) (M : ℕ) :
    ∑ i ∈ Finset.range M, y ^ i / (i.factorial : ℝ) < Real.exp y := by
  have hle := Real.sum_le_exp_of_nonneg hy.le (M + 1)
  rw [Finset.sum_range_succ] at hle
  have hpos : 0 < y ^ M / (M.factorial : ℝ) := by positivity
  linarith

/-- **Lemma 5 (Elementary Upper Bound on `I_N / N!`).**
For every `N ≥ 1`, `I_N^2 · N^N < (N!)^2 · exp(2 √N) · e^N`. -/
theorem lemma5_involution_bound {N : ℕ} (hN : 1 ≤ N) :
    (involutionNumber N : ℝ) ^ 2 * (N : ℝ) ^ N <
      (N.factorial : ℝ) ^ 2 * Real.exp (2 * Real.sqrt (N : ℝ)) * (Real.exp 1) ^ N := by
  have hNpos : (0 : ℝ) < (N : ℝ) := Nat.cast_pos.mpr (by omega)
  set x : ℝ := Real.sqrt (N : ℝ)
  have hxpos : 0 < x := Real.sqrt_pos.mpr hNpos
  have hxsq : x ^ 2 = (N : ℝ) := Real.sq_sqrt hNpos.le
  have hS1 : ∑ a ∈ Finset.range (N + 1), x ^ a / (a.factorial : ℝ) < Real.exp x :=
    sum_range_lt_exp hxpos (N + 1)
  have hS2 :
      ∑ j ∈ Finset.range (N / 2 + 1), (x ^ 2 / 2) ^ j / (j.factorial : ℝ) <
        Real.exp (x ^ 2 / 2) :=
    sum_range_lt_exp (by positivity) (N / 2 + 1)
  have hS1_nonneg : 0 ≤ ∑ a ∈ Finset.range (N + 1), x ^ a / (a.factorial : ℝ) :=
    Finset.sum_nonneg fun _ _ => by positivity
  have hS2_pos : 0 < ∑ j ∈ Finset.range (N / 2 + 1), (x ^ 2 / 2) ^ j / (j.factorial : ℝ) := by
    have h0 : 0 ∈ Finset.range (N / 2 + 1) := Finset.mem_range.mpr (Nat.zero_lt_succ _)
    have hterm0 : (0 : ℝ) < (x ^ 2 / 2) ^ 0 / ((0 : ℕ).factorial : ℝ) := by norm_num
    exact lt_of_lt_of_le hterm0
      (Finset.single_le_sum (f := fun j => (x ^ 2 / 2) ^ j / (j.factorial : ℝ))
        (fun _ _ => by positivity) h0)
  have hprod_lt :
      (∑ a ∈ Finset.range (N + 1), x ^ a / (a.factorial : ℝ)) *
          (∑ j ∈ Finset.range (N / 2 + 1), (x ^ 2 / 2) ^ j / (j.factorial : ℝ)) <
        Real.exp (x + x ^ 2 / 2) := by
    rw [Real.exp_add]
    exact mul_lt_mul'' hS1 hS2 hS1_nonneg hS2_pos.le
  have hprod_ge :
      x ^ N * invRatioSum N ≤
        (∑ a ∈ Finset.range (N + 1), x ^ a / (a.factorial : ℝ)) *
          (∑ j ∈ Finset.range (N / 2 + 1), (x ^ 2 / 2) ^ j / (j.factorial : ℝ)) := by
    rw [Finset.mul_sum, invRatioSum, Finset.mul_sum]
    refine Finset.sum_le_sum fun j hj => ?_
    rw [Finset.mem_range] at hj
    have h2j : 2 * j ≤ N := by omega
    have hterm_eq :
        x ^ N * (1 / (((N - 2 * j).factorial : ℝ) * (2 : ℝ) ^ j * (j.factorial : ℝ))) =
          (x ^ (N - 2 * j) / ((N - 2 * j).factorial : ℝ)) * ((x ^ 2 / 2) ^ j / (j.factorial : ℝ)) := by
      have hxpow : x ^ (N - 2 * j) * (x ^ 2) ^ j = x ^ N := by
        rw [← pow_mul, ← pow_add, Nat.sub_add_cancel h2j]
      rw [div_pow]
      calc
        x ^ N * (1 / (((N - 2 * j).factorial : ℝ) * (2 : ℝ) ^ j * (j.factorial : ℝ)))
            = (x ^ (N - 2 * j) * (x ^ 2) ^ j) /
                (((N - 2 * j).factorial : ℝ) * (2 : ℝ) ^ j * (j.factorial : ℝ)) := by
              rw [hxpow, mul_one_div]
        _ = (x ^ (N - 2 * j) / ((N - 2 * j).factorial : ℝ)) *
              ((x ^ 2) ^ j / (2 : ℝ) ^ j / (j.factorial : ℝ)) := by
              ring
    rw [hterm_eq]
    refine mul_le_mul_of_nonneg_right ?_ (by positivity)
    exact Finset.single_le_sum (f := fun a => x ^ a / (a.factorial : ℝ))
      (fun _ _ => by positivity) (Finset.mem_range.mpr (by omega : N - 2 * j < N + 1))
  have hmain : x ^ N * ((involutionNumber N : ℝ) / (N.factorial : ℝ)) < Real.exp (x + x ^ 2 / 2) := by
    rw [involutionNumber_div_factorial]
    exact lt_of_le_of_lt hprod_ge hprod_lt
  have hsq :=
    (pow_lt_pow_iff_left₀ (by positivity : 0 ≤ x ^ N * ((involutionNumber N : ℝ) / (N.factorial : ℝ)))
      (Real.exp_pos _).le (by norm_num : 2 ≠ 0)).mpr hmain
  have hlhs_sq :
      (x ^ N * ((involutionNumber N : ℝ) / (N.factorial : ℝ))) ^ 2 =
        (involutionNumber N : ℝ) ^ 2 * (N : ℝ) ^ N / (N.factorial : ℝ) ^ 2 := by
    have hxN2 : (x ^ N) ^ 2 = (N : ℝ) ^ N := by
      rw [← pow_mul, mul_comm, pow_mul, hxsq]
    rw [mul_pow, hxN2, div_pow]
    ring
  have hrhs_sq :
      (Real.exp (x + x ^ 2 / 2)) ^ 2 =
        Real.exp (2 * x) * (Real.exp 1) ^ N := by
    rw [sq, ← Real.exp_add]
    have hadd : (x + x ^ 2 / 2) + (x + x ^ 2 / 2) = 2 * x + (N : ℝ) := by
      rw [hxsq]; ring
    rw [hadd, Real.exp_add, ← Real.exp_nat_mul, mul_one]
  rw [hlhs_sq, hrhs_sq] at hsq
  have hfac_pos : (0 : ℝ) < (N.factorial : ℝ) ^ 2 := by positivity
  have hmul := (div_lt_iff₀ hfac_pos).mp hsq
  linarith

/-- **Lemma 6 (Elementary Rational Brackets for `e`):** `2 < e < 87 / 32`. -/
theorem lemma6_exp_one_bounds : (2 : ℝ) < Real.exp 1 ∧ Real.exp 1 < 87 / 32 := by
  constructor
  · linarith [Real.exp_one_gt_d9]
  · linarith [Real.exp_one_lt_d9]

end InvolutionsAndAnalytic

/-! ## Section 3: Hypercube-Derangement Induced-Matching Coding (Lemmas 1–3) -/

section HypercubeCoding

/-- Product index space `[C]^n × [m]`, bijectively identified with `Fin (C^n * m)`. -/
abbrev BlockIdx (C n m : ℕ) := (Fin n → Fin C) × Fin m

lemma card_blockIdx (C n m : ℕ) : Fintype.card (BlockIdx C n m) = C ^ n * m := by
  simp [BlockIdx]

/-- Canonical bijection between `[C]^n × [m]` and `Fin (C^n * m)`. -/
noncomputable def blockEquiv (C n m : ℕ) : BlockIdx C n m ≃ Fin (C ^ n * m) :=
  Fintype.equivFinOfCardEq (card_blockIdx C n m)

/-- Miss-graph relation `H ⊆ [C]^n × [C]^n`: coordinatewise derangement (`∀ r, a r ≠ b r`). -/
def missRel {C n : ℕ} (a b : Fin n → Fin C) : Prop :=
  ∀ r : Fin n, a r ≠ b r

/-- Hypercube-derangement non-adaptive selector `φ`: for `y ∈ A_a`, query every `x ∈ A_b`
with `(a, b) ∉ H`. -/
noncomputable def hypercubeSelector (C n m : ℕ) :
    Fin (C ^ n * m) → Finset (Fin (C ^ n * m)) := fun y =>
  Finset.univ.filter (fun x => ¬ missRel ((blockEquiv C n m).symm y).1 ((blockEquiv C n m).symm x).1)

lemma card_missRel_right (C n : ℕ) (a : Fin n → Fin C) :
    Fintype.card { b : Fin n → Fin C // missRel a b } = (C - 1) ^ n := by
  let e : { b : Fin n → Fin C // missRel a b } ≃ ((r : Fin n) → { c : Fin C // a r ≠ c }) :=
    { toFun := fun ⟨b, hb⟩ r => ⟨b r, hb r⟩
      invFun := fun f => ⟨fun r => (f r).1, fun r => (f r).2⟩
      left_inv := fun ⟨_, _⟩ => rfl
      right_inv := fun _ => rfl }
  rw [Fintype.card_congr e, Fintype.card_pi]
  have hcoord : ∀ r : Fin n, Fintype.card { c : Fin C // a r ≠ c } = C - 1 := by
    intro r
    have hcard : (Finset.univ.filter (fun c : Fin C => a r ≠ c)).card = C - 1 := by
      have heq : Finset.univ.filter (fun c : Fin C => a r ≠ c) = Finset.univ.erase (a r) := by
        ext c
        simp [ne_comm]
      rw [heq, Finset.card_erase_of_mem (Finset.mem_univ (a r)), Finset.card_fin]
    rwa [← Fintype.card_subtype] at hcard
  simp_rw [hcoord]
  simp

lemma card_missGraph (C n : ℕ) :
    Fintype.card { p : (Fin n → Fin C) × (Fin n → Fin C) // missRel p.1 p.2 } =
      C ^ n * (C - 1) ^ n := by
  let e :
      { p : (Fin n → Fin C) × (Fin n → Fin C) // missRel p.1 p.2 } ≃
        Σ a : (Fin n → Fin C), { b : Fin n → Fin C // missRel a b } :=
    { toFun := fun ⟨⟨a, b⟩, h⟩ => ⟨a, ⟨b, h⟩⟩
      invFun := fun ⟨a, ⟨b, h⟩⟩ => ⟨⟨a, b⟩, h⟩
      left_inv := fun ⟨⟨_, _⟩, _⟩ => rfl
      right_inv := fun ⟨_, ⟨_, _⟩⟩ => rfl }
  rw [Fintype.card_congr e, Fintype.card_sigma]
  simp_rw [card_missRel_right]
  simp

/-- **Lemma 1 (Exact Query Count and Valid Parameter Range).**
For `C ≥ 2`, `n ≥ 1`, `m ≥ 1`, every target `y` has exact query cardinality
`T = m * (C^n - (C - 1)^n)`, with `1 ≤ T ≤ N - 1`. -/
theorem lemma1_selector_card {C n m : ℕ} (hC : 2 ≤ C) (hn : 1 ≤ n) (hm : 1 ≤ m) :
    let T := m * (C ^ n - (C - 1) ^ n)
    1 ≤ T ∧ T ≤ C ^ n * m - 1 ∧
      (∀ y : Fin (C ^ n * m), (hypercubeSelector C n m y).card = T) ∧
      IsTQuerySelector T (hypercubeSelector C n m) := by
  intro T
  have hlt : (C - 1) ^ n < C ^ n := Nat.pow_lt_pow_left (by omega) (by omega)
  have hpos1 : 1 ≤ (C - 1) ^ n := Nat.one_le_pow n (C - 1) (by omega)
  have hT_ge : 1 ≤ T := by
    have hdiff : 1 ≤ C ^ n - (C - 1) ^ n := by omega
    exact Nat.le_trans (by omega : 1 ≤ 1 * 1) (Nat.mul_le_mul hm hdiff)
  have hT_le : T ≤ C ^ n * m - 1 := by
    have h1 : m * (C ^ n - (C - 1) ^ n) + m * (C - 1) ^ n = m * C ^ n := by
      rw [← Nat.mul_add, Nat.sub_add_cancel hlt.le]
    have h2 : 1 ≤ m * (C - 1) ^ n := Nat.le_trans (by omega : 1 ≤ 1 * 1) (Nat.mul_le_mul hm hpos1)
    rw [mul_comm (C ^ n) m]
    omega
  have hcard : ∀ y : Fin (C ^ n * m), (hypercubeSelector C n m y).card = T := by
    intro y
    set a := ((blockEquiv C n m).symm y).1
    unfold hypercubeSelector
    rw [← Fintype.card_subtype]
    let e :
        { x : Fin (C ^ n * m) // ¬ missRel a ((blockEquiv C n m).symm x).1 } ≃
          { b : Fin n → Fin C // ¬ missRel a b } × Fin m :=
      { toFun := fun ⟨x, hx⟩ => ⟨⟨((blockEquiv C n m).symm x).1, hx⟩, ((blockEquiv C n m).symm x).2⟩
        invFun := fun ⟨⟨b, hb⟩, u⟩ => ⟨blockEquiv C n m (b, u), by simpa using hb⟩
        left_inv := fun ⟨x, _⟩ => Subtype.ext (by simp)
        right_inv := fun ⟨⟨b, _⟩, u⟩ => by
          apply Prod.ext
          · apply Subtype.ext; simp
          · simp }
    rw [Fintype.card_congr e, Fintype.card_prod, Fintype.card_fin]
    have hcompl :
        Fintype.card { b : Fin n → Fin C // ¬ missRel a b } +
          Fintype.card { b : Fin n → Fin C // missRel a b } =
        Fintype.card (Fin n → Fin C) := by
      have h := Fintype.card_subtype_compl (fun b : Fin n → Fin C => missRel a b)
      have hle : Fintype.card { b : Fin n → Fin C // missRel a b } ≤ Fintype.card (Fin n → Fin C) :=
        Fintype.card_le_of_injective Subtype.val Subtype.val_injective
      omega
    rw [card_missRel_right, Fintype.card_pi_const, Fintype.card_fin] at hcompl
    have hsub : Fintype.card { b : Fin n → Fin C // ¬ missRel a b } = C ^ n - (C - 1) ^ n :=
      Nat.eq_sub_of_add_eq hcompl
    rw [hsub, mul_comm]
  exact ⟨hT_ge, hT_le, hcard, fun y => (hcard y).le⟩

/-- Unordered 2-element subsets of `[C]`. -/
abbrev Pair2 (C : ℕ) := { s : Finset (Fin C) // s.card = 2 }

/-- Matching index set `𝒫 = (C choose 2)^n`. -/
abbrev MatchIdx (C n : ℕ) := Fin n → Pair2 C

lemma card_pair2 (C : ℕ) : Fintype.card (Pair2 C) = C.choose 2 := by
  have h : (Finset.powersetCard 2 (Finset.univ : Finset (Fin C))).card = C.choose 2 := by
    rw [Finset.card_powersetCard, Finset.card_fin]
  have heq : Finset.powersetCard 2 (Finset.univ : Finset (Fin C)) =
      Finset.univ.filter (fun s : Finset (Fin C) => s.card = 2) := by
    ext s
    simp [Finset.mem_powersetCard]
  rw [heq, ← Fintype.card_subtype] at h
  exact h

lemma card_matchIdx (C n : ℕ) : Fintype.card (MatchIdx C n) = (C.choose 2) ^ n := by
  rw [Fintype.card_pi_const, card_pair2]

/-- Induced matching `ℳ_P`: pairs `(a, b)` whose coordinate pairs `{a_r, b_r}` equal `P_r`. -/
def inMatching {C n : ℕ} (P : MatchIdx C n) (p : (Fin n → Fin C) × (Fin n → Fin C)) : Prop :=
  ∀ r : Fin n, ({p.1 r, p.2 r} : Finset (Fin C)) = (P r).1

/-- The unique matching index `P` containing a miss-graph edge `(a, b) ∈ H`. -/
def matchingOfMiss {C n : ℕ} {a b : Fin n → Fin C} (h : missRel a b) : MatchIdx C n :=
  fun r => ⟨{a r, b r}, Finset.card_pair (h r)⟩

lemma inMatching_matchingOfMiss {C n : ℕ} {a b : Fin n → Fin C} (h : missRel a b) :
    inMatching (matchingOfMiss h) (a, b) :=
  fun _ => rfl

/-- **Lemma 2 (Bipartite Induced-Matching Partition):**
1. Every `(a, b) ∈ ℳ_P` belongs to `H`.
2. For any two distinct pairs `(a, b), (a', b') ∈ ℳ_P`, `(a, b') ∉ H`. -/
lemma lemma2_inMatching_missRel {C n : ℕ} {P : MatchIdx C n}
    {a b : Fin n → Fin C} (h : inMatching P (a, b)) : missRel a b := by
  intro r hEq
  have hcard : ({a r, b r} : Finset (Fin C)).card = 2 := by
    rw [h r]
    exact (P r).2
  rw [hEq, Finset.pair_eq_singleton, Finset.card_singleton] at hcard
  omega

lemma lemma2_induced_matching {C n : ℕ} {P : MatchIdx C n}
    {a b a' b' : Fin n → Fin C}
    (h1 : inMatching P (a, b)) (h2 : inMatching P (a', b')) (hne : (a, b) ≠ (a', b')) :
    ¬ missRel a b' := by
  have ha_ne : a ≠ a' := by
    intro ha
    apply hne
    apply Prod.ext ha
    funext r
    have hpair : ({a r, b r} : Finset (Fin C)) = {a r, b' r} := by
      rw [h1 r, ← h2 r, ha]
    have hne1 : a r ≠ b r := lemma2_inMatching_missRel h1 r
    have hne2 : a r ≠ b' r := by rw [ha]; exact lemma2_inMatching_missRel h2 r
    have hmem : b r ∈ ({a r, b' r} : Finset (Fin C)) := by
      rw [← hpair]; exact Finset.mem_insert_of_mem (Finset.mem_singleton_self _)
    simp only [Finset.mem_insert, Finset.mem_singleton] at hmem
    rcases hmem with hba | hbb'
    · exact absurd hba.symm hne1
    · exact hbb'
  have hr : ∃ r : Fin n, a r ≠ a' r := by
    by_contra hall
    push Not at hall
    exact ha_ne (funext hall)
  obtain ⟨r, hrar⟩ := hr
  intro hmiss
  have hmem : a r ∈ ({a' r, b' r} : Finset (Fin C)) := by
    rw [h2 r, ← h1 r]
    exact Finset.mem_insert_self _ _
  simp only [Finset.mem_insert, Finset.mem_singleton] at hmem
  rcases hmem with h1' | h2'
  · exact hrar h1'
  · exact hmiss r h2'

/-- Local cross-block restriction `D_{a, b}(π) = {(u, w) ∈ [m]^2 : π(id(b)m + u) = id(a)m + w}`. -/
noncomputable def crossBlock {C n m : ℕ} (π : Equiv.Perm (Fin (C ^ n * m)))
    (a b : Fin n → Fin C) : Finset (Fin m × Fin m) :=
  Finset.univ.filter (fun p : Fin m × Fin m =>
    π (blockEquiv C n m (b, p.1)) = blockEquiv C n m (a, p.2))

/-- Balanced permutations `𝒮 = {π ∈ S_N : ∀ (a, b) ∈ H, |D_{a, b}(π)| ≤ k_max}`. -/
noncomputable def balancedPerms (C n m kmax : ℕ) : Finset (Equiv.Perm (Fin (C ^ n * m))) :=
  Finset.univ.filter (fun π => ∀ a b : Fin n → Fin C, missRel a b → (crossBlock π a b).card ≤ kmax)

/-- Universal code space `𝒰 = { S ⊆ [m] × [m] : |S| ≤ k_max }`. -/
abbrev CodeSpace (m kmax : ℕ) := { S : Finset (Fin m × Fin m) // S.card ≤ kmax }

lemma codeSpace_card_pos (m kmax : ℕ) : 0 < Fintype.card (CodeSpace m kmax) := by
  exact Fintype.card_pos_iff.mpr ⟨⟨∅, Nat.zero_le kmax⟩⟩

private lemma choose_mul_factorial_eq_desc (n k : ℕ) :
    n.choose k * k.factorial = n.descFactorial k := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Nat.descFactorial_succ, ← ih, Nat.factorial_succ]
    have hch := Nat.choose_succ_right_eq n k
    calc
      n.choose (k + 1) * ((k + 1) * k.factorial)
          = (n.choose (k + 1) * (k + 1)) * k.factorial := by ring
      _ = (n.choose k * (n - k)) * k.factorial := by rw [hch]
      _ = (n - k) * (n.choose k * k.factorial) := by ring

/-- Analytical upper bound `|𝒰| ≤ (k_max + 1) · m^(2 k_max)` (for `m ≥ 1`). -/
lemma codeSpace_card_le {m kmax : ℕ} (hm : 1 ≤ m) :
    Fintype.card (CodeSpace m kmax) ≤ (kmax + 1) * m ^ (2 * kmax) := by
  have hfib :=
    Finset.card_eq_sum_card_fiberwise
      (f := fun S : CodeSpace m kmax => S.1.card)
      (s := (Finset.univ : Finset (CodeSpace m kmax)))
      (t := Finset.range (kmax + 1))
      (fun S _ => Finset.mem_range.mpr (Nat.lt_succ_of_le S.2))
  rw [Finset.card_univ] at hfib
  rw [hfib]
  have hterm : ∀ j ∈ Finset.range (kmax + 1),
      (Finset.univ.filter (fun S : CodeSpace m kmax => S.1.card = j)).card ≤ m ^ (2 * kmax) := by
    intro j hj
    rw [Finset.mem_range] at hj
    have hcard_j :
        (Finset.univ.filter (fun S : CodeSpace m kmax => S.1.card = j)).card =
          (m * m).choose j := by
      let e :
          { S : CodeSpace m kmax // S.1.card = j } ≃
            { S : Finset (Fin m × Fin m) // S.card = j } :=
        { toFun := fun ⟨⟨S, _⟩, hS⟩ => ⟨S, hS⟩
          invFun := fun ⟨S, hS⟩ => ⟨⟨S, by omega⟩, hS⟩
          left_inv := fun ⟨⟨_, _⟩, _⟩ => rfl
          right_inv := fun ⟨_, _⟩ => rfl }
      rw [← Fintype.card_subtype, Fintype.card_congr e, Fintype.card_subtype]
      have heq : Finset.univ.filter (fun S : Finset (Fin m × Fin m) => S.card = j) =
          Finset.powersetCard j Finset.univ := by
        ext S; simp [Finset.mem_powersetCard]
      rw [heq, Finset.card_powersetCard, Finset.card_univ, Fintype.card_prod, Fintype.card_fin]
    rw [hcard_j]
    have hch : (m * m).choose j ≤ (m * m) ^ j := by
      have hdesc : (m * m).choose j * j.factorial = (m * m).descFactorial j :=
        choose_mul_factorial_eq_desc (m * m) j
      have hfac : 1 ≤ j.factorial := Nat.factorial_pos j
      have h1 : (m * m).choose j ≤ (m * m).choose j * j.factorial := Nat.le_mul_of_pos_right _ hfac
      exact le_trans h1 (hdesc ▸ Nat.descFactorial_le_pow (m * m) j)
    have hpow : (m * m) ^ j ≤ m ^ (2 * kmax) := by
      have hm2 : m * m = m ^ 2 := (sq m).symm
      rw [hm2, ← pow_mul]
      exact Nat.pow_le_pow_right hm (by omega)
    exact le_trans hch hpow
  calc
    ∑ j ∈ Finset.range (kmax + 1),
        (Finset.univ.filter (fun S : CodeSpace m kmax => S.1.card = j)).card
        ≤ ∑ _j ∈ Finset.range (kmax + 1), m ^ (2 * kmax) := Finset.sum_le_sum hterm
    _ = (kmax + 1) * m ^ (2 * kmax) := by rw [Finset.sum_const, Finset.card_range, smul_eq_mul]

/-- **Lemma 3 (Every Fiber of `Φ` is an Independent Set in `G_φ` and Pigeonhole Bound):**
`|𝒮| ≤ |𝒰|^R · α(G_φ)`. -/
theorem lemma3_indepNum_ge (C n m kmax : ℕ) :
    (balancedPerms C n m kmax).card ≤
      (Fintype.card (CodeSpace m kmax)) ^ ((C.choose 2) ^ n) *
        independenceNumber (hypercubeSelector C n m) := by
  set U := Fintype.card (CodeSpace m kmax)
  have hUpos : 0 < U := codeSpace_card_pos m kmax
  have : NeZero U := ⟨hUpos.ne'⟩
  let enc : CodeSpace m kmax ≃ ZMod U := Fintype.equivOfCardEq (ZMod.card U).symm
  let encBlock : Finset (Fin m × Fin m) → ZMod U := fun S =>
    if h : S.card ≤ kmax then enc ⟨S, h⟩ else 0
  let Φ : Equiv.Perm (Fin (C ^ n * m)) → (MatchIdx C n → ZMod U) := fun π P =>
    ∑ p ∈ Finset.univ.filter (inMatching P), encBlock (crossBlock π p.1 p.2)
  have hfiber_indep : ∀ v : MatchIdx C n → ZMod U,
      IsIndependentSet (hypercubeSelector C n m)
        ((balancedPerms C n m kmax).filter (fun π => Φ π = v)) := by
    intro v
    rw [isIndependentSet_iff]
    intro π hπ τ hτ y hagree
    rw [Finset.mem_filter] at hπ hτ
    obtain ⟨hπbal, hπv⟩ := hπ
    obtain ⟨hτbal, hτv⟩ := hτ
    set x := π.symm y
    have hπx : π x = y := π.apply_symm_apply y
    set a := ((blockEquiv C n m).symm y).1
    set w0 := ((blockEquiv C n m).symm y).2
    set b := ((blockEquiv C n m).symm x).1
    set u0 := ((blockEquiv C n m).symm x).2
    have hx_eq : blockEquiv C n m (b, u0) = x := by simp [b, u0]
    have hy_eq : blockEquiv C n m (a, w0) = y := by simp [a, w0]
    by_cases hmiss : missRel a b
    · let P := matchingOfMiss hmiss
      have hab_mem : (a, b) ∈ Finset.univ.filter (inMatching P) :=
        Finset.mem_filter.mpr ⟨Finset.mem_univ _, inMatching_matchingOfMiss hmiss⟩
      have hother : ∀ p ∈ (Finset.univ.filter (inMatching P)).erase (a, b),
          encBlock (crossBlock π p.1 p.2) = encBlock (crossBlock τ p.1 p.2) := by
        intro p hp
        rw [Finset.mem_erase, Finset.mem_filter] at hp
        obtain ⟨hpne, _, hpin⟩ := hp
        have hnotmiss : ¬ missRel a p.2 :=
          lemma2_induced_matching (inMatching_matchingOfMiss hmiss) hpin hpne.symm
        have hcross : crossBlock π p.1 p.2 = crossBlock τ p.1 p.2 := by
          ext ⟨u, w⟩
          simp only [crossBlock, Finset.mem_filter, Finset.mem_univ, true_and]
          have hmem_sel : blockEquiv C n m (p.2, u) ∈ hypercubeSelector C n m y := by
            simp only [hypercubeSelector, Finset.mem_filter, Finset.mem_univ, true_and,
              Equiv.symm_apply_apply]
            exact hnotmiss
          rw [hagree _ hmem_sel]
        rw [hcross]
      have hΦeq : Φ π P = Φ τ P := by rw [hπv, hτv]
      have hsumπ := Finset.add_sum_erase (Finset.univ.filter (inMatching P))
        (fun p => encBlock (crossBlock π p.1 p.2)) hab_mem
      have hsumτ := Finset.add_sum_erase (Finset.univ.filter (inMatching P))
        (fun p => encBlock (crossBlock τ p.1 p.2)) hab_mem
      have hsum_erased :
          (∑ p ∈ (Finset.univ.filter (inMatching P)).erase (a, b), encBlock (crossBlock π p.1 p.2)) =
            ∑ p ∈ (Finset.univ.filter (inMatching P)).erase (a, b), encBlock (crossBlock τ p.1 p.2) :=
        Finset.sum_congr rfl hother
      have henc_eq : encBlock (crossBlock π a b) = encBlock (crossBlock τ a b) := by
        have h1 : encBlock (crossBlock π a b) +
            ∑ p ∈ (Finset.univ.filter (inMatching P)).erase (a, b), encBlock (crossBlock π p.1 p.2) =
            encBlock (crossBlock τ a b) +
            ∑ p ∈ (Finset.univ.filter (inMatching P)).erase (a, b), encBlock (crossBlock τ p.1 p.2) := by
          rw [hsumπ, hsumτ]
          exact hΦeq
        rw [hsum_erased] at h1
        exact add_right_cancel h1
      rw [balancedPerms, Finset.mem_filter] at hπbal hτbal
      have hπc : (crossBlock π a b).card ≤ kmax := hπbal.2 a b hmiss
      have hτc : (crossBlock τ a b).card ≤ kmax := hτbal.2 a b hmiss
      have hcross_eq : crossBlock π a b = crossBlock τ a b := by
        simp only [encBlock, hπc, hτc, ↓reduceDIte] at henc_eq
        exact congrArg Subtype.val (enc.injective henc_eq)
      have hmemπ : (u0, w0) ∈ crossBlock π a b := by
        simp only [crossBlock, Finset.mem_filter, Finset.mem_univ, true_and, hx_eq, hy_eq, hπx]
      have hmemτ : (u0, w0) ∈ crossBlock τ a b := hcross_eq ▸ hmemπ
      simp only [crossBlock, Finset.mem_filter, Finset.mem_univ, true_and, hx_eq, hy_eq] at hmemτ
      have hτinv : τ.symm y = x := by
        apply τ.injective
        rw [τ.apply_symm_apply, hmemτ]
      exact hτinv.symm
    · have hx_sel : x ∈ hypercubeSelector C n m y := by
        simp only [hypercubeSelector, Finset.mem_filter, Finset.mem_univ, true_and]
        exact hmiss
      have hτx : τ x = y := by rw [← hagree x hx_sel, hπx]
      have hτinv : τ.symm y = x := by
        apply τ.injective
        rw [τ.apply_symm_apply, hτx]
      exact hτinv.symm
  have hfib :=
    Finset.card_eq_sum_card_fiberwise
      (f := Φ) (s := balancedPerms C n m kmax) (t := (Finset.univ : Finset (MatchIdx C n → ZMod U)))
      (fun _ _ => Finset.mem_univ _)
  rw [hfib]
  calc
    ∑ v : MatchIdx C n → ZMod U,
        ((balancedPerms C n m kmax).filter (fun π => Φ π = v)).card
        ≤ ∑ _v : MatchIdx C n → ZMod U, independenceNumber (hypercubeSelector C n m) :=
          Finset.sum_le_sum fun v _ => card_le_independenceNumber (hfiber_indep v)
    _ = Fintype.card (MatchIdx C n → ZMod U) * independenceNumber (hypercubeSelector C n m) := by
          rw [Finset.sum_const, Finset.card_univ, smul_eq_mul]
    _ = U ^ ((C.choose 2) ^ n) * independenceNumber (hypercubeSelector C n m) := by
          rw [Fintype.card_fun, card_matchIdx, ZMod.card]

end HypercubeCoding

/-! ## Section 4: Exact Permutation Union Bound (Lemma 4) -/

section UnionBoundLemma4

private lemma card_equiv_of_card_eq {α β : Type*} [Fintype α] [Fintype β]
    [Fintype (α ≃ β)] {k : ℕ} (hα : Fintype.card α = k) (hβ : Fintype.card β = k) :
    Fintype.card (α ≃ β) = k.factorial := by
  let eα : α ≃ Fin k := Fintype.equivFinOfCardEq hα
  let eβ : β ≃ Fin k := Fintype.equivFinOfCardEq hβ
  let e : (α ≃ β) ≃ Equiv.Perm (Fin k) :=
    { toFun := fun f => eα.symm.trans (f.trans eβ)
      invFun := fun σ => eα.trans (σ.trans eβ.symm)
      left_inv := fun f => by ext x; simp
      right_inv := fun σ => by ext i; simp }
  rw [Fintype.card_congr e, Fintype.card_perm, Fintype.card_fin]

/-- Exact count of permutations `π ∈ S_N` mapping an `r`-subset `S` into an `r`-subset `T`
is `r! · (N - r)!`. -/
lemma card_perm_mapsTo {N r : ℕ} (S T : Finset (Fin N)) (hS : S.card = r) (hT : T.card = r) :
    Fintype.card { π : Equiv.Perm (Fin N) // ∀ x ∈ S, π x ∈ T } =
      r.factorial * (N - r).factorial := by
  have hiff : ∀ (π : Equiv.Perm (Fin N)), (∀ x ∈ S, π x ∈ T) → ∀ x : Fin N, π x ∈ T ↔ x ∈ S := by
    intro π hmaps
    have himg : S.image π = T := by
      apply Finset.eq_of_subset_of_card_le
      · intro y hy
        rw [Finset.mem_image] at hy
        rcases hy with ⟨x, hx, rfl⟩
        exact hmaps x hx
      · rw [Finset.card_image_of_injective S π.injective, hS, hT]
    intro x
    constructor
    · intro hπx
      rw [← himg, Finset.mem_image] at hπx
      rcases hπx with ⟨x', hx', hEq⟩
      rwa [← π.injective hEq]
    · exact hmaps x
  let e :
      { π : Equiv.Perm (Fin N) // ∀ x ∈ S, π x ∈ T } ≃
        ({ x : Fin N // x ∈ S } ≃ { y : Fin N // y ∈ T }) ×
          ({ x : Fin N // x ∉ S } ≃ { y : Fin N // y ∉ T }) :=
    { toFun := fun ⟨π, hmaps⟩ =>
        have hmem := hiff π hmaps
        have hsymm : ∀ y : Fin N, π.symm y ∈ S ↔ y ∈ T := fun y => by
          rw [← hmem (π.symm y), π.apply_symm_apply]
        ( { toFun := fun ⟨x, hx⟩ => ⟨π x, hmaps x hx⟩
            invFun := fun ⟨y, hy⟩ => ⟨π.symm y, (hsymm y).mpr hy⟩
            left_inv := fun ⟨x, _⟩ => Subtype.ext (π.symm_apply_apply x)
            right_inv := fun ⟨y, _⟩ => Subtype.ext (π.apply_symm_apply y) },
          { toFun := fun ⟨x, hx⟩ => ⟨π x, fun h => hx ((hmem x).mp h)⟩
            invFun := fun ⟨y, hy⟩ => ⟨π.symm y, fun h => hy ((hsymm y).mp h)⟩
            left_inv := fun ⟨x, _⟩ => Subtype.ext (π.symm_apply_apply x)
            right_inv := fun ⟨y, _⟩ => Subtype.ext (π.apply_symm_apply y) } )
      invFun := fun ⟨f1, f2⟩ =>
        let toF : Fin N → Fin N := fun x =>
          if hx : x ∈ S then (f1 ⟨x, hx⟩).1 else (f2 ⟨x, hx⟩).1
        let invF : Fin N → Fin N := fun y =>
          if hy : y ∈ T then (f1.symm ⟨y, hy⟩).1 else (f2.symm ⟨y, hy⟩).1
        let π : Equiv.Perm (Fin N) :=
          { toFun := toF
            invFun := invF
            left_inv := fun x => by
              by_cases hx : x ∈ S
              · have h1 : (f1 ⟨x, hx⟩).1 ∈ T := (f1 ⟨x, hx⟩).2
                simp only [toF, invF, hx, h1, ↓reduceDIte]
                exact congrArg Subtype.val (f1.symm_apply_apply ⟨x, hx⟩)
              · have h2 : (f2 ⟨x, hx⟩).1 ∉ T := (f2 ⟨x, hx⟩).2
                simp only [toF, invF, hx, h2, ↓reduceDIte]
                exact congrArg Subtype.val (f2.symm_apply_apply ⟨x, hx⟩)
            right_inv := fun y => by
              by_cases hy : y ∈ T
              · have h1 : (f1.symm ⟨y, hy⟩).1 ∈ S := (f1.symm ⟨y, hy⟩).2
                simp only [toF, invF, hy, h1, ↓reduceDIte]
                exact congrArg Subtype.val (f1.apply_symm_apply ⟨y, hy⟩)
              · have h2 : (f2.symm ⟨y, hy⟩).1 ∉ S := (f2.symm ⟨y, hy⟩).2
                simp only [toF, invF, hy, h2, ↓reduceDIte]
                exact congrArg Subtype.val (f2.apply_symm_apply ⟨y, hy⟩) }
        ⟨π, fun x hx => by
          simp only [π, Equiv.coe_fn_mk, toF, hx, ↓reduceDIte]
          exact (f1 ⟨x, hx⟩).2⟩
      left_inv := fun ⟨π, hmaps⟩ => by
        apply Subtype.ext
        ext x
        by_cases hx : x ∈ S
        · simp only [Equiv.coe_fn_mk, hx, ↓reduceDIte]
        · simp only [Equiv.coe_fn_mk, hx, ↓reduceDIte]
      right_inv := fun ⟨f1, f2⟩ => by
        apply Prod.ext
        · ext ⟨x, hx⟩
          simp only [Equiv.coe_fn_mk, hx, ↓reduceDIte]
        · ext ⟨x, hx⟩
          simp only [Equiv.coe_fn_mk, hx, ↓reduceDIte] }
  rw [Fintype.card_congr e, Fintype.card_prod]
  have hS1 : Fintype.card ↥S = r := by simpa using hS
  have hT1 : Fintype.card ↥T = r := by simpa using hT
  have hS2 : Fintype.card { x : Fin N // x ∉ S } = N - r := by simp [hS]
  have hT2 : Fintype.card { y : Fin N // y ∉ T } = N - r := by simp [hT]
  rw [card_equiv_of_card_eq hS1 hT1, card_equiv_of_card_eq hS2 hT2]

/-- Single bad-event bound for a fixed pair `(a, b)`:
`|{π ∈ S_N : r ≤ |D_{a,b}(π)|}| ≤ C(m, r)^2 · r! · (N - r)!`. -/
lemma lemma4_bad_card_le (C n m r : ℕ) (a b : Fin n → Fin C) :
    (Finset.univ.filter (fun π : Equiv.Perm (Fin (C ^ n * m)) => r ≤ (crossBlock π a b).card)).card ≤
      (m.choose r) ^ 2 * (r.factorial * (C ^ n * m - r).factorial) := by
  let pairs := (Finset.powersetCard r (Finset.univ : Finset (Fin m))) ×ˢ
    (Finset.powersetCard r (Finset.univ : Finset (Fin m)))
  let liftB : Finset (Fin m) → Finset (Fin (C ^ n * m)) := fun S =>
    S.image (fun u => blockEquiv C n m (b, u))
  let liftA : Finset (Fin m) → Finset (Fin (C ^ n * m)) := fun T =>
    T.image (fun w => blockEquiv C n m (a, w))
  have hsub :
      Finset.univ.filter (fun π : Equiv.Perm (Fin (C ^ n * m)) => r ≤ (crossBlock π a b).card) ⊆
        pairs.biUnion (fun ST =>
          Finset.univ.filter (fun π : Equiv.Perm (Fin (C ^ n * m)) =>
            ∀ x ∈ liftB ST.1, π x ∈ liftA ST.2)) := by
    intro π hπ
    rw [Finset.mem_filter] at hπ
    obtain ⟨D, hDsub, hDcard⟩ := Finset.exists_subset_card_eq hπ.2
    let S : Finset (Fin m) := D.image Prod.fst
    let T : Finset (Fin m) := D.image Prod.snd
    have hD_in : ∀ p ∈ D, π (blockEquiv C n m (b, p.1)) = blockEquiv C n m (a, p.2) := by
      intro p hp
      have hm := hDsub hp
      rw [crossBlock, Finset.mem_filter] at hm
      exact hm.2
    have hS_inj : Set.InjOn Prod.fst (D : Set (Fin m × Fin m)) := by
      intro p1 hp1 p2 hp2 hfst
      have h1 := hD_in p1 hp1
      have h2 := hD_in p2 hp2
      rw [hfst] at h1
      have hEq := (blockEquiv C n m).injective (h1.symm.trans h2)
      exact Prod.ext hfst (congrArg (fun z : BlockIdx C n m => z.2) hEq)
    have hT_inj : Set.InjOn Prod.snd (D : Set (Fin m × Fin m)) := by
      intro p1 hp1 p2 hp2 hsnd
      have h1 := hD_in p1 hp1
      have h2 := hD_in p2 hp2
      rw [hsnd] at h1
      have hEq := (blockEquiv C n m).injective (π.injective (h1.trans h2.symm))
      exact Prod.ext (congrArg (fun z : BlockIdx C n m => z.2) hEq) hsnd
    have hScard : S.card = r := by rw [Finset.card_image_of_injOn hS_inj, hDcard]
    have hTcard : T.card = r := by rw [Finset.card_image_of_injOn hT_inj, hDcard]
    rw [Finset.mem_biUnion]
    refine ⟨(S, T), ?_, ?_⟩
    · simp only [pairs, Finset.mem_product, Finset.mem_powersetCard, Finset.subset_univ, true_and]
      exact ⟨hScard, hTcard⟩
    · rw [Finset.mem_filter]
      refine ⟨Finset.mem_univ _, fun x hx => ?_⟩
      simp only [liftB, Finset.mem_image] at hx
      rcases hx with ⟨u, hu, rfl⟩
      simp only [S, Finset.mem_image] at hu
      rcases hu with ⟨⟨u', w'⟩, hmemD, hEq⟩
      dsimp only at hEq
      subst hEq
      rw [hD_in (u', w') hmemD]
      simp only [liftA, Finset.mem_image]
      refine ⟨w', ?_, rfl⟩
      exact Finset.mem_image.mpr ⟨(u', w'), hmemD, rfl⟩
  have hfiber : ∀ ST ∈ pairs,
      (Finset.univ.filter (fun π : Equiv.Perm (Fin (C ^ n * m)) =>
        ∀ x ∈ liftB ST.1, π x ∈ liftA ST.2)).card =
      r.factorial * (C ^ n * m - r).factorial := by
    intro ⟨S, T⟩ hST
    simp only [pairs, Finset.mem_product, Finset.mem_powersetCard] at hST
    have hScard : (liftB S).card = r := by
      rw [Finset.card_image_of_injective S (fun u1 u2 h => congrArg Prod.snd ((blockEquiv C n m).injective h)),
        hST.1.2]
    have hTcard : (liftA T).card = r := by
      rw [Finset.card_image_of_injective T (fun w1 w2 h => congrArg Prod.snd ((blockEquiv C n m).injective h)),
        hST.2.2]
    rw [← Fintype.card_subtype]
    exact card_perm_mapsTo (liftB S) (liftA T) hScard hTcard
  calc
    (Finset.univ.filter (fun π : Equiv.Perm (Fin (C ^ n * m)) => r ≤ (crossBlock π a b).card)).card
        ≤ (pairs.biUnion (fun ST =>
            Finset.univ.filter (fun π : Equiv.Perm (Fin (C ^ n * m)) =>
              ∀ x ∈ liftB ST.1, π x ∈ liftA ST.2))).card := Finset.card_le_card hsub
    _ ≤ ∑ ST ∈ pairs,
          (Finset.univ.filter (fun π : Equiv.Perm (Fin (C ^ n * m)) =>
            ∀ x ∈ liftB ST.1, π x ∈ liftA ST.2)).card := Finset.card_biUnion_le
    _ = ∑ _ST ∈ pairs, (r.factorial * (C ^ n * m - r).factorial) := Finset.sum_congr rfl hfiber
    _ = pairs.card * (r.factorial * (C ^ n * m - r).factorial) := by
          rw [Finset.sum_const, smul_eq_mul]
    _ = (m.choose r) ^ 2 * (r.factorial * (C ^ n * m - r).factorial) := by
          simp only [pairs, Finset.card_product, Finset.card_powersetCard, Finset.card_fin, sq]

/-- **Lemma 4 (Exact Union Bound on `|𝒮|`):**
For `r = k_max + 1`, `N! ≤ |𝒮| + |H| · C(m, r)^2 · r! · (N - r)!`. -/
theorem lemma4_balancedPerms_ge (C n m kmax : ℕ) :
    (C ^ n * m).factorial ≤
      (balancedPerms C n m kmax).card +
        C ^ n * (C - 1) ^ n *
          ((m.choose (kmax + 1)) ^ 2 * ((kmax + 1).factorial * (C ^ n * m - (kmax + 1)).factorial)) := by
  let Hset := Finset.univ.filter (fun p : (Fin n → Fin C) × (Fin n → Fin C) => missRel p.1 p.2)
  let bad := Finset.univ.filter (fun π : Equiv.Perm (Fin (C ^ n * m)) =>
    π ∉ balancedPerms C n m kmax)
  have hpart : (C ^ n * m).factorial = (balancedPerms C n m kmax).card + bad.card := by
    have h1 : (Finset.univ : Finset (Equiv.Perm (Fin (C ^ n * m)))).card =
        (balancedPerms C n m kmax).card + bad.card := by
      have hdisj : Disjoint (balancedPerms C n m kmax) bad := by
        rw [Finset.disjoint_left]
        intro π h1 h2
        rw [Finset.mem_filter] at h2
        exact h2.2 h1
      rw [← Finset.card_union_of_disjoint hdisj]
      congr 1
      ext π
      by_cases h : π ∈ balancedPerms C n m kmax <;> simp [bad, h]
    rw [Finset.card_univ, Fintype.card_perm, Fintype.card_fin] at h1
    exact h1
  have hbad_sub : bad ⊆ Hset.biUnion (fun p =>
      Finset.univ.filter (fun π : Equiv.Perm (Fin (C ^ n * m)) =>
        kmax + 1 ≤ (crossBlock π p.1 p.2).card)) := by
    intro π hπ
    rw [Finset.mem_filter] at hπ
    have hnot := hπ.2
    simp only [balancedPerms, Finset.mem_filter, Finset.mem_univ, true_and] at hnot
    push Not at hnot
    rcases hnot with ⟨a, b, hmiss, hlt⟩
    rw [Finset.mem_biUnion]
    exact ⟨(a, b), Finset.mem_filter.mpr ⟨Finset.mem_univ _, hmiss⟩,
      Finset.mem_filter.mpr ⟨Finset.mem_univ _, by dsimp only; omega⟩⟩
  have hbad_le : bad.card ≤
      C ^ n * (C - 1) ^ n *
        ((m.choose (kmax + 1)) ^ 2 * ((kmax + 1).factorial * (C ^ n * m - (kmax + 1)).factorial)) := by
    calc
      bad.card ≤ (Hset.biUnion (fun p =>
          Finset.univ.filter (fun π : Equiv.Perm (Fin (C ^ n * m)) =>
            kmax + 1 ≤ (crossBlock π p.1 p.2).card))).card := Finset.card_le_card hbad_sub
      _ ≤ ∑ p ∈ Hset,
            (Finset.univ.filter (fun π : Equiv.Perm (Fin (C ^ n * m)) =>
              kmax + 1 ≤ (crossBlock π p.1 p.2).card)).card := Finset.card_biUnion_le
      _ ≤ ∑ _p ∈ Hset,
            ((m.choose (kmax + 1)) ^ 2 *
              ((kmax + 1).factorial * (C ^ n * m - (kmax + 1)).factorial)) :=
            Finset.sum_le_sum fun p _ => lemma4_bad_card_le C n m (kmax + 1) p.1 p.2
      _ = Hset.card *
            ((m.choose (kmax + 1)) ^ 2 *
              ((kmax + 1).factorial * (C ^ n * m - (kmax + 1)).factorial)) := by
            rw [Finset.sum_const, smul_eq_mul]
      _ = C ^ n * (C - 1) ^ n *
            ((m.choose (kmax + 1)) ^ 2 *
              ((kmax + 1).factorial * (C ^ n * m - (kmax + 1)).factorial)) := by
            rw [← Fintype.card_subtype, card_missGraph]
  omega

/-- Elementary binomial scaling: for `1 ≤ K` and `r ≤ m`, `C(m, r) · K^r ≤ C(K · m, r)`. -/
lemma choose_mul_pow_le_choose_mul {K m r : ℕ} (hK : 1 ≤ K) :
    m.choose r * K ^ r ≤ (K * m).choose r := by
  have hdesc : m.descFactorial r * K ^ r ≤ (K * m).descFactorial r := by
    induction r with
    | zero => simp
    | succ r ih =>
      rw [Nat.descFactorial_succ, Nat.descFactorial_succ, pow_succ]
      have hterm : (m - r) * K ≤ K * m - r := by
        rw [Nat.mul_comm (m - r) K, Nat.mul_sub_left_distrib]
        have h1 : r ≤ K * r := Nat.le_mul_of_pos_left r hK
        exact Nat.sub_le_sub_left h1 (K * m)
      calc
        (m - r) * m.descFactorial r * (K ^ r * K)
            = ((m - r) * K) * (m.descFactorial r * K ^ r) := by ring
        _ ≤ (K * m - r) * (K * m).descFactorial r := Nat.mul_le_mul hterm ih
  have hmul : (m.choose r * K ^ r) * r.factorial ≤ (K * m).choose r * r.factorial := by
    calc
      (m.choose r * K ^ r) * r.factorial
          = (m.choose r * r.factorial) * K ^ r := by ring
      _ = m.descFactorial r * K ^ r := by rw [choose_mul_factorial_eq_desc]
      _ ≤ (K * m).descFactorial r := hdesc
      _ = (K * m).choose r * r.factorial := (choose_mul_factorial_eq_desc _ _).symm
  exact Nat.le_of_mul_le_mul_right hmul (Nat.factorial_pos r)

/-- Analytical criterion for `|𝒮| ≥ N! / 2` (i.e. `N! ≤ 2 · |𝒮|`):
if `2 · |H| · m^r ≤ r! · K^r` (with `r = k_max + 1 ≤ m`, `1 ≤ K`), then `N! ≤ 2 · |𝒮|`. -/
lemma lemma4_half_factorial {C n m kmax : ℕ}
    (hK : 1 ≤ C ^ n) (hr : kmax + 1 ≤ C ^ n * m)
    (hcrit : 2 * (C ^ n * (C - 1) ^ n) * m ^ (kmax + 1) ≤ (kmax + 1).factorial * (C ^ n) ^ (kmax + 1)) :
    (C ^ n * m).factorial ≤ 2 * (balancedPerms C n m kmax).card := by
  set r := kmax + 1
  set K := C ^ n
  set N := K * m
  have hch_le : 2 * (K * (C - 1) ^ n) * (m.choose r) ^ 2 ≤ N.choose r := by
    have h1 : m.choose r * r.factorial ≤ m ^ r := by
      rw [choose_mul_factorial_eq_desc]
      exact Nat.descFactorial_le_pow m r
    have h2 : m.choose r * K ^ r ≤ N.choose r := choose_mul_pow_le_choose_mul hK
    have hmul :
        (2 * (K * (C - 1) ^ n) * (m.choose r) ^ 2) * (r.factorial * K ^ r) ≤
          N.choose r * (r.factorial * K ^ r) := by
      calc
        (2 * (K * (C - 1) ^ n) * (m.choose r) ^ 2) * (r.factorial * K ^ r)
            = (2 * (K * (C - 1) ^ n)) * (m.choose r * r.factorial) * (m.choose r * K ^ r) := by ring
        _ ≤ (2 * (K * (C - 1) ^ n)) * m ^ r * N.choose r := by
            refine Nat.mul_le_mul ?_ h2
            exact Nat.mul_le_mul_left _ h1
        _ = (2 * (K * (C - 1) ^ n) * m ^ r) * N.choose r := by ring
        _ ≤ (r.factorial * K ^ r) * N.choose r := Nat.mul_le_mul_right _ hcrit
        _ = N.choose r * (r.factorial * K ^ r) := mul_comm _ _
    have hpos : 0 < r.factorial * K ^ r := Nat.mul_pos (Nat.factorial_pos r) (Nat.pow_pos hK)
    exact Nat.le_of_mul_le_mul_right hmul hpos
  have htail :
      2 * (K * (C - 1) ^ n * ((m.choose r) ^ 2 * (r.factorial * (N - r).factorial))) ≤ N.factorial := by
    calc
      2 * (K * (C - 1) ^ n * ((m.choose r) ^ 2 * (r.factorial * (N - r).factorial)))
          = (2 * (K * (C - 1) ^ n) * (m.choose r) ^ 2) * (r.factorial * (N - r).factorial) := by ring
      _ ≤ N.choose r * (r.factorial * (N - r).factorial) := Nat.mul_le_mul_right _ hch_le
      _ = N.choose r * r.factorial * (N - r).factorial := by ring
      _ = N.factorial := Nat.choose_mul_factorial_mul_factorial hr
  have hge : N.factorial ≤ (balancedPerms C n m kmax).card +
      K * (C - 1) ^ n * ((m.choose r) ^ 2 * (r.factorial * (N - r).factorial)) :=
    lemma4_balancedPerms_ge C n m kmax
  change N.factorial ≤ 2 * (balancedPerms C n m kmax).card
  omega

end UnionBoundLemma4

/-! ## Section 5: Abstract Refutation Criterion & Concrete Witness `(16, 10, 16, 57)` -/

section ConcreteRefutation

/-- Abstract algebraic bridge: given the three compact conditions
(1) `N! ≤ 2 · |𝒮|`, (2) `2 ≤ R` and `N ≤ (R - 1)^2` with `N = 2 R D`,
(3) `87 · U · (87 (T + 1))^D ≤ 32 · (64 N)^D`,
the conjectured inequality `2^N · α(G_φ)^2 ≤ I_N^2 · (T + 1)^N` fails strictly. -/
private lemma refutation_of_hypotheses {C n m kmax D : ℕ}
    (hC : 2 ≤ C) (hm : 1 ≤ m)
    (hN_div : C ^ n * m = 2 * ((C.choose 2) ^ n) * D)
    (hHalf : (C ^ n * m).factorial ≤ 2 * (balancedPerms C n m kmax).card)
    (hR2 : 2 ≤ (C.choose 2) ^ n)
    (hNR : C ^ n * m ≤ ((C.choose 2) ^ n - 1) ^ 2)
    (hRoot :
      87 * Fintype.card (CodeSpace m kmax) * (87 * (m * (C ^ n - (C - 1) ^ n) + 1)) ^ D ≤
        32 * (64 * (C ^ n * m)) ^ D) :
    let N := C ^ n * m
    let T := m * (C ^ n - (C - 1) ^ n)
    (involutionNumber N) ^ 2 * (T + 1) ^ N <
      2 ^ N * (independenceNumber (hypercubeSelector C n m)) ^ 2 := by
  intro N T
  set R := (C.choose 2) ^ n
  set U := Fintype.card (CodeSpace m kmax)
  set α := independenceNumber (hypercubeSelector C n m)
  have hN1 : 1 ≤ N := Nat.mul_pos (Nat.pow_pos (by omega)) hm
  have hfac_le : N.factorial ≤ 2 * U ^ R * α := by
    have h3 := lemma3_indepNum_ge C n m kmax
    calc
      N.factorial ≤ 2 * (balancedPerms C n m kmax).card := hHalf
      _ ≤ 2 * (U ^ R * α) := Nat.mul_le_mul_left 2 h3
      _ = 2 * U ^ R * α := by ring
  have hfac_sq : (N.factorial : ℝ) ^ 2 ≤ 4 * (U : ℝ) ^ (2 * R) * (α : ℝ) ^ 2 := by
    have hnat : N.factorial ^ 2 ≤ 4 * U ^ (2 * R) * α ^ 2 := by
      calc
        N.factorial ^ 2 ≤ (2 * U ^ R * α) ^ 2 := Nat.pow_le_pow_left hfac_le 2
        _ = 4 * (U ^ R) ^ 2 * α ^ 2 := by ring
        _ = 4 * U ^ (2 * R) * α ^ 2 := by rw [← pow_mul, mul_comm R 2]
    exact_mod_cast hnat
  have hL5 := lemma5_involution_bound hN1
  obtain ⟨he_gt2, he_lt⟩ := lemma6_exp_one_bounds
  have he_pos : (0 : ℝ) < Real.exp 1 := Real.exp_pos 1
  have hexp_abs : (4 : ℝ) * Real.exp (2 * Real.sqrt (N : ℝ)) ≤ (Real.exp 1) ^ (2 * R) := by
    have h4 : (4 : ℝ) ≤ (Real.exp 1) ^ 2 := by nlinarith
    have hsqrt : Real.sqrt (N : ℝ) ≤ ((R - 1 : ℕ) : ℝ) := by
      rw [Real.sqrt_le_left (Nat.cast_nonneg _)]
      exact_mod_cast hNR
    have hexp_le : Real.exp (2 * Real.sqrt (N : ℝ)) ≤ (Real.exp 1) ^ (2 * (R - 1)) := by
      have h1 : Real.exp (2 * Real.sqrt (N : ℝ)) ≤ Real.exp (2 * ((R - 1 : ℕ) : ℝ)) :=
        Real.exp_le_exp.mpr (by linarith)
      have h2 : Real.exp (2 * ((R - 1 : ℕ) : ℝ)) = (Real.exp 1) ^ (2 * (R - 1)) := by
        rw [← Real.exp_nat_mul, mul_one]
        push_cast
        rfl
      rwa [h2] at h1
    have hexp_sum : 2 + 2 * (R - 1) = 2 * R := by omega
    calc
      (4 : ℝ) * Real.exp (2 * Real.sqrt (N : ℝ))
          ≤ (Real.exp 1) ^ 2 * (Real.exp 1) ^ (2 * (R - 1)) :=
            mul_le_mul h4 hexp_le (Real.exp_pos _).le (by positivity)
      _ = (Real.exp 1) ^ (2 + 2 * (R - 1)) := (pow_add _ _ _).symm
      _ = (Real.exp 1) ^ (2 * R) := by rw [hexp_sum]
  have hroot_real :
      Real.exp 1 * (U : ℝ) * (Real.exp 1 * ((T : ℝ) + 1)) ^ D ≤ (2 * (N : ℝ)) ^ D := by
    have hstep1 :
        Real.exp 1 * (U : ℝ) * (Real.exp 1 * ((T : ℝ) + 1)) ^ D ≤
          (87 / 32 : ℝ) * (U : ℝ) * ((87 / 32 : ℝ) * ((T : ℝ) + 1)) ^ D := by
      refine mul_le_mul ?_ ?_ (by positivity) (by positivity)
      · exact mul_le_mul_of_nonneg_right he_lt.le (Nat.cast_nonneg _)
      · exact pow_le_pow_left₀ (by positivity)
          (mul_le_mul_of_nonneg_right he_lt.le (by positivity)) D
    have hstep2 :
        (87 / 32 : ℝ) * (U : ℝ) * ((87 / 32 : ℝ) * ((T : ℝ) + 1)) ^ D ≤ (2 * (N : ℝ)) ^ D := by
      have hRcast :
          (87 : ℝ) * (U : ℝ) * (87 * ((T : ℝ) + 1)) ^ D ≤ 32 * (64 * (N : ℝ)) ^ D := by
        exact_mod_cast hRoot
      have hden_pos : (0 : ℝ) < 32 * (32 : ℝ) ^ D := by positivity
      have hmul_eq1 :
          (87 / 32 : ℝ) * (U : ℝ) * ((87 / 32 : ℝ) * ((T : ℝ) + 1)) ^ D * (32 * (32 : ℝ) ^ D) =
            87 * (U : ℝ) * (87 * ((T : ℝ) + 1)) ^ D := by
        rw [mul_pow, div_pow, mul_pow]
        field_simp
      have hmul_eq2 : (2 * (N : ℝ)) ^ D * (32 * (32 : ℝ) ^ D) = 32 * (64 * (N : ℝ)) ^ D := by
        calc
          (2 * (N : ℝ)) ^ D * (32 * (32 : ℝ) ^ D)
              = 32 * ((32 : ℝ) ^ D * (2 * (N : ℝ)) ^ D) := by ring
          _ = 32 * (32 * (2 * (N : ℝ))) ^ D := by rw [← mul_pow]
          _ = 32 * (64 * (N : ℝ)) ^ D := by ring
      nlinarith [hmul_eq1, hmul_eq2, hRcast, hden_pos]
    exact le_trans hstep1 hstep2
  have hmain_coeff :
      4 * (U : ℝ) ^ (2 * R) * Real.exp (2 * Real.sqrt (N : ℝ)) *
          (Real.exp 1) ^ N * ((T : ℝ) + 1) ^ N ≤
        (2 : ℝ) ^ N * (N : ℝ) ^ N := by
    have hpow2R := pow_le_pow_left₀ (by positivity) hroot_real (2 * R)
    have hleft :
        4 * (U : ℝ) ^ (2 * R) * Real.exp (2 * Real.sqrt (N : ℝ)) *
            (Real.exp 1) ^ N * ((T : ℝ) + 1) ^ N ≤
          (Real.exp 1 * (U : ℝ) * (Real.exp 1 * ((T : ℝ) + 1)) ^ D) ^ (2 * R) := by
      have hfactor :
          (Real.exp 1 * (U : ℝ) * (Real.exp 1 * ((T : ℝ) + 1)) ^ D) ^ (2 * R) =
            (Real.exp 1) ^ (2 * R) * (U : ℝ) ^ (2 * R) *
              (Real.exp 1) ^ N * ((T : ℝ) + 1) ^ N := by
        rw [mul_pow, mul_pow, ← pow_mul, mul_comm D (2 * R), ← hN_div, mul_pow]
        ring
      rw [hfactor]
      have hnonneg : 0 ≤ (U : ℝ) ^ (2 * R) * (Real.exp 1) ^ N * ((T : ℝ) + 1) ^ N := by positivity
      calc
        4 * (U : ℝ) ^ (2 * R) * Real.exp (2 * Real.sqrt (N : ℝ)) *
            (Real.exp 1) ^ N * ((T : ℝ) + 1) ^ N
            = (4 * Real.exp (2 * Real.sqrt (N : ℝ))) *
                ((U : ℝ) ^ (2 * R) * (Real.exp 1) ^ N * ((T : ℝ) + 1) ^ N) := by ring
        _ ≤ (Real.exp 1) ^ (2 * R) *
              ((U : ℝ) ^ (2 * R) * (Real.exp 1) ^ N * ((T : ℝ) + 1) ^ N) :=
            mul_le_mul_of_nonneg_right hexp_abs hnonneg
        _ = (Real.exp 1) ^ (2 * R) * (U : ℝ) ^ (2 * R) *
              (Real.exp 1) ^ N * ((T : ℝ) + 1) ^ N := by ring
    have hright : ((2 * (N : ℝ)) ^ D) ^ (2 * R) = (2 : ℝ) ^ N * (N : ℝ) ^ N := by
      rw [← pow_mul, mul_comm D (2 * R), ← hN_div, mul_pow]
    exact le_trans hleft (hright ▸ hpow2R)
  have hfinal_real :
      ((involutionNumber N : ℝ) ^ 2 * ((T : ℝ) + 1) ^ N) <
        (2 : ℝ) ^ N * (α : ℝ) ^ 2 := by
    have h2N_pos : (0 : ℝ) < (2 : ℝ) ^ N * (N : ℝ) ^ N := by positivity
    have hstrict :
        (involutionNumber N : ℝ) ^ 2 * ((T : ℝ) + 1) ^ N * ((2 : ℝ) ^ N * (N : ℝ) ^ N) <
          ((2 : ℝ) ^ N * (α : ℝ) ^ 2) * ((2 : ℝ) ^ N * (N : ℝ) ^ N) := by
      have h1 :
          (involutionNumber N : ℝ) ^ 2 * (N : ℝ) ^ N * ((2 : ℝ) ^ N * ((T : ℝ) + 1) ^ N) <
            ((N.factorial : ℝ) ^ 2 * Real.exp (2 * Real.sqrt (N : ℝ)) * (Real.exp 1) ^ N) *
              ((2 : ℝ) ^ N * ((T : ℝ) + 1) ^ N) :=
        mul_lt_mul_of_pos_right hL5 (by positivity)
      have h2 :
          ((N.factorial : ℝ) ^ 2 * Real.exp (2 * Real.sqrt (N : ℝ)) * (Real.exp 1) ^ N) *
              ((2 : ℝ) ^ N * ((T : ℝ) + 1) ^ N) ≤
            (4 * (U : ℝ) ^ (2 * R) * (α : ℝ) ^ 2 * Real.exp (2 * Real.sqrt (N : ℝ)) * (Real.exp 1) ^ N) *
              ((2 : ℝ) ^ N * ((T : ℝ) + 1) ^ N) := by
        have hpos : 0 ≤ Real.exp (2 * Real.sqrt (N : ℝ)) * (Real.exp 1) ^ N *
            ((2 : ℝ) ^ N * ((T : ℝ) + 1) ^ N) := by positivity
        calc
          ((N.factorial : ℝ) ^ 2 * Real.exp (2 * Real.sqrt (N : ℝ)) * (Real.exp 1) ^ N) *
              ((2 : ℝ) ^ N * ((T : ℝ) + 1) ^ N)
              = (N.factorial : ℝ) ^ 2 *
                  (Real.exp (2 * Real.sqrt (N : ℝ)) * (Real.exp 1) ^ N *
                    ((2 : ℝ) ^ N * ((T : ℝ) + 1) ^ N)) := by ring
          _ ≤ (4 * (U : ℝ) ^ (2 * R) * (α : ℝ) ^ 2) *
                (Real.exp (2 * Real.sqrt (N : ℝ)) * (Real.exp 1) ^ N *
                  ((2 : ℝ) ^ N * ((T : ℝ) + 1) ^ N)) :=
                mul_le_mul_of_nonneg_right hfac_sq hpos
          _ = (4 * (U : ℝ) ^ (2 * R) * (α : ℝ) ^ 2 * Real.exp (2 * Real.sqrt (N : ℝ)) * (Real.exp 1) ^ N) *
                ((2 : ℝ) ^ N * ((T : ℝ) + 1) ^ N) := by ring
      have h3 :
          (4 * (U : ℝ) ^ (2 * R) * (α : ℝ) ^ 2 * Real.exp (2 * Real.sqrt (N : ℝ)) * (Real.exp 1) ^ N) *
              ((2 : ℝ) ^ N * ((T : ℝ) + 1) ^ N) ≤
            ((2 : ℝ) ^ N * (α : ℝ) ^ 2) * ((2 : ℝ) ^ N * (N : ℝ) ^ N) := by
        have hpos : 0 ≤ (2 : ℝ) ^ N * (α : ℝ) ^ 2 := by positivity
        calc
          (4 * (U : ℝ) ^ (2 * R) * (α : ℝ) ^ 2 * Real.exp (2 * Real.sqrt (N : ℝ)) * (Real.exp 1) ^ N) *
              ((2 : ℝ) ^ N * ((T : ℝ) + 1) ^ N)
              = ((2 : ℝ) ^ N * (α : ℝ) ^ 2) *
                  (4 * (U : ℝ) ^ (2 * R) * Real.exp (2 * Real.sqrt (N : ℝ)) *
                    (Real.exp 1) ^ N * ((T : ℝ) + 1) ^ N) := by ring
          _ ≤ ((2 : ℝ) ^ N * (α : ℝ) ^ 2) * ((2 : ℝ) ^ N * (N : ℝ) ^ N) :=
                mul_le_mul_of_nonneg_left hmain_coeff hpos
      have hrew :
          (involutionNumber N : ℝ) ^ 2 * ((T : ℝ) + 1) ^ N * ((2 : ℝ) ^ N * (N : ℝ) ^ N) =
            (involutionNumber N : ℝ) ^ 2 * (N : ℝ) ^ N * ((2 : ℝ) ^ N * ((T : ℝ) + 1) ^ N) := by
        ring
      rw [hrew]
      exact lt_of_lt_of_le h1 (le_trans h2 h3)
    exact lt_of_mul_lt_mul_right hstrict h2N_pos.le
  exact_mod_cast hfinal_real

/-! ### Compact Analytical Verification for Concrete Parameters `(16, 10, 16, 57)` -/

private lemma concrete_m_lt_pow : 16 * 15 ^ 10 ≤ 2 ^ 44 := by
  norm_num

private lemma concrete_tail_step1 : 15 ^ 10 * 40 ≤ 21 * 16 ^ 10 := by
  norm_num

private lemma concrete_fact58 :
    Nat.factorial 58 =
      2350561331282878571829474910515074683828862318181142924420699914240000000000000 := by
  decide

private lemma concrete_tail_step2 :
    2 * 21 ^ 59 * 16 ^ 78 ≤ Nat.factorial 58 * 40 ^ 59 := by
  have h21 : (21 : ℕ) ^ 59 = 21 ^ 29 * 21 ^ 30 := by rw [← pow_add]
  have h16 : (16 : ℕ) ^ 78 = 16 ^ 39 * 16 ^ 39 := by rw [← pow_add]
  have h40 : (40 : ℕ) ^ 59 = 40 ^ 29 * 40 ^ 30 := by rw [← pow_add]
  rw [concrete_fact58, h21, h16, h40]
  norm_num

private lemma concrete_tail_criterion :
    2 * (16 ^ 10 * (16 - 1) ^ 10) * (16 * 15 ^ 10) ^ (57 + 1) ≤
      (57 + 1).factorial * (16 ^ 10) ^ (57 + 1) := by
  have hpow59 : (15 ^ 10) ^ 59 * 40 ^ 59 ≤ 21 ^ 59 * (16 ^ 10) ^ 59 := by
    have h := Nat.pow_le_pow_left concrete_tail_step1 59
    simpa only [mul_pow] using h
  have hmul :
      2 * (15 ^ 10) ^ 59 * 16 ^ 78 * 40 ^ 59 ≤
        Nat.factorial 58 * (16 ^ 10) ^ 59 * 40 ^ 59 := by
    calc
      2 * (15 ^ 10) ^ 59 * 16 ^ 78 * 40 ^ 59
          = (2 * 16 ^ 78) * ((15 ^ 10) ^ 59 * 40 ^ 59) := by ring
      _ ≤ (2 * 16 ^ 78) * (21 ^ 59 * (16 ^ 10) ^ 59) := Nat.mul_le_mul_left _ hpow59
      _ = (2 * 21 ^ 59 * 16 ^ 78) * (16 ^ 10) ^ 59 := by ring
      _ ≤ (Nat.factorial 58 * 40 ^ 59) * (16 ^ 10) ^ 59 :=
            Nat.mul_le_mul_right _ concrete_tail_step2
      _ = Nat.factorial 58 * (16 ^ 10) ^ 59 * 40 ^ 59 := by ring
  have hcancel40 :
      2 * (15 ^ 10) ^ 59 * 16 ^ 78 ≤ Nat.factorial 58 * (16 ^ 10) ^ 59 :=
    Nat.le_of_mul_le_mul_right hmul (by positivity)
  have hlhs_eq :
      2 * (16 ^ 10 * (16 - 1) ^ 10) * (16 * 15 ^ 10) ^ (57 + 1) * 16 ^ 10 =
        2 * (15 ^ 10) ^ 59 * 16 ^ 78 := by
    have h15 : (16 - 1 : ℕ) = 15 := rfl
    rw [h15, mul_pow]
    ring
  have hrhs_eq :
      (57 + 1).factorial * (16 ^ 10) ^ (57 + 1) * 16 ^ 10 =
        Nat.factorial 58 * (16 ^ 10) ^ 59 := by
    ring
  apply Nat.le_of_mul_le_mul_right _ (by positivity : 0 < 16 ^ 10)
  rw [hlhs_eq, hrhs_eq]
  exact hcancel40

private lemma concrete_base_bound :
    17 * (87 * (16 * 15 ^ 10 * (16 ^ 10 - (16 - 1) ^ 10) + 1)) ≤
      11 * (64 * (16 ^ 10 * (16 * 15 ^ 10))) := by
  norm_num

private lemma concrete_pow16_bound : 2 ^ 10 * 11 ^ 16 ≤ 17 ^ 16 := by
  norm_num

private lemma abstract_root_from_bounds {U N T a b k : ℕ}
    (h1 : 87 * U ≤ 32 * (2 ^ 10) ^ b)
    (h2 : 2 ^ 10 * 11 ^ a ≤ 17 ^ a)
    (h3 : 17 * (87 * (T + 1)) ≤ 11 * (64 * N))
    (hk : k = a * b) :
    87 * U * (87 * (T + 1)) ^ k ≤ 32 * (64 * N) ^ k := by
  subst hk
  have hp2 : (2 ^ 10) ^ b * 11 ^ (a * b) ≤ 17 ^ (a * b) := by
    have h := Nat.pow_le_pow_left h2 b
    simpa only [mul_pow, ← pow_mul] using h
  have hp3 : 17 ^ (a * b) * (87 * (T + 1)) ^ (a * b) ≤ 11 ^ (a * b) * (64 * N) ^ (a * b) := by
    have h := Nat.pow_le_pow_left h3 (a * b)
    simpa only [mul_pow] using h
  have hmul :
      87 * U * (87 * (T + 1)) ^ (a * b) * (11 ^ (a * b) * 17 ^ (a * b)) ≤
        32 * (64 * N) ^ (a * b) * (11 ^ (a * b) * 17 ^ (a * b)) := by
    calc
      87 * U * (87 * (T + 1)) ^ (a * b) * (11 ^ (a * b) * 17 ^ (a * b))
          = (87 * U) * (11 ^ (a * b) * (17 ^ (a * b) * (87 * (T + 1)) ^ (a * b))) := by ring
      _ ≤ (32 * (2 ^ 10) ^ b) * (11 ^ (a * b) * (11 ^ (a * b) * (64 * N) ^ (a * b))) :=
            Nat.mul_le_mul h1 (Nat.mul_le_mul_left _ hp3)
      _ = 32 * ((2 ^ 10) ^ b * 11 ^ (a * b)) * (11 ^ (a * b) * (64 * N) ^ (a * b)) := by ring
      _ ≤ 32 * 17 ^ (a * b) * (11 ^ (a * b) * (64 * N) ^ (a * b)) :=
            Nat.mul_le_mul_right _ (Nat.mul_le_mul_left 32 hp2)
      _ = 32 * (64 * N) ^ (a * b) * (11 ^ (a * b) * 17 ^ (a * b)) := by ring
  exact Nat.le_of_mul_le_mul_right hmul (by positivity)

private lemma pow2_mul_pow_le {a b c d e f : ℕ} (h : a + b * c ≤ d + e * f) :
    2 ^ a * (2 ^ b) ^ c ≤ 2 ^ d * (2 ^ e) ^ f := by
  rw [← pow_mul, ← pow_add, ← pow_mul, ← pow_add]
  exact Nat.pow_le_pow_right (by decide) h

private lemma concrete_U_bound :
    87 * Fintype.card (CodeSpace (16 * 15 ^ 10) 57) ≤ 32 * (2 ^ 10) ^ 512 := by
  have hm1 : 1 ≤ 16 * 15 ^ 10 := by norm_num
  have hU := codeSpace_card_le (m := 16 * 15 ^ 10) (kmax := 57) hm1
  have hm : (16 * 15 ^ 10) ^ (2 * 57) ≤ (2 ^ 44) ^ (2 * 57) :=
    Nat.pow_le_pow_left concrete_m_lt_pow (2 * 57)
  have h87 : 87 * (57 + 1) ≤ 2 ^ 13 := by norm_num
  have hexp : 2 ^ 13 * (2 ^ 44) ^ (2 * 57) ≤ 32 * (2 ^ 10) ^ 512 := by
    have h32 : (32 : ℕ) = 2 ^ 5 := by decide
    rw [h32]
    exact pow2_mul_pow_le (by decide : 13 + 44 * (2 * 57) ≤ 5 + 10 * 512)
  calc
    87 * Fintype.card (CodeSpace (16 * 15 ^ 10) 57)
        ≤ 87 * ((57 + 1) * (16 * 15 ^ 10) ^ (2 * 57)) := Nat.mul_le_mul_left 87 hU
    _ = (87 * (57 + 1)) * (16 * 15 ^ 10) ^ (2 * 57) := by ring
    _ ≤ 2 ^ 13 * (2 ^ 44) ^ (2 * 57) := Nat.mul_le_mul h87 hm
    _ ≤ 32 * (2 ^ 10) ^ 512 := hexp

/-- Concrete witness parameters from `COUNTEREXAMPLE.md`:
`C = 16, n = 10, m = 16 · 15^10`, giving `N = 16^11 · 15^10` and `T = 16 · 15^10 · (16^10 - 15^10)`. -/
def witnessN : ℕ := 16 ^ 10 * (16 * 15 ^ 10)
def witnessT : ℕ := (16 * 15 ^ 10) * (16 ^ 10 - (16 - 1) ^ 10)

lemma witnessN_eq : witnessN = 10144540954460160000000000 := by
  unfold witnessN; norm_num

lemma witnessT_eq : witnessT = 4824130186332718593750000 := by
  unfold witnessT; norm_num

private lemma exists_witness_of_hypotheses {C n m kmax D : ℕ}
    (hC : 2 ≤ C) (hn : 1 ≤ n) (hm : 1 ≤ m)
    (hN2 : 2 ≤ C ^ n * m)
    (hN_div : C ^ n * m = 2 * ((C.choose 2) ^ n) * D)
    (hHalf : (C ^ n * m).factorial ≤ 2 * (balancedPerms C n m kmax).card)
    (hR2 : 2 ≤ (C.choose 2) ^ n)
    (hNR : C ^ n * m ≤ ((C.choose 2) ^ n - 1) ^ 2)
    (hRoot :
      87 * Fintype.card (CodeSpace m kmax) * (87 * (m * (C ^ n - (C - 1) ^ n) + 1)) ^ D ≤
        32 * (64 * (C ^ n * m)) ^ D) :
    ∃ (N T : ℕ) (_ : 2 ≤ N) (_ : 1 ≤ T) (_ : T ≤ N - 1)
      (φ : Fin N → Finset (Fin N)),
      N = C ^ n * m ∧ T = m * (C ^ n - (C - 1) ^ n) ∧
        IsTQuerySelector T φ ∧
        (involutionNumber N) ^ 2 * (T + 1) ^ N < 2 ^ N * (independenceNumber φ) ^ 2 := by
  have hL1 := lemma1_selector_card hC hn hm
  have href := refutation_of_hypotheses hC hm hN_div hHalf hR2 hNR hRoot
  exact ⟨C ^ n * m, m * (C ^ n - (C - 1) ^ n), hN2, hL1.1, hL1.2.1,
    hypercubeSelector C n m, rfl, rfl, hL1.2.2.2, href⟩

private lemma concrete_witness_data :
    2 ≤ 16 ^ 10 * (16 * 15 ^ 10) ∧
    1 ≤ 16 * 15 ^ 10 ∧
    16 ^ 10 * (16 * 15 ^ 10) = 2 * ((Nat.choose 16 2) ^ 10) * 8192 ∧
    2 ≤ (Nat.choose 16 2) ^ 10 ∧
    16 ^ 10 * (16 * 15 ^ 10) ≤ ((Nat.choose 16 2) ^ 10 - 1) ^ 2 := by
  have hch : Nat.choose 16 2 = 120 := by decide
  rw [hch]
  refine ⟨by norm_num, by norm_num, by norm_num, by norm_num, by norm_num⟩

/-- **Main Concrete Counterexample Theorem (`COUNTEREXAMPLE.md`, Section 4).**
For `N = 16^11 · 15^10 = 10,144,540,954,460,160,000,000,000` and
`T = 16 · 15^10 · (16^10 - 15^10) = 4,824,130,186,332,718,593,750,000` (`1 ≤ T < N / 2 ≤ N - 1`),
there exists a non-adaptive `T`-query selector `φ` (the explicit hypercube-derangement selector)
with `(involutionNumber N)^2 * (T + 1)^N < 2^N * (independenceNumber φ)^2`. -/
theorem concrete_witness_refutation :
    ∃ (N T : ℕ) (_ : 2 ≤ N) (_ : 1 ≤ T) (_ : T ≤ N - 1)
      (φ : Fin N → Finset (Fin N)),
      N = witnessN ∧ T = witnessT ∧
        IsTQuerySelector T φ ∧
        (involutionNumber N) ^ 2 * (T + 1) ^ N < 2 ^ N * (independenceNumber φ) ^ 2 := by
  obtain ⟨hN2, hm1, hN_div, hR2, hNR⟩ := concrete_witness_data
  have hHalf : (16 ^ 10 * (16 * 15 ^ 10)).factorial ≤
      2 * (balancedPerms 16 10 (16 * 15 ^ 10) 57).card :=
    lemma4_half_factorial (by norm_num) (by norm_num) concrete_tail_criterion
  have hRoot :=
    abstract_root_from_bounds (a := 16) (b := 512) (k := 8192)
      concrete_U_bound concrete_pow16_bound concrete_base_bound (by decide)
  exact exists_witness_of_hypotheses (C := 16) (n := 10) (m := 16 * 15 ^ 10) (kmax := 57) (D := 8192)
    (by decide) (by decide) hm1 hN2 hN_div hHalf hR2 hNR hRoot

/-- Exact existential refutation of `magnification-meta-nonadaptive-mkp-r2`. -/
theorem refutation_magnification_meta_nonadaptive_mkp_r2 :
    ∃ (N T : ℕ) (_ : 2 ≤ N) (_ : 1 ≤ T) (_ : T ≤ N - 1)
      (φ : Fin N → Finset (Fin N)),
      IsTQuerySelector T φ ∧
        (involutionNumber N) ^ 2 * (T + 1) ^ N < 2 ^ N * (independenceNumber φ) ^ 2 := by
  obtain ⟨N, T, hN, hT1, hT2, φ, _, _, hSel, hlt⟩ := concrete_witness_refutation
  exact ⟨N, T, hN, hT1, hT2, φ, hSel, hlt⟩

/-- Direct negation of `ConjectureStatement`. -/
theorem not_conjecture_magnification_meta_nonadaptive_mkp_r2 : ¬ ConjectureStatement := by
  intro hConj
  obtain ⟨N, T, hN, hT1, hT2, φ, hSel, hlt⟩ := refutation_magnification_meta_nonadaptive_mkp_r2
  exact not_le_of_gt hlt (hConj N T hN hT1 hT2 φ hSel)

end ConcreteRefutation

/-! ## Section 6: Axiom Verification -/

#print axioms involutionNumber_add_two
#print axioms involutionNumber_div_factorial
#print axioms lemma5_involution_bound
#print axioms lemma6_exp_one_bounds
#print axioms lemma1_selector_card
#print axioms lemma2_induced_matching
#print axioms lemma3_indepNum_ge
#print axioms lemma4_balancedPerms_ge
#print axioms concrete_witness_refutation
#print axioms refutation_magnification_meta_nonadaptive_mkp_r2
#print axioms not_conjecture_magnification_meta_nonadaptive_mkp_r2

end OpenMath.MagnificationMetaNonadaptiveMkpR2
