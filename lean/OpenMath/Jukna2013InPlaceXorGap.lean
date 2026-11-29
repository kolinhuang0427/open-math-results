import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.Field.ZMod
import Mathlib.Data.Matrix.Basic
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Finset.Card
import Mathlib.Basic.Real.Basic
import Mathlib.LinearAlgebra.Dimension.Finrank
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.Dimension.OrzechProperty
import Mathlib.LinearAlgebra.StdBasis
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Order.Lattice.Nat
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.FinCases

/-!
# Explicit Separation of In-Place XOR Complexity from General XOR Complexity (Jukna–Sergeev 2013)

This file provides a complete, self-contained, zero-custom-axiom Lean 4 formalization of the proof in
`targets/jukna-2013-inplace-xor-gap/PROOF.md`, affirmatively settling the §7 Problem 7.15 follow-up
question from:

> Stasys Jukna and Igor Sergeev, *Complexity of Linear Boolean Operators*,
> Foundations and Trends in Theoretical Computer Science **9**(1):1–123 (2013),
> §1 (pp. 2–3) & §7 (p. 111 / PDF p. 114, `DOI: 10.1561/0400000063`):
> *"A related and apparently easier question is to show that matrices $A$ whose in-place
> complexity is larger than $\mathrm{XOR}(A)$ exist."*

Main results formalized:
- `lemma1_cycle_properties`: For every `n ≥ 3`, the rows `y_0, ..., y_{n-1}` of the `n × n`
  cycle incidence matrix `C_n` over `ZMod 2` are pairwise distinct of Hamming weight `2`, sum to `0`,
  and every `(n - 1)`-subset `Y \ {y_m}` is linearly independent and spans `Even_n`.
- `lemma2_general_xor_complexity`: For every `n ≥ 3`, `XOR(C_n) = 2n` (both for unrestricted
  unbounded fan-in/fan-out XOR DAGs and with the zero-fanout output condition enforced).
- `theorem3_inplace_xor_complexity`: For every `n ≥ 3`, `XOR_{in-place}(C_n) = 3n - 3`.
- `theorem4_explicit_separation` & `affirmative_jukna_sergeev_followup`: For every `n ≥ 4`,
  `XOR_{in-place}(C_n) - XOR(C_n) = n - 3 ≥ 1` and
  `XOR_{in-place}(C_n) / XOR(C_n) = 3/2 - 3/(2n) → 3/2`, yielding arbitrarily large additive gaps.
-/

namespace OpenMath.Jukna2013InPlaceXorGap

open Classical
open scoped BigOperators
noncomputable section

private local instance : Fact (Nat.Prime 2) := ⟨Nat.prime_two⟩

/-! ## §1. Cycle Incidence Matrix `C_n` and Even-Weight Hyperplane (Lemma 1) -/

/-- Cyclic successor `(i + 1) mod n` in `Fin n` (for `n > 0`). -/
def nextIdx {n : ℕ} (hn : 0 < n) (i : Fin n) : Fin n :=
  ⟨(i.val + 1) % n, Nat.mod_lt _ hn⟩

lemma nextIdx_val {n : ℕ} (hn : 0 < n) (i : Fin n) :
    (nextIdx hn i).val = if i.val + 1 < n then i.val + 1 else 0 := by
  unfold nextIdx
  dsimp only
  split_ifs with h
  · exact Nat.mod_eq_of_lt h
  · have hEq : i.val + 1 = n := by omega
    rw [hEq, Nat.mod_self]

lemma nextIdx_injective {n : ℕ} (hn : 0 < n) : Function.Injective (nextIdx hn) := by
  intro a b h
  have hval := congrArg Fin.val h
  rw [nextIdx_val, nextIdx_val] at hval
  split_ifs at hval <;> exact Fin.ext (by omega)

lemma nextIdx_ne_self {n : ℕ} (hn : 2 ≤ n) (i : Fin n) : nextIdx (by omega) i ≠ i := by
  intro h
  have hval := congrArg Fin.val h
  rw [nextIdx_val] at hval
  split_ifs at hval <;> omega

/-- The `i`-th row `y_i = e_i + e_{(i+1) mod n} ∈ (ZMod 2)^n` of the cycle incidence matrix `C_n`. -/
def cycleRow (n : ℕ) (hn : 0 < n) (i : Fin n) : Fin n → ZMod 2 :=
  Pi.single i 1 + Pi.single (nextIdx hn i) 1

/-- The `n × n` cycle incidence matrix `C_n` over `ZMod 2`. -/
def cycleMatrix (n : ℕ) (hn : 0 < n) : Matrix (Fin n) (Fin n) (ZMod 2) :=
  Matrix.of fun i j => cycleRow n hn i j

/-- Hamming weight of a binary vector `v : Fin n → ZMod 2`. -/
def hammingWeight {n : ℕ} (v : Fin n → ZMod 2) : ℕ :=
  (Finset.univ.filter fun j : Fin n => v j ≠ 0).card

/-- Coordinate-sum linear functional `v ↦ ∑ j, v j` over `ZMod 2`. -/
def sumCoord (n : ℕ) : (Fin n → ZMod 2) →ₗ[ZMod 2] ZMod 2 where
  toFun v := ∑ j : Fin n, v j
  map_add' u v := by simp [Finset.sum_add_distrib]
  map_smul' c v := by simp [Finset.mul_sum]

/-- The `(n - 1)`-dimensional even-Hamming-weight hyperplane `Even_n = ker(sumCoord n)`. -/
def evenSubspace (n : ℕ) : Submodule (ZMod 2) (Fin n → ZMod 2) :=
  LinearMap.ker (sumCoord n)

lemma mem_evenSubspace_iff {n : ℕ} (v : Fin n → ZMod 2) :
    v ∈ evenSubspace n ↔ ∑ j : Fin n, v j = 0 := Iff.rfl

lemma single_not_mem_evenSubspace {n : ℕ} (j : Fin n) :
    (Pi.single j (1 : ZMod 2) : Fin n → ZMod 2) ∉ evenSubspace n := by
  rw [mem_evenSubspace_iff]
  have hsum : ∑ k : Fin n, (Pi.single j (1 : ZMod 2) : Fin n → ZMod 2) k = 1 := by
    rw [Finset.sum_eq_single j]
    · simp
    · intro k _ hkj; simp [Pi.single_eq_of_ne hkj]
    · intro h; exact (h (Finset.mem_univ j)).elim
  rw [hsum]
  decide

lemma cycleRow_mem_evenSubspace {n : ℕ} (hn : 0 < n) (i : Fin n) :
    cycleRow n hn i ∈ evenSubspace n := by
  rw [mem_evenSubspace_iff]
  unfold cycleRow
  simp only [Pi.add_apply, Finset.sum_add_distrib]
  have h1 : ∑ j : Fin n, (Pi.single i (1 : ZMod 2) : Fin n → ZMod 2) j = 1 := by
    rw [Finset.sum_eq_single i]
    · simp
    · intro k _ hki; simp [Pi.single_eq_of_ne hki]
    · intro h; exact (h (Finset.mem_univ i)).elim
  have h2 : ∑ j : Fin n, (Pi.single (nextIdx hn i) (1 : ZMod 2) : Fin n → ZMod 2) j = 1 := by
    rw [Finset.sum_eq_single (nextIdx hn i)]
    · simp
    · intro k _ hki; simp [Pi.single_eq_of_ne hki]
    · intro h; exact (h (Finset.mem_univ _)).elim
  rw [h1, h2]
  decide

lemma hammingWeight_zero (n : ℕ) : hammingWeight (0 : Fin n → ZMod 2) = 0 := by
  simp [hammingWeight]

private lemma zmod2_eq_of_add_eq_zero {a b : ZMod 2} (h : a + b = 0) : a = b := by
  have h2 : (2 : ZMod 2) = 0 := rfl
  have hb : b + b = 0 := by rw [← two_mul, h2, zero_mul]
  calc a = a + (b + b) := by rw [hb, add_zero]
    _ = (a + b) + b := by rw [add_assoc]
    _ = b := by rw [h, zero_add]

lemma hammingWeight_single {n : ℕ} (j : Fin n) :
    hammingWeight (Pi.single j (1 : ZMod 2) : Fin n → ZMod 2) = 1 := by
  unfold hammingWeight
  have heq : (Finset.univ.filter fun k : Fin n =>
      (Pi.single j (1 : ZMod 2) : Fin n → ZMod 2) k ≠ 0) = {j} := by
    ext k
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_singleton]
    by_cases hk : k = j
    · subst hk; simp
    · simp [hk]
  rw [heq, Finset.card_singleton]

lemma hammingWeight_cycleRow {n : ℕ} (hn : 2 ≤ n) (i : Fin n) :
    hammingWeight (cycleRow n (by omega) i) = 2 := by
  unfold hammingWeight cycleRow
  have hne : nextIdx (by omega) i ≠ i := nextIdx_ne_self hn i
  have heq : (Finset.univ.filter fun k : Fin n =>
      ((Pi.single i (1 : ZMod 2) + Pi.single (nextIdx (by omega) i) (1 : ZMod 2) :
        Fin n → ZMod 2) k ≠ 0)) =
      {i, nextIdx (by omega) i} := by
    ext k
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_insert,
      Finset.mem_singleton, Pi.add_apply]
    by_cases h1 : k = i
    · subst h1
      simp [hne.symm]
    · by_cases h2 : k = nextIdx (by omega) i
      · subst h2
        simp [hne]
      · simp [h1, h2]
  rw [heq, Finset.card_pair hne.symm]

lemma finrank_evenSubspace {n : ℕ} (hn : 0 < n) :
    Module.finrank (ZMod 2) (evenSubspace n) = n - 1 := by
  have hsurj : Function.Surjective (sumCoord n) := by
    intro c
    refine ⟨Pi.single ⟨0, hn⟩ c, ?_⟩
    change ∑ j : Fin n, (Pi.single ⟨0, hn⟩ c : Fin n → ZMod 2) j = c
    rw [Finset.sum_eq_single ⟨0, hn⟩]
    · simp
    · intro k _ hk; simp [hk]
    · intro h; exact (h (Finset.mem_univ _)).elim
  have hrange : LinearMap.range (sumCoord n) = ⊤ := LinearMap.range_eq_top.mpr hsurj
  have hrn := LinearMap.finrank_range_add_finrank_ker (sumCoord n)
  rw [hrange, finrank_top, Module.finrank_self, Module.finrank_pi, Fintype.card_fin] at hrn
  unfold evenSubspace
  omega

lemma cycleRow_apply_of_ne {n : ℕ} (hn : 0 < n) (i k : Fin n) :
    cycleRow n hn i k =
      (if k = i then (1 : ZMod 2) else 0) + (if k = nextIdx hn i then (1 : ZMod 2) else 0) := by
  unfold cycleRow
  simp [Pi.single_apply]

/-- **Lemma 1 (`PROOF.md` Lemma 1, Basis and Span Properties of `C_n`):**
For every `n ≥ 3`:
1. Every row `y_i` has Hamming weight `2`, and `y_0, ..., y_{n-1}` are pairwise distinct.
2. `∑ i, y_i = 0`.
3. For every `m : Fin n`, the `(n - 1)`-element subset `{y_i : i ≠ m}` is linearly independent
   and spans `Even_n`.
4. `span {y_0, ..., y_{n-1}} = Even_n`. -/
theorem lemma1_cycle_properties (n : ℕ) (hn : 3 ≤ n) :
    (∀ i : Fin n, hammingWeight (cycleRow n (by omega) i) = 2) ∧
    Function.Injective (cycleRow n (by omega)) ∧
    (∑ i : Fin n, cycleRow n (by omega) i = 0) ∧
    (∀ m : Fin n, LinearIndependent (ZMod 2)
      (fun i : {i : Fin n // i ≠ m} => cycleRow n (by omega) i.val)) ∧
    (∀ m : Fin n, Submodule.span (ZMod 2)
      (Set.range fun i : {i : Fin n // i ≠ m} => cycleRow n (by omega) i.val) = evenSubspace n) ∧
    (Submodule.span (ZMod 2) (Set.range (cycleRow n (by omega))) = evenSubspace n) := by
  have hn0 : 0 < n := by omega
  have hwt : ∀ i : Fin n, hammingWeight (cycleRow n hn0 i) = 2 :=
    fun i => hammingWeight_cycleRow (by omega) i
  have hinj : Function.Injective (cycleRow n hn0) := by
    intro a b hEq
    -- Compare supports `{a, next a} = {b, next b}`
    have ha_nz : cycleRow n hn0 a a ≠ 0 := by
      rw [cycleRow_apply_of_ne]
      have hne : a ≠ nextIdx hn0 a := (nextIdx_ne_self (by omega) a).symm
      simp [hne]
    have hb_at_a : cycleRow n hn0 b a ≠ 0 := hEq ▸ ha_nz
    have ha_in_b : a = b ∨ a = nextIdx hn0 b := by
      by_contra hneither
      push Not at hneither
      rw [cycleRow_apply_of_ne] at hb_at_a
      simp [hneither.1, hneither.2] at hb_at_a
    rcases ha_in_b with rfl | hab
    · rfl
    · -- If `a = next b`, check coordinate `next a = next (next b)`: since `n ≥ 3`, `next a ∉ {b, next b}`!
      have hna_nz : cycleRow n hn0 a (nextIdx hn0 a) ≠ 0 := by
        rw [cycleRow_apply_of_ne]
        have hne : nextIdx hn0 a ≠ a := nextIdx_ne_self (by omega) a
        simp [hne]
      have hb_at_na : cycleRow n hn0 b (nextIdx hn0 a) ≠ 0 := hEq ▸ hna_nz
      have hna_ne_b : nextIdx hn0 a ≠ b := by
        intro h
        have hv1 := congrArg Fin.val h
        have hv2 := congrArg Fin.val hab
        rw [nextIdx_val] at hv1 hv2
        split_ifs at hv1 hv2 <;> omega
      have hna_ne_nb : nextIdx hn0 a ≠ nextIdx hn0 b := by
        rw [← hab]
        exact nextIdx_ne_self (by omega) a
      rw [cycleRow_apply_of_ne] at hb_at_na
      simp [hna_ne_b, hna_ne_nb] at hb_at_na
  have hsum_zero : ∑ i : Fin n, cycleRow n hn0 i = 0 := by
    ext k
    simp only [Finset.sum_apply, Pi.zero_apply, cycleRow_apply_of_ne, Finset.sum_add_distrib]
    have h1 : (∑ i : Fin n, if k = i then (1 : ZMod 2) else 0) = 1 := by
      rw [Finset.sum_eq_single k]
      · simp
      · intro i _ hik; simp [hik.symm]
      · intro h; exact (h (Finset.mem_univ k)).elim
    let prev : Fin n := ⟨(k.val + n - 1) % n, Nat.mod_lt _ hn0⟩
    have hnext_prev : nextIdx hn0 prev = k := by
      apply Fin.ext
      rw [nextIdx_val]
      dsimp only [prev]
      by_cases hk0 : k.val = 0
      · have hmod : (k.val + n - 1) % n = n - 1 := by
          rw [hk0, zero_add]; exact Nat.mod_eq_of_lt (by omega)
        simp only [hmod]
        have hnot : ¬ (n - 1 + 1 < n) := by omega
        simp [hnot, hk0]
      · have hmod : (k.val + n - 1) % n = k.val - 1 := by
          have : k.val + n - 1 = (k.val - 1) + n := by omega
          rw [this, Nat.add_mod_right, Nat.mod_eq_of_lt (by omega)]
        simp only [hmod]
        have hlt : k.val - 1 + 1 < n := by omega
        simp [hlt]; omega
    have h2 : (∑ i : Fin n, if k = nextIdx hn0 i then (1 : ZMod 2) else 0) = 1 := by
      rw [Finset.sum_eq_single prev]
      · simp [hnext_prev]
      · intro i _ hip
        have hne : k ≠ nextIdx hn0 i := fun h => hip (nextIdx_injective hn0 (h.symm.trans hnext_prev.symm))
        simp [hne]
      · intro h; exact (h (Finset.mem_univ prev)).elim
    rw [h1, h2]
    decide
  have hli : ∀ m : Fin n, LinearIndependent (ZMod 2)
      (fun i : {i : Fin n // i ≠ m} => cycleRow n hn0 i.val) := by
    intro m
    rw [Fintype.linearIndependent_iff]
    intro g hg
    -- Extend `g` to `c : Fin n → ZMod 2` with `c m = 0`
    let c : Fin n → ZMod 2 := fun i => if h : i = m then 0 else g ⟨i, h⟩
    have hc_sum : ∑ i : Fin n, c i • cycleRow n hn0 i = 0 := by
      have hsplit : ∑ i : Fin n, c i • cycleRow n hn0 i =
          ∑ i ∈ Finset.univ.erase m, c i • cycleRow n hn0 i := by
        rw [← Finset.add_sum_erase _ _ (Finset.mem_univ m)]
        simp [c]
      rw [hsplit]
      have heq : (∑ i ∈ Finset.univ.erase m, c i • cycleRow n hn0 i) =
          ∑ i : {i : Fin n // i ≠ m}, g i • cycleRow n hn0 i.val := by
        refine Finset.sum_bij (fun i hi => ⟨i, (Finset.mem_erase.mp hi).1⟩) ?_ ?_ ?_ ?_
        · intro _ _; exact Finset.mem_univ _
        · intro a _ b _ h; exact congrArg Subtype.val h
        · intro b _; exact ⟨b.val, Finset.mem_erase.mpr ⟨b.property, Finset.mem_univ _⟩, rfl⟩
        · intro i hi
          have hne : i ≠ m := (Finset.mem_erase.mp hi).1
          simp [c, hne]
      rw [heq, hg]
    -- Evaluating `hc_sum` at coordinate `nextIdx hn0 k` gives `c k + c (nextIdx hn0 k) = 0`, hence `c (nextIdx hn0 k) = c k`
    have hstep : ∀ k : Fin n, c (nextIdx hn0 k) = c k := by
      intro k
      have hcoord := congrFun hc_sum (nextIdx hn0 k)
      simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply,
        cycleRow_apply_of_ne, mul_add, Finset.sum_add_distrib] at hcoord
      have h1 : (∑ i : Fin n, c i * if nextIdx hn0 k = i then (1 : ZMod 2) else 0) =
          c (nextIdx hn0 k) := by
        rw [Finset.sum_eq_single (nextIdx hn0 k)]
        · simp
        · intro i _ hne; simp [hne.symm]
        · intro h; exact (h (Finset.mem_univ _)).elim
      have h2 : (∑ i : Fin n, c i * if nextIdx hn0 k = nextIdx hn0 i then (1 : ZMod 2) else 0) =
          c k := by
        rw [Finset.sum_eq_single k]
        · simp
        · intro i _ hne
          have : nextIdx hn0 k ≠ nextIdx hn0 i := fun h => hne (nextIdx_injective hn0 h).symm
          simp [this]
        · intro h; exact (h (Finset.mem_univ _)).elim
      rw [h1, h2] at hcoord
      exact zmod2_eq_of_add_eq_zero hcoord
    have hwalk : ∀ d : ℕ, c ⟨(m.val + d) % n, Nat.mod_lt _ hn0⟩ = 0 := by
      intro d
      induction d with
      | zero =>
        have hEq : (⟨(m.val + 0) % n, Nat.mod_lt _ hn0⟩ : Fin n) = m :=
          Fin.ext (by simp [Nat.mod_eq_of_lt m.isLt])
        rw [hEq]
        simp [c]
      | succ d ih =>
        have hEq : (⟨(m.val + (d + 1)) % n, Nat.mod_lt _ hn0⟩ : Fin n) =
            nextIdx hn0 ⟨(m.val + d) % n, Nat.mod_lt _ hn0⟩ := by
          apply Fin.ext
          unfold nextIdx
          dsimp only
          rw [← Nat.add_assoc, Nat.mod_add_mod]
        rw [hEq, hstep, ih]
    intro i
    have hidx : (⟨(m.val + (i.val.val + n - m.val)) % n, Nat.mod_lt _ hn0⟩ : Fin n) = i.val := by
      apply Fin.ext
      dsimp only
      have : m.val + (i.val.val + n - m.val) = i.val.val + n := by omega
      rw [this, Nat.add_mod_right, Nat.mod_eq_of_lt i.val.isLt]
    have hci : c i.val = 0 := by
      rw [← hidx]
      exact hwalk (i.val.val + n - m.val)
    simpa [c, i.property] using hci
  have hspan_sub : ∀ m : Fin n, Submodule.span (ZMod 2)
      (Set.range fun i : {i : Fin n // i ≠ m} => cycleRow n hn0 i.val) = evenSubspace n := by
    intro m
    have hle : Submodule.span (ZMod 2)
        (Set.range fun i : {i : Fin n // i ≠ m} => cycleRow n hn0 i.val) ≤ evenSubspace n := by
      rw [Submodule.span_le]
      rintro _ ⟨i, rfl⟩
      exact cycleRow_mem_evenSubspace hn0 i.val
    refine Submodule.eq_of_le_of_finrank_eq hle ?_
    rw [finrank_span_eq_card (hli m), finrank_evenSubspace hn0]
    have hcard : Fintype.card {i : Fin n // i ≠ m} = (Finset.univ.erase m).card := by
      rw [← Fintype.card_coe]
      refine Fintype.card_congr
        { toFun := fun x => ⟨x.val, Finset.mem_erase.mpr ⟨x.property, Finset.mem_univ _⟩⟩
          invFun := fun x => ⟨x.val, (Finset.mem_erase.mp x.property).1⟩
          left_inv := fun _ => rfl
          right_inv := fun _ => rfl }
    rw [hcard, Finset.card_erase_of_mem (Finset.mem_univ m), Finset.card_univ, Fintype.card_fin]
  have hspan_all : Submodule.span (ZMod 2) (Set.range (cycleRow n hn0)) = evenSubspace n := by
    apply le_antisymm
    · rw [Submodule.span_le]
      rintro _ ⟨i, rfl⟩
      exact cycleRow_mem_evenSubspace hn0 i
    · rw [← hspan_sub ⟨0, hn0⟩]
      refine Submodule.span_mono ?_
      rintro _ ⟨i, rfl⟩
      exact ⟨i.val, rfl⟩
  exact ⟨hwt, hinj, hsum_zero, hli, hspan_sub, hspan_all⟩

/-! ## §2. General Unbounded Fan-In/Fan-Out XOR Circuits (`Lemma 2: XOR(C_n) = 2n`) -/

/-- A general unbounded fan-in/fan-out XOR DAG over `ZMod 2` with `n` input nodes, `s` topologically
ordered non-input nodes, and `m` output pointers. Each non-input node `i : Fin s` computes the
`ZMod 2`-sum of its predecessors `preds i ⊆ Fin n ⊕ Fin i.val`. -/
structure XorCircuit (n m : ℕ) where
  s : ℕ
  preds : ∀ i : Fin s, Finset (Fin n ⊕ Fin i.val)
  outputs : Fin m → Fin n ⊕ Fin s

/-- Total number of directed edges in the XOR DAG `C`. -/
def XorCircuit.size {n m : ℕ} (C : XorCircuit n m) : ℕ :=
  ∑ i : Fin C.s, (C.preds i).card

/-- Linear form in `(ZMod 2)^n` computed at gate `i : Fin C.s` (evaluated by strong recursion on `i.val`). -/
def XorCircuit.evalGate {n m : ℕ} (C : XorCircuit n m) : Fin C.s → (Fin n → ZMod 2)
  | i =>
    ∑ w ∈ C.preds i,
      match w with
      | Sum.inl j => Pi.single j 1
      | Sum.inr k => C.evalGate ⟨k.val, Nat.lt_trans k.isLt i.isLt⟩
termination_by i => i.val
decreasing_by exact k.isLt

lemma XorCircuit.evalGate_eq {n m : ℕ} (C : XorCircuit n m) (i : Fin C.s) :
    C.evalGate i =
      ∑ w ∈ C.preds i,
        match w with
        | Sum.inl j => Pi.single j 1
        | Sum.inr k => C.evalGate ⟨k.val, Nat.lt_trans k.isLt i.isLt⟩ := by
  conv_lhs => unfold XorCircuit.evalGate

/-- Linear form computed at any node `w : Fin n ⊕ Fin C.s` (input or gate). -/
def XorCircuit.evalNode {n m : ℕ} (C : XorCircuit n m) : Fin n ⊕ Fin C.s → (Fin n → ZMod 2)
  | Sum.inl j => Pi.single j 1
  | Sum.inr i => C.evalGate i

/-- `C` computes the `m × n` Boolean linear operator `A` over `ZMod 2` if output `k` computes row `k` of `A`. -/
def XorCircuit.ComputesLinear {n m : ℕ} (C : XorCircuit n m) (A : Matrix (Fin m) (Fin n) (ZMod 2)) :
    Prop :=
  ∀ k : Fin m, C.evalNode (C.outputs k) = A k

/-- Zero-fanout output condition (`TARGET.md` L23 / Jukna–Sergeev §1 p. 2):
outputs are `m` distinct non-input nodes of out-degree `0`. -/
def XorCircuit.IsZeroFanoutOutputs {n m : ℕ} (C : XorCircuit n m) : Prop :=
  ∃ g : Fin m → Fin C.s,
    Function.Injective g ∧
    (∀ k : Fin m, C.outputs k = Sum.inr (g k)) ∧
    (∀ k : Fin m, ∀ i : Fin C.s, ∀ h : (g k).val < i.val, Sum.inr ⟨(g k).val, h⟩ ∉ C.preds i)

/-- General XOR complexity `XOR(A)` (minimum edge count over all XOR DAGs computing `A`). -/
def xorComplexity {n m : ℕ} (A : Matrix (Fin m) (Fin n) (ZMod 2)) : ℕ :=
  sInf { e : ℕ | ∃ C : XorCircuit n m, C.ComputesLinear A ∧ C.size = e }

/-- General XOR complexity `XOR(A)` with the zero-fanout outputs condition enforced. -/
def xorComplexityZeroFanout {n m : ℕ} (A : Matrix (Fin m) (Fin n) (ZMod 2)) : ℕ :=
  sInf { e : ℕ | ∃ C : XorCircuit n m, C.IsZeroFanoutOutputs ∧ C.ComputesLinear A ∧ C.size = e }

/-- Backward single-in-degree trace-back (`PROOF.md` Lemma 2):
any node in an XOR DAG computing a vector `v` of Hamming weight `≥ 2` traces back to a non-input
gate `u : Fin C.s` with `(C.preds u).card ≥ 2` computing the exact same vector `v`. -/
lemma XorCircuit.exists_high_indeg_node {n m : ℕ} (C : XorCircuit n m)
    {w : Fin n ⊕ Fin C.s} (hwt : 2 ≤ hammingWeight (C.evalNode w)) :
    ∃ u : Fin C.s, 2 ≤ (C.preds u).card ∧ C.evalGate u = C.evalNode w := by
  cases w with
  | inl j =>
    simp only [XorCircuit.evalNode, hammingWeight_single] at hwt
    omega
  | inr g =>
    change ∃ u : Fin C.s, 2 ≤ (C.preds u).card ∧ C.evalGate u = C.evalGate g
    induction k : g.val using Nat.strong_induction_on generalizing g with
    | _ k ih =>
      by_cases hge2 : 2 ≤ (C.preds g).card
      · exact ⟨g, hge2, rfl⟩
      · by_cases h0 : (C.preds g).card = 0
        · exfalso
          have hempty : C.preds g = ∅ := Finset.card_eq_zero.mp h0
          have hg0 : C.evalGate g = 0 := by rw [C.evalGate_eq, hempty, Finset.sum_empty]
          simp only [XorCircuit.evalNode, hg0, hammingWeight_zero] at hwt
          omega
        · have h1 : (C.preds g).card = 1 := by omega
          rcases Finset.card_eq_one.mp h1 with ⟨pred, hpred⟩
          cases pred with
          | inl j =>
            exfalso
            have hg_eq : C.evalGate g = Pi.single j 1 := by
              rw [C.evalGate_eq, hpred, Finset.sum_singleton]
            simp only [XorCircuit.evalNode, hg_eq, hammingWeight_single] at hwt
            omega
          | inr r =>
            let g' : Fin C.s := ⟨r.val, Nat.lt_trans r.isLt g.isLt⟩
            have hg_eq : C.evalGate g = C.evalGate g' := by
              rw [C.evalGate_eq, hpred, Finset.sum_singleton]
            have hwt' : 2 ≤ hammingWeight (C.evalNode (Sum.inr g')) := by
              simpa [XorCircuit.evalNode, hg_eq] using hwt
            obtain ⟨u, hu2, hueq⟩ := ih r.val (k ▸ r.isLt) g' hwt' rfl
            exact ⟨u, hu2, hueq.trans hg_eq.symm⟩

/-- **Lemma 2 (`PROOF.md` Lemma 2):** For every `n ≥ 3`, `XOR(C_n) = 2n` (both unrestricted and
with zero-fanout outputs enforced). -/
theorem lemma2_general_xor_complexity (n : ℕ) (hn : 3 ≤ n) :
    xorComplexity (cycleMatrix n (by omega)) = 2 * n ∧
    xorComplexityZeroFanout (cycleMatrix n (by omega)) = 2 * n := by
  have hn0 : 0 < n := by omega
  obtain ⟨hwt, hinj, _, _, _, _⟩ := lemma1_cycle_properties n hn
  -- Explicit depth-1 XOR DAG of size `2n` with zero-fanout outputs
  let C_up : XorCircuit n n :=
    { s := n
      preds := fun i => {Sum.inl i, Sum.inl (nextIdx hn0 i)}
      outputs := fun i => Sum.inr i }
  have hup_size : C_up.size = 2 * n := by
    unfold XorCircuit.size
    have hcard : ∀ i : Fin n, (C_up.preds i).card = 2 := by
      intro i
      dsimp only [C_up]
      refine Finset.card_pair fun h => nextIdx_ne_self (by omega) i (Sum.inl.inj h).symm
    simp [hcard, C_up, mul_comm]
  have hup_comp : C_up.ComputesLinear (cycleMatrix n hn0) := by
    intro i
    change C_up.evalGate i = cycleRow n hn0 i
    rw [C_up.evalGate_eq]
    dsimp only [C_up]
    rw [Finset.sum_pair (fun h => nextIdx_ne_self (by omega) i (Sum.inl.inj h).symm)]
    rfl
  have hup_zfo : C_up.IsZeroFanoutOutputs := by
    refine ⟨id, Function.injective_id, fun _ => rfl, fun k i h hmem => ?_⟩
    dsimp only [C_up] at hmem
    simp at hmem
  -- Universal lower bound `2n ≤ C.size` for EVERY XOR DAG `C` computing `C_n`
  have hlb : ∀ C : XorCircuit n n, C.ComputesLinear (cycleMatrix n hn0) → 2 * n ≤ C.size := by
    intro C hcomp
    have hex : ∀ i : Fin n, ∃ u : Fin C.s, 2 ≤ (C.preds u).card ∧ C.evalGate u = cycleRow n hn0 i := by
      intro i
      have hwt_i : 2 ≤ hammingWeight (C.evalNode (C.outputs i)) := by
        rw [hcomp i]; exact le_of_eq (hwt i).symm
      obtain ⟨u, hu2, hueq⟩ := C.exists_high_indeg_node hwt_i
      exact ⟨u, hu2, hueq.trans (hcomp i)⟩
    choose uOf hu2 huEq using hex
    have hu_inj : Function.Injective uOf := by
      intro a b hab
      exact hinj ((huEq a).symm.trans ((congrArg C.evalGate hab).trans (huEq b)))
    let S : Finset (Fin C.s) := Finset.univ.image uOf
    have hScard : S.card = n := by
      rw [Finset.card_image_of_injective _ hu_inj, Finset.card_univ, Fintype.card_fin]
    calc 2 * n
        = ∑ _u ∈ S, 2 := by simp [hScard, mul_comm]
      _ ≤ ∑ u ∈ S, (C.preds u).card := by
          refine Finset.sum_le_sum fun u hu => ?_
          rcases Finset.mem_image.mp hu with ⟨i, _, rfl⟩
          exact hu2 i
      _ ≤ ∑ u : Fin C.s, (C.preds u).card :=
          Finset.sum_le_sum_of_subset (Finset.subset_univ S)
      _ = C.size := rfl
  constructor
  · apply le_antisymm
    · exact Nat.sInf_le ⟨C_up, hup_comp, hup_size⟩
    · refine le_csInf ⟨2 * n, C_up, hup_comp, hup_size⟩ ?_
      rintro e ⟨C, hcomp, rfl⟩
      exact hlb C hcomp
  · apply le_antisymm
    · exact Nat.sInf_le ⟨C_up, hup_zfo, hup_comp, hup_size⟩
    · refine le_csInf ⟨2 * n, C_up, hup_zfo, hup_comp, hup_size⟩ ?_
      rintro e ⟨C, _, hcomp, rfl⟩
      exact hlb C hcomp

/-! ## §3. In-Place XOR Programs (`Theorem 3: XOR_{in-place}(C_n) = 3n - 3`) -/

/-- A single step of an in-place XOR program on `n` bit registers:
overwrite register `dst` with `∑ j ∈ srcs, R[j]` at edge cost `srcs.card`. -/
structure InPlaceStep (n : ℕ) where
  dst : Fin n
  srcs : Finset (Fin n)

/-- An in-place XOR program on `n` registers is a finite sequence of `InPlaceStep n` instructions. -/
abbrev InPlaceProgram (n : ℕ) := List (InPlaceStep n)

/-- Initial register state `R_i^{(0)} = e_i` (standard basis vector). -/
def initState (n : ℕ) : Fin n → (Fin n → ZMod 2) :=
  fun i => Pi.single i 1

/-- Execute one in-place step on register state `st`. -/
def stepState {n : ℕ} (st : Fin n → (Fin n → ZMod 2)) (step : InPlaceStep n) :
    Fin n → (Fin n → ZMod 2) :=
  Function.update st step.dst (∑ j ∈ step.srcs, st j)

/-- Register state after executing program `P` starting from `st`. -/
def runFrom {n : ℕ} : (Fin n → (Fin n → ZMod 2)) → InPlaceProgram n → (Fin n → (Fin n → ZMod 2))
  | st, [] => st
  | st, step :: rest => runFrom (stepState st step) rest

/-- Register state after executing program `P` from `initState n`. -/
def runProgram {n : ℕ} (P : InPlaceProgram n) : Fin n → (Fin n → ZMod 2) :=
  runFrom (initState n) P

/-- Register state after executing the first `t` steps of `P` (`0 ≤ t ≤ P.length`). -/
def stateAt {n : ℕ} (P : InPlaceProgram n) (t : ℕ) : Fin n → (Fin n → ZMod 2) :=
  runProgram (P.take t)

lemma stateAt_zero {n : ℕ} (P : InPlaceProgram n) : stateAt P 0 = initState n := rfl

lemma stateAt_length {n : ℕ} (P : InPlaceProgram n) : stateAt P P.length = runProgram P := by
  simp [stateAt]

lemma runFrom_append {n : ℕ} (st : Fin n → (Fin n → ZMod 2)) (P Q : InPlaceProgram n) :
    runFrom st (P ++ Q) = runFrom (runFrom st P) Q := by
  induction P generalizing st with
  | nil => rfl
  | cons hd tl ih => exact ih (stepState st hd)

lemma stateAt_succ {n : ℕ} (P : InPlaceProgram n) {t : ℕ} (ht : t < P.length) :
    stateAt P (t + 1) = stepState (stateAt P t) P[t] := by
  unfold stateAt runProgram
  rw [List.take_succ_eq_append_getElem ht, runFrom_append]
  rfl

/-- Total edge cost `∑_{t=1}^T |S_t|` of an in-place XOR program. -/
def programCost {n : ℕ} (P : InPlaceProgram n) : ℕ :=
  (P.map fun step => step.srcs.card).sum

lemma programCost_eq_sum_fin {n : ℕ} (P : InPlaceProgram n) :
    programCost P = ∑ t : Fin P.length, P[t.val].srcs.card := by
  induction P with
  | nil => simp [programCost]
  | cons hd tl ih =>
    simp only [programCost, List.map_cons, List.sum_cons, Fin.sum_univ_succ, List.length_cons,
      Fin.val_zero, List.getElem_cons_zero, Fin.val_succ, List.getElem_cons_succ]
    exact congrArg (hd.srcs.card + ·) ih

/-- An in-place program `P` computes the `n × n` linear operator `A` over `ZMod 2` if at termination
some permutation `π` of the `n` registers holds the `n` rows of `A` (`TARGET.md` L24). -/
def ComputesInPlace {n : ℕ} (P : InPlaceProgram n) (A : Matrix (Fin n) (Fin n) (ZMod 2)) : Prop :=
  ∃ π : Equiv.Perm (Fin n), ∀ i : Fin n, runProgram P (π i) = A i

/-- In-place XOR complexity `XOR_{in-place}(A)`. -/
def inPlaceXorComplexity {n : ℕ} (A : Matrix (Fin n) (Fin n) (ZMod 2)) : ℕ :=
  sInf { c : ℕ | ∃ P : InPlaceProgram n, ComputesInPlace P A ∧ programCost P = c }

/-- Strip identity no-op steps (`srcs = {dst}`) without changing the final register state or increasing cost. -/
def stripNoOps {n : ℕ} (P : InPlaceProgram n) : InPlaceProgram n :=
  P.filter fun step => decide (step.srcs ≠ {step.dst})

lemma runFrom_stripNoOps {n : ℕ} (st : Fin n → (Fin n → ZMod 2)) (P : InPlaceProgram n) :
    runFrom st (stripNoOps P) = runFrom st P := by
  induction P generalizing st with
  | nil => rfl
  | cons hd tl ih =>
    unfold stripNoOps
    rw [List.filter_cons]
    by_cases hnoop : hd.srcs = {hd.dst}
    · have hf : decide (hd.srcs ≠ {hd.dst}) = false := decide_eq_false (not_not.mpr hnoop)
      simp only [hf, Bool.false_eq_true, ↓reduceIte]
      have hst : stepState st hd = st := by
        ext r
        unfold stepState
        by_cases hr : r = hd.dst
        · subst hr; simp [hnoop]
        · simp [Function.update_of_ne hr]
      change runFrom st (stripNoOps tl) = runFrom (stepState st hd) tl
      rw [hst]
      exact ih st
    · have ht : decide (hd.srcs ≠ {hd.dst}) = true := decide_eq_true hnoop
      simp only [ht, ↓reduceIte]
      exact ih (stepState st hd)

lemma programCost_stripNoOps_le {n : ℕ} (P : InPlaceProgram n) :
    programCost (stripNoOps P) ≤ programCost P := by
  induction P with
  | nil => simp [stripNoOps, programCost]
  | cons hd tl ih =>
    unfold stripNoOps
    rw [List.filter_cons]
    by_cases h : decide (hd.srcs ≠ {hd.dst}) = true
    · simp only [h, ↓reduceIte, programCost, List.map_cons, List.sum_cons]
      have := ih; unfold stripNoOps programCost at this; omega
    · have hf : decide (hd.srcs ≠ {hd.dst}) = false := Bool.eq_false_iff.mpr h
      simp only [hf, Bool.false_eq_true, ↓reduceIte, programCost, List.map_cons, List.sum_cons]
      have := ih; unfold stripNoOps programCost at this; omega

lemma stripNoOps_no_noop {n : ℕ} (P : InPlaceProgram n) {t : ℕ} (ht : t < (stripNoOps P).length) :
    (stripNoOps P)[t].srcs ≠ {(stripNoOps P)[t].dst} := by
  have hmem : (stripNoOps P)[t] ∈ stripNoOps P := List.getElem_mem ht
  unfold stripNoOps at hmem
  exact of_decide_eq_true (List.mem_filter.mp hmem).2

/-- **Part A (Upper Bound, `PROOF.md` Theorem 3 Part A):**
For every `n ≥ 3`, there exists an explicit `n`-step in-place XOR program computing `C_n`
at total edge cost `3n - 3`. -/
lemma inPlace_upper (n : ℕ) (hn : 3 ≤ n) :
    ∃ P : InPlaceProgram n, ComputesInPlace P (cycleMatrix n (by omega)) ∧ programCost P = 3 * n - 3 := by
  have hn0 : 0 < n := by omega
  obtain ⟨_, _, hsum_zero, _, _, _⟩ := lemma1_cycle_properties n hn
  let step1 : List (InPlaceStep n) :=
    (List.finRange (n - 1)).map fun k =>
      { dst := ⟨k.val, by omega⟩
        srcs := {⟨k.val, by omega⟩, ⟨k.val + 1, by omega⟩} }
  let lastIdx : Fin n := ⟨n - 1, by omega⟩
  let lastStep : InPlaceStep n :=
    { dst := lastIdx
      srcs := Finset.univ.erase lastIdx }
  let P : InPlaceProgram n := step1 ++ [lastStep]
  -- Prefix invariant after the first `r` steps of `step1` (`0 ≤ r ≤ n - 1`)
  have hpref : ∀ r : ℕ, (hr : r ≤ n - 1) →
      ∀ j : Fin n,
        runProgram (step1.take r) j =
          if j.val < r then cycleRow n hn0 j else initState n j := by
    intro r
    induction r with
    | zero =>
      intro _ j
      simp [runProgram, runFrom]
    | succ r' ih =>
      intro hr j
      have hlen_s1 : step1.length = n - 1 := by simp [step1]
      have hlt : r' < step1.length := by omega
      have htake : step1.take (r' + 1) = step1.take r' ++ [step1[r']] :=
        List.take_succ_eq_append_getElem hlt
      unfold runProgram
      rw [htake, runFrom_append]
      change stepState (runProgram (step1.take r')) step1[r'] j = _
      have hget : step1[r'] =
          { dst := ⟨r', by omega⟩, srcs := {⟨r', by omega⟩, ⟨r' + 1, by omega⟩} } := by
        simp [step1]
      rw [hget]
      unfold stepState
      by_cases hj : j.val = r'
      · have hj_eq : j = ⟨r', by omega⟩ := Fin.ext hj
        rw [hj_eq, Function.update_self]
        have hne : (⟨r', by omega⟩ : Fin n) ≠ ⟨r' + 1, by omega⟩ := fun h => by
          have := congrArg Fin.val h; dsimp at this; omega
        rw [Finset.sum_pair hne, ih (by omega) ⟨r', by omega⟩, ih (by omega) ⟨r' + 1, by omega⟩]
        have hn1 : ¬ (r' < r') := Nat.lt_irrefl r'
        have hn2 : ¬ (r' + 1 < r') := by omega
        have hlt_r : r' < r' + 1 := Nat.lt_succ_self r'
        simp only [hn1, hn2, hlt_r, ↓reduceIte, initState]
        unfold cycleRow
        congr 2
        apply Fin.ext
        rw [nextIdx_val]
        have hlt_n : r' + 1 < n := by omega
        simp [hlt_n]
      · have hj_ne : j ≠ ⟨r', by omega⟩ := fun h => hj (congrArg Fin.val h)
        rw [Function.update_of_ne hj_ne, ih (by omega) j]
        by_cases hlt' : j.val < r'
        · have hlt'' : j.val < r' + 1 := by omega
          simp [hlt', hlt'']
        · have hnot'' : ¬ (j.val < r' + 1) := by omega
          simp [hlt', hnot'']
  have hcomp : ComputesInPlace P (cycleMatrix n hn0) := by
    refine ⟨Equiv.refl (Fin n), fun i => ?_⟩
    dsimp only [Equiv.refl_apply]
    unfold runProgram P
    rw [runFrom_append]
    change stepState (runProgram step1) lastStep i = cycleRow n hn0 i
    have hstep1_eq : step1 = step1.take (n - 1) := by
      rw [List.take_of_length_le]; simp [step1]
    have hbefore : ∀ j : Fin n, runProgram step1 j =
        if j.val < n - 1 then cycleRow n hn0 j else initState n j := by
      intro j
      rw [hstep1_eq]
      exact hpref (n - 1) le_rfl j
    unfold stepState lastStep
    by_cases hi : i = lastIdx
    · subst hi
      rw [Function.update_self]
      have hsum_er : ∑ j ∈ Finset.univ.erase lastIdx, runProgram step1 j =
          ∑ j ∈ Finset.univ.erase lastIdx, cycleRow n hn0 j := by
        refine Finset.sum_congr rfl fun j hj => ?_
        rw [hbefore j]
        have hlt : j.val < n - 1 := by
          have hne : j ≠ lastIdx := (Finset.mem_erase.mp hj).1
          have hval : j.val ≠ n - 1 := fun h => hne (Fin.ext h)
          have := j.isLt
          omega
        simp [hlt]
      rw [hsum_er]
      -- Since `∑ j, y_j = 0` in `ZMod 2`, `∑_{j ≠ lastIdx} y_j = y_{lastIdx}`!
      have hsplit : cycleRow n hn0 lastIdx + ∑ j ∈ Finset.univ.erase lastIdx, cycleRow n hn0 j = 0 := by
        rw [Finset.add_sum_erase _ _ (Finset.mem_univ lastIdx), hsum_zero]
      ext k
      have hk := congrFun hsplit k
      simp only [Pi.add_apply, Pi.zero_apply] at hk
      exact (zmod2_eq_of_add_eq_zero hk).symm
    · rw [Function.update_of_ne hi, hbefore i]
      have hlt : i.val < n - 1 := by
        have hval : i.val ≠ n - 1 := fun h => hi (Fin.ext h)
        have := i.isLt
        omega
      simp [hlt]
  have hcost : programCost P = 3 * n - 3 := by
    unfold programCost P
    rw [List.map_append, List.sum_append]
    have hc1 : (step1.map fun s => s.srcs.card).sum = 2 * (n - 1) := by
      have hmap : step1.map (fun s => s.srcs.card) = List.replicate (n - 1) 2 := by
        apply List.ext_getElem
        · simp [step1]
        · intro i h1 h2
          simp only [List.getElem_map, List.getElem_replicate, step1, List.getElem_finRange]
          refine Finset.card_pair fun h => ?_
          have := congrArg Fin.val h; dsimp at this; omega
      rw [hmap, List.sum_replicate, smul_eq_mul]
      ring
    have hc2 : ([lastStep].map fun s => s.srcs.card).sum = n - 1 := by
      simp [lastStep, Finset.card_erase_of_mem (Finset.mem_univ _)]
    rw [hc1, hc2]
    omega
  exact ⟨P, hcomp, hcost⟩

/-- **Part B (Lower Bound, `PROOF.md` Theorem 3 Part B):**
For every `n ≥ 3`, every in-place XOR program computing `C_n` has edge cost at least `3n - 3`. -/
lemma inPlace_lower (n : ℕ) (hn : 3 ≤ n) (P0 : InPlaceProgram n)
    (hcomp0 : ComputesInPlace P0 (cycleMatrix n (by omega))) :
    3 * n - 3 ≤ programCost P0 := by
  have hn0 : 0 < n := by omega
  obtain ⟨_, _, hsum_zero, hli_sub, hspan_sub, hspan_all⟩ := lemma1_cycle_properties n hn
  -- Step 0: strip identity no-ops (`srcs = {dst}`)
  let P := stripNoOps P0
  have hcost_le : programCost P ≤ programCost P0 := programCost_stripNoOps_le P0
  have hcomp : ComputesInPlace P (cycleMatrix n hn0) := by
    rcases hcomp0 with ⟨π, hπ⟩
    refine ⟨π, fun i => ?_⟩
    unfold runProgram P
    rw [runFrom_stripNoOps]
    exact hπ i
  have hno_noop : ∀ t : ℕ, (ht : t < P.length) → P[t].srcs ≠ {P[t].dst} :=
    fun _ ht => stripNoOps_no_noop P0 ht
  -- Span subspace `W t = span { stateAt P t r : r ∈ Fin n }`
  let W (t : ℕ) : Submodule (ZMod 2) (Fin n → ZMod 2) :=
    Submodule.span (ZMod 2) (Set.range (stateAt P t))
  have hW_antitone_step : ∀ t : ℕ, t < P.length → W (t + 1) ≤ W t := by
    intro t ht
    rw [Submodule.span_le]
    rintro _ ⟨r, rfl⟩
    rw [stateAt_succ P ht]
    unfold stepState
    by_cases hr : r = P[t].dst
    · subst hr
      rw [Function.update_self]
      exact Submodule.sum_mem _ fun j _ => Submodule.subset_span ⟨j, rfl⟩
    · rw [Function.update_of_ne hr]
      exact Submodule.subset_span ⟨r, rfl⟩
  have hW_antitone : ∀ t₁ t₂ : ℕ, t₁ ≤ t₂ → t₂ ≤ P.length → W t₂ ≤ W t₁ := by
    intro t₁ t₂ hle hlen
    induction t₂ with
    | zero =>
      have : t₁ = 0 := by omega
      subst this; exact le_rfl
    | succ t' ih =>
      by_cases hEq : t₁ = t' + 1
      · subst hEq; exact le_rfl
      · exact le_trans (hW_antitone_step t' (by omega)) (ih (by omega) (by omega))
  -- Initial state is linearly independent (`W 0 = ⊤`), final state has `W T = evenSubspace n` (not linearly independent)
  have hli0 : LinearIndependent (ZMod 2) (stateAt P 0) := by
    rw [stateAt_zero]
    have hbasis : (Pi.basisFun (ZMod 2) (Fin n) : Fin n → (Fin n → ZMod 2)) = initState n := by
      ext i j; simp [Pi.basisFun_apply, initState]
    rw [← hbasis]
    exact (Pi.basisFun (ZMod 2) (Fin n)).linearIndependent
  have hWT : W P.length = evenSubspace n := by
    rcases hcomp with ⟨π, hπ⟩
    have hrange : Set.range (stateAt P P.length) = Set.range (cycleRow n hn0) := by
      ext v
      simp only [Set.mem_range, stateAt_length]
      constructor
      · rintro ⟨r, rfl⟩
        refine ⟨π.symm r, ?_⟩
        have h1 := hπ (π.symm r)
        simp only [Equiv.apply_symm_apply] at h1
        exact h1.symm
      · rintro ⟨i, rfl⟩
        exact ⟨π i, hπ i⟩
    dsimp only [W]
    rw [hrange, hspan_all]
  have hnot_liT : ¬ LinearIndependent (ZMod 2) (stateAt P P.length) := by
    intro hliT
    have hcard := finrank_span_eq_card hliT
    change Module.finrank (ZMod 2) (W P.length) = Fintype.card (Fin n) at hcard
    rw [hWT, finrank_evenSubspace hn0, Fintype.card_fin] at hcard
    omega
  -- Let `tStar` be the smallest `t ≤ P.length` where `stateAt P t` is NOT linearly independent
  have hex_dep : ∃ t : ℕ, t ≤ P.length ∧ ¬ LinearIndependent (ZMod 2) (stateAt P t) :=
    ⟨P.length, le_rfl, hnot_liT⟩
  let tStar : ℕ := Nat.find hex_dep
  have htStar_spec : tStar ≤ P.length ∧ ¬ LinearIndependent (ZMod 2) (stateAt P tStar) :=
    Nat.find_spec hex_dep
  have htStar_min : ∀ t : ℕ, t < tStar → LinearIndependent (ZMod 2) (stateAt P t) := by
    intro t hlt
    by_contra hdep
    exact Nat.find_min hex_dep hlt ⟨le_trans (le_of_lt hlt) htStar_spec.1, hdep⟩
  have htStar_pos : 0 < tStar := by
    by_contra h0
    have hEq : tStar = 0 := by omega
    rw [hEq] at htStar_spec
    exact htStar_spec.2 hli0
  let t₀ : ℕ := tStar - 1
  have ht₀_lt : t₀ < P.length := by omega
  have htStar_eq : t₀ + 1 = tStar := by omega
  have hli_t₀ : LinearIndependent (ZMod 2) (stateAt P t₀) := htStar_min t₀ (by omega)
  -- `W tStar = evenSubspace n`
  have hW_tStar : W tStar = evenSubspace n := by
    have hge : evenSubspace n ≤ W tStar := by
      rw [← hWT]
      exact hW_antitone tStar P.length htStar_spec.1 le_rfl
    have hfin_le : Module.finrank (ZMod 2) (W tStar) ≤ n - 1 := by
      have hlt_n : Module.finrank (ZMod 2) (W tStar) < n := by
        by_contra hge_n
        push Not at hge_n
        have hle_n : Module.finrank (ZMod 2) (W tStar) ≤ n := by
          have := Submodule.finrank_le (W tStar)
          rwa [Module.finrank_pi, Fintype.card_fin] at this
        have hEq_n : Module.finrank (ZMod 2) (W tStar) = Fintype.card (Fin n) := by
          rw [Fintype.card_fin]; omega
        have htop : W tStar = ⊤ :=
          Submodule.eq_top_of_finrank_eq (by rw [Module.finrank_pi]; exact hEq_n)
        have hli_tStar : LinearIndependent (ZMod 2) (stateAt P tStar) :=
          linearIndependent_of_top_le_span_of_card_eq_finrank
            (by rw [← htop]) (by rw [Module.finrank_pi, Fintype.card_fin])
        exact htStar_spec.2 hli_tStar
      omega
    have hfin_ge : n - 1 ≤ Module.finrank (ZMod 2) (W tStar) := by
      rw [← finrank_evenSubspace hn0]
      exact Submodule.finrank_mono hge
    exact (Submodule.eq_of_le_of_finrank_eq hge (by rw [finrank_evenSubspace hn0]; omega)).symm
  -- Step `t₀` overwrites `iStar := P[t₀].dst`; let `J := univ.erase iStar`
  let iStar : Fin n := P[t₀].dst
  let J : Finset (Fin n) := Finset.univ.erase iStar
  have hJ_card : J.card = n - 1 := by
    rw [Finset.card_erase_of_mem (Finset.mem_univ iStar), Finset.card_univ, Fintype.card_fin]
  -- Every `j ∈ J` is unchanged at step `t₀`, hence `stateAt P t₀ j ∈ W tStar = evenSubspace n`!
  have hJ_even : ∀ j ∈ J, stateAt P t₀ j ∈ evenSubspace n := by
    intro j hj
    have hne : j ≠ iStar := (Finset.mem_erase.mp hj).1
    have hEq : stateAt P tStar j = stateAt P t₀ j := by
      rw [← htStar_eq, stateAt_succ P ht₀_lt]
      unfold stepState
      exact Function.update_of_ne hne _ _
    rw [← hEq, ← hW_tStar]
    exact Submodule.subset_span ⟨j, rfl⟩
  -- Meanwhile `stateAt P t₀ iStar ∉ evenSubspace n` (otherwise all `n` vectors of `stateAt P t₀` lie in `Even_n`!)
  have hiStar_odd : stateAt P t₀ iStar ∉ evenSubspace n := by
    intro hmem
    have hW_le : W t₀ ≤ evenSubspace n := by
      rw [Submodule.span_le]
      rintro _ ⟨r, rfl⟩
      by_cases hr : r = iStar
      · subst hr; exact hmem
      · exact hJ_even r (Finset.mem_erase.mpr ⟨hr, Finset.mem_univ r⟩)
    have hfin := Submodule.finrank_mono hW_le
    rw [finrank_span_eq_card hli_t₀, finrank_evenSubspace hn0, Fintype.card_fin] at hfin
    omega
  -- Therefore `iStar ∉ P[t₀].srcs` (since `stateAt P tStar iStar ∈ evenSubspace n`!)
  have hiStar_not_in_srcs : iStar ∉ P[t₀].srcs := by
    intro hmem
    have hnew_even : stateAt P tStar iStar ∈ evenSubspace n := by
      rw [← hW_tStar]; exact Submodule.subset_span ⟨iStar, rfl⟩
    rw [← htStar_eq, stateAt_succ P ht₀_lt] at hnew_even
    unfold stepState at hnew_even
    rw [Function.update_self] at hnew_even
    have hsum_apply : sumCoord n (∑ j ∈ P[t₀].srcs, stateAt P t₀ j) = 0 := hnew_even
    rw [map_sum, ← Finset.add_sum_erase _ _ hmem] at hsum_apply
    have hrest_zero : ∑ j ∈ P[t₀].srcs.erase iStar, sumCoord n (stateAt P t₀ j) = 0 := by
      refine Finset.sum_eq_zero fun j hj => ?_
      exact hJ_even j (Finset.mem_erase.mpr ⟨(Finset.mem_erase.mp hj).1, Finset.mem_univ j⟩)
    rw [hrest_zero, add_zero] at hsum_apply
    exact hiStar_odd hsum_apply
  -- **PHASE 1 (`t < t₀`): `n - 1 ≤ t₀` and every step `t < t₀` has cost `≥ 2`!**
  have hstep_ge2 : ∀ t : ℕ, (ht : t < t₀) → 2 ≤ (P[t]'(by omega)).srcs.card := by
    intro t ht
    have htP : t < P.length := by omega
    have hli_next : LinearIndependent (ZMod 2) (stateAt P (t + 1)) := htStar_min (t + 1) (by omega)
    by_contra hlt2
    by_cases h0 : P[t].srcs.card = 0
    · have hempty : P[t].srcs = ∅ := Finset.card_eq_zero.mp h0
      have hval0 : stateAt P (t + 1) P[t].dst = 0 := by
        rw [stateAt_succ P htP]
        unfold stepState
        rw [Function.update_self, hempty, Finset.sum_empty]
      exact hli_next.ne_zero P[t].dst hval0
    · have h1 : P[t].srcs.card = 1 := by omega
      rcases Finset.card_eq_one.mp h1 with ⟨j, hj⟩
      have hj_ne : j ≠ P[t].dst := fun hEq =>
        hno_noop t htP (by rw [hj, hEq])
      have hdup : stateAt P (t + 1) P[t].dst = stateAt P (t + 1) j := by
        rw [stateAt_succ P htP]
        unfold stepState
        rw [Function.update_self, Function.update_of_ne hj_ne, hj, Finset.sum_singleton]
      exact hj_ne (hli_next.injective hdup).symm
  -- Count of even-weight registers increases by at most 1 per step, starting at 0 and reaching `≥ n - 1` at `t₀`
  let evenCnt (t : ℕ) : ℕ := (Finset.univ.filter fun r : Fin n => stateAt P t r ∈ evenSubspace n).card
  have hevenCnt_0 : evenCnt 0 = 0 := by
    dsimp only [evenCnt]
    rw [Finset.card_eq_zero, Finset.filter_eq_empty_iff]
    intro r _
    rw [stateAt_zero]
    exact single_not_mem_evenSubspace r
  have hevenCnt_step : ∀ t : ℕ, t < P.length → evenCnt (t + 1) ≤ evenCnt t + 1 := by
    intro t ht
    let d := P[t].dst
    have hsub : (Finset.univ.filter fun r : Fin n => stateAt P (t + 1) r ∈ evenSubspace n) ⊆
        insert d (Finset.univ.filter fun r : Fin n => stateAt P t r ∈ evenSubspace n) := by
      intro r hr
      rcases Finset.mem_filter.mp hr with ⟨_, hev⟩
      by_cases hrd : r = d
      · subst hrd; exact Finset.mem_insert_self _ _
      · refine Finset.mem_insert_of_mem (Finset.mem_filter.mpr ⟨Finset.mem_univ r, ?_⟩)
        rw [stateAt_succ P ht] at hev
        unfold stepState at hev
        rwa [Function.update_of_ne hrd] at hev
    calc evenCnt (t + 1)
        ≤ (insert d (Finset.univ.filter fun r : Fin n => stateAt P t r ∈ evenSubspace n)).card :=
          Finset.card_le_card hsub
      _ ≤ evenCnt t + 1 := Finset.card_insert_le _ _
  have hevenCnt_le : ∀ t : ℕ, t ≤ P.length → evenCnt t ≤ t := by
    intro t
    induction t with
    | zero => intro _; rw [hevenCnt_0]
    | succ t' ih =>
      intro hle
      have := hevenCnt_step t' (by omega)
      have := ih (by omega)
      omega
  have hevenCnt_t₀ : n - 1 ≤ evenCnt t₀ := by
    rw [← hJ_card]
    refine Finset.card_le_card fun j hj => Finset.mem_filter.mpr ⟨Finset.mem_univ j, hJ_even j hj⟩
  have ht₀_ge : n - 1 ≤ t₀ := le_trans hevenCnt_t₀ (hevenCnt_le t₀ (le_of_lt ht₀_lt))
  -- **PHASE 2 (`t₀ ≤ t < P.length`): every `j₀ ∈ J` MUST appear in `P[t].srcs` for some `t ∈ [t₀, P.length)`!**
  have hphase2_hit : ∀ j₀ ∈ J, ∃ t : Fin P.length, t₀ ≤ t.val ∧ j₀ ∈ P[t.val].srcs := by
    intro j₀ hj₀
    by_contra hnever
    push Not at hnever
    let H : Submodule (ZMod 2) (Fin n → ZMod 2) :=
      Submodule.span (ZMod 2) ((stateAt P t₀) '' (J.erase j₀ : Set (Fin n)))
    -- Invariant for all `t` with `tStar ≤ t ≤ P.length`: every `r ≠ j₀` has `stateAt P t r ∈ H`!
    have hinv : ∀ d : ℕ, tStar + d ≤ P.length →
        ∀ r : Fin n, r ≠ j₀ → stateAt P (tStar + d) r ∈ H := by
      intro d
      induction d with
      | zero =>
        intro _ r hr
        rw [add_zero, ← htStar_eq, stateAt_succ P ht₀_lt]
        unfold stepState
        by_cases hri : r = iStar
        · subst hri
          rw [Function.update_self]
          refine Submodule.sum_mem H fun j hj => ?_
          have hj_ne_i : j ≠ iStar := fun h => hiStar_not_in_srcs (h ▸ hj)
          have hj_ne_j0 : j ≠ j₀ := fun h => hnever ⟨t₀, ht₀_lt⟩ le_rfl (h ▸ hj)
          exact Submodule.subset_span ⟨j, Finset.mem_coe.mpr
            (Finset.mem_erase.mpr ⟨hj_ne_j0, Finset.mem_erase.mpr ⟨hj_ne_i, Finset.mem_univ j⟩⟩), rfl⟩
        · rw [Function.update_of_ne hri]
          exact Submodule.subset_span ⟨r, Finset.mem_coe.mpr
            (Finset.mem_erase.mpr ⟨hr, Finset.mem_erase.mpr ⟨hri, Finset.mem_univ r⟩⟩), rfl⟩
      | succ d' ih =>
        intro hle r hr
        have hlt : tStar + d' < P.length := by omega
        have heq_t : tStar + (d' + 1) = (tStar + d') + 1 := by omega
        rw [heq_t, stateAt_succ P hlt]
        unfold stepState
        by_cases hrd : r = P[tStar + d'].dst
        · subst hrd
          rw [Function.update_self]
          refine Submodule.sum_mem H fun j hj => ?_
          have hj_ne_j0 : j ≠ j₀ := fun h =>
            hnever ⟨tStar + d', hlt⟩ (by dsimp; omega) (h ▸ hj)
          exact ih (by omega) j hj_ne_j0
        · rw [Function.update_of_ne hrd]
          exact ih (by omega) r hr
    -- At `t = P.length`, all `n - 1` registers `r ≠ j₀` lie in `H`!
    have hall_T : ∀ r : Fin n, r ≠ j₀ → stateAt P P.length r ∈ H := by
      have heq_len : tStar + (P.length - tStar) = P.length := by omega
      intro r hr
      rw [← heq_len]
      exact hinv (P.length - tStar) (by omega) r hr
    -- Since final state is a permutation `π` of `(y_0, ..., y_{n-1})`, `Y \ {y_{π⁻¹ j₀}} ⊆ H`!
    rcases hcomp with ⟨π, hπ⟩
    let m : Fin n := π.symm j₀
    have hEven_le_H : evenSubspace n ≤ H := by
      rw [← hspan_sub m, Submodule.span_le]
      rintro _ ⟨i, rfl⟩
      have hne : π i.val ≠ j₀ := fun h => i.property (by simpa [m] using congrArg π.symm h)
      have hmem := hall_T (π i.val) hne
      rw [stateAt_length, hπ i.val] at hmem
      exact hmem
    -- Therefore `stateAt P t₀ j₀ ∈ evenSubspace n ≤ H = span { stateAt P t₀ j : j ∈ J.erase j₀ }`!
    have hj0_in_H : stateAt P t₀ j₀ ∈ H := hEven_le_H (hJ_even j₀ hj₀)
    -- Contradiction with linear independence of `stateAt P t₀`!
    have hnot_in : stateAt P t₀ j₀ ∉ H := by
      have hdisj_mem : j₀ ∉ (J.erase j₀ : Set (Fin n)) := by simp
      exact hli_t₀.notMem_span_image hdisj_mem
    exact hnot_in hj0_in_H
  -- Sum Phase 1 (`t < t₀`) and Phase 2 (`t₀ ≤ t`)!
  let S1 : Finset (Fin P.length) := Finset.univ.filter fun t : Fin P.length => t.val < t₀
  let S2 : Finset (Fin P.length) := Finset.univ.filter fun t : Fin P.length => t₀ ≤ t.val
  have hdisj_S : Disjoint S1 S2 := by
    rw [Finset.disjoint_left]
    intro t h1 h2
    have := (Finset.mem_filter.mp h1).2
    have := (Finset.mem_filter.mp h2).2
    omega
  have hunion_S : S1 ∪ S2 = Finset.univ := by
    ext t
    simp only [Finset.mem_union, Finset.mem_filter, Finset.mem_univ, true_and, iff_true, S1, S2]
    omega
  have hS1_card : S1.card = t₀ := by
    have heq : S1 = (Finset.univ : Finset (Fin t₀)).image fun k => ⟨k.val, Nat.lt_trans k.isLt ht₀_lt⟩ := by
      ext t
      simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_image, S1]
      constructor
      · intro h; exact ⟨⟨t.val, h⟩, rfl⟩
      · rintro ⟨k, rfl⟩; exact k.isLt
    rw [heq, Finset.card_image_of_injective]
    · simp
    · intro a b h; dsimp only at h; exact Fin.ext (congrArg (Fin.val : Fin P.length → ℕ) h)
  have hphase1 : 2 * (n - 1) ≤ ∑ t ∈ S1, P[t.val].srcs.card := by
    calc 2 * (n - 1)
        ≤ 2 * t₀ := Nat.mul_le_mul_left 2 ht₀_ge
      _ = ∑ _t ∈ S1, 2 := by simp [hS1_card, mul_comm]
      _ ≤ ∑ t ∈ S1, P[t.val].srcs.card :=
          Finset.sum_le_sum fun t ht => hstep_ge2 t.val (Finset.mem_filter.mp ht).2
  have hphase2 : n - 1 ≤ ∑ t ∈ S2, P[t.val].srcs.card := by
    have hsub : J ⊆ S2.biUnion fun t => P[t.val].srcs := by
      intro j hj
      obtain ⟨t, ht_ge, hmem⟩ := hphase2_hit j hj
      exact Finset.mem_biUnion.mpr ⟨t, Finset.mem_filter.mpr ⟨Finset.mem_univ t, ht_ge⟩, hmem⟩
    calc n - 1
        = J.card := hJ_card.symm
      _ ≤ (S2.biUnion fun t => P[t.val].srcs).card := Finset.card_le_card hsub
      _ ≤ ∑ t ∈ S2, P[t.val].srcs.card := Finset.card_biUnion_le
  have hP_ge : 3 * n - 3 ≤ programCost P := by
    rw [programCost_eq_sum_fin, ← hunion_S, Finset.sum_union hdisj_S]
    omega
  exact le_trans hP_ge hcost_le

/-- **Theorem 3 (`PROOF.md` Theorem 3):** For every `n ≥ 3`, `XOR_{in-place}(C_n) = 3n - 3`. -/
theorem theorem3_inplace_xor_complexity (n : ℕ) (hn : 3 ≤ n) :
    inPlaceXorComplexity (cycleMatrix n (by omega)) = 3 * n - 3 := by
  obtain ⟨P, hcomp, hcost⟩ := inPlace_upper n hn
  apply le_antisymm
  · exact Nat.sInf_le ⟨P, hcomp, hcost⟩
  · refine le_csInf ⟨3 * n - 3, P, hcomp, hcost⟩ ?_
    rintro c ⟨Q, hQcomp, rfl⟩
    exact inPlace_lower n hn Q hQcomp

/-! ## §4. Explicit Separation & Affirmative Resolution of Jukna–Sergeev §7 Follow-Up -/

/-- **Main Separation Theorem (`PROOF.md` Theorem 3 & `TARGET.md`):**
For every `n ≥ 4`, the `n × n` cycle incidence matrix `C_n` satisfies:
- `XOR(C_n) = 2n` (both unrestricted and with zero-fanout outputs),
- `XOR_{in-place}(C_n) = 3n - 3`,
- `XOR(C_n) < XOR_{in-place}(C_n)` with exact additive gap `n - 3 ≥ 1`, and
- exact multiplicative ratio `XOR_{in-place}(C_n) / XOR(C_n) = 3/2 - 3/(2n)`. -/
theorem theorem4_explicit_separation (n : ℕ) (hn : 4 ≤ n) :
    xorComplexity (cycleMatrix n (by omega)) = 2 * n ∧
    xorComplexityZeroFanout (cycleMatrix n (by omega)) = 2 * n ∧
    inPlaceXorComplexity (cycleMatrix n (by omega)) = 3 * n - 3 ∧
    xorComplexity (cycleMatrix n (by omega)) < inPlaceXorComplexity (cycleMatrix n (by omega)) ∧
    inPlaceXorComplexity (cycleMatrix n (by omega)) - xorComplexity (cycleMatrix n (by omega)) = n - 3 ∧
    (inPlaceXorComplexity (cycleMatrix n (by omega)) : ℝ) /
      (xorComplexity (cycleMatrix n (by omega)) : ℝ) = (3 : ℝ) / 2 - 3 / (2 * (n : ℝ)) := by
  obtain ⟨hxor, hxor_zfo⟩ := lemma2_general_xor_complexity n (by omega)
  have hinp := theorem3_inplace_xor_complexity n (by omega)
  refine ⟨hxor, hxor_zfo, hinp, by omega, by omega, ?_⟩
  rw [hinp, hxor]
  have hn_pos : (0 : ℝ) < (n : ℝ) := by exact_mod_cast (by omega : 0 < n)
  have hsub : ((3 * n - 3 : ℕ) : ℝ) = 3 * (n : ℝ) - 3 := by
    have h3 : 3 ≤ 3 * n := by omega
    rw [Nat.cast_sub h3]
    push_cast
    ring
  rw [hsub]
  push_cast
  field_simp

/-- **Affirmative Resolution of Jukna–Sergeev (2013) §7 Problem 7.15 Follow-Up (p. 111):**
1. Matrices `A` over `ZMod 2` with `XOR_{in-place}(A) > XOR(A)` exist.
2. In fact, the additive separation `XOR_{in-place}(A) - XOR(A)` is unbounded. -/
theorem affirmative_jukna_sergeev_followup :
    (∃ (n : ℕ) (A : Matrix (Fin n) (Fin n) (ZMod 2)),
      xorComplexity A < inPlaceXorComplexity A) ∧
    (∀ M : ℕ, ∃ (n : ℕ) (A : Matrix (Fin n) (Fin n) (ZMod 2)),
      xorComplexity A + M ≤ inPlaceXorComplexity A) := by
  constructor
  · obtain ⟨_, _, _, hlt, _, _⟩ := theorem4_explicit_separation 4 le_rfl
    exact ⟨4, cycleMatrix 4 (by decide), hlt⟩
  · intro M
    let n := max 4 (M + 3)
    obtain ⟨hxor, _, hinp, _, _, _⟩ := theorem4_explicit_separation n (le_max_left 4 (M + 3))
    refine ⟨n, cycleMatrix n (by omega), ?_⟩
    rw [hxor, hinp]
    have : M + 3 ≤ n := le_max_right 4 (M + 3)
    omega

end

#print axioms lemma1_cycle_properties
#print axioms lemma2_general_xor_complexity
#print axioms theorem3_inplace_xor_complexity
#print axioms theorem4_explicit_separation
#print axioms affirmative_jukna_sergeev_followup

end OpenMath.Jukna2013InPlaceXorGap
