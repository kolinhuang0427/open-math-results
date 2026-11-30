import Mathlib.Data.Matrix.Basic
import Mathlib.Data.Nat.Fib.Basic
import Mathlib.Data.Nat.Factorial.Basic
import Mathlib.Data.Nat.Log
import Mathlib.Data.Fintype.Perm
import Mathlib.Data.Fintype.Option
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic

/-!
# `#P`-Completeness of the 0/1 Partial Permanent Under Many-One Reductions

This module formalizes the complete proof in
`targets/briquel-0902.2300-partial-permanent-many-one/PROOF.md`, resolving the open problem
posed by Irénée Briquel and Pascal Koiran, *"A Dichotomy Theorem for Polynomial Evaluation"*,
`arXiv:0902.2300v2` (*MFCS 2009*, LNCS Vol. 5734, pp. 187–198, Section 1, lines 230–233):

> Whether the 0/1 partial permanent $\mathrm{per}^*(B)$ on square $\{0, 1\}$-matrices $B$ is
> $\sharp\mathsf{P}$-complete under polynomial-time many-one reductions (`Definition def:manyone`).

## Main Results

1. **Exact `#P` Witness Bijection (`partialPerm_eq_card_matchingSubmatrix`):**
   For every $0/1$ matrix $B \in \{0, 1\}^{N \times N}$, $\mathrm{per}^*(B)$ equals the number of
   $\{0, 1\}$-submatrices $E \le B$ with every row sum and column sum at most $1$.
2. **Fibonacci Path Matching Counts (`card_pathMatching`, `card_chainMatchClosed_and_open`):**
   The path $P_r$ on $r$ vertices has exactly $F_{r+1}$ matchings; the bipartite attachment gadgets
   of length $2s$ contribute $F_{2s+1}$ matchings when the anchor is covered and $F_{2s+2}$
   matchings when the anchor is uncovered.
3. **Exact Matching Decomposition (`partialPerm_sigmaMatrix_eq`, Eq. (1)):**
   For every $n \ge 1$ and $A \in \{0, 1\}^{n \times n}$, attaching a private path $P_{2n^2}$ to
   each left vertex yields a square $\{0, 1\}$-matrix $\sigma(A) = B_H$ of size $N = n(n^2 + 1)$
   satisfying
   $$\mathrm{per}^*(\sigma(A)) = \sum_{k=0}^n m_k(A)\, F_{2n^2+1}^k \, F_{2n^2+2}^{n-k}.$$
4. **Interval Separation & Cassini Modular Inversion
   (`partialPerm_sigmaMatrix_bounds`, `U_bound_lt_L_bound_succ`, `cassini_odd_even`,
   `per_eq_cassini_decode`):**
   For all $n \ge 1$, $L_n := F_{2n^2+2}^n \le \mathrm{per}^*(\sigma(A)) \le (n+1)^n F_{2n^2+2}^n =: U_n$,
   $U_n < L_{n+1}$, $F_{2n^2+1}^2 \equiv 1 \pmod{F_{2n^2+2}}$, and
   $\mathrm{per}(A) = (\mathrm{per}^*(\sigma(A)) \cdot F_{2n^2+1}^n) \bmod F_{2n^2+2}$.
5. **Single-Argument Many-One Reduction (`briquel_koiran_many_one_reduction`,
   `reduction_complexity_bounds`):**
   With explicit computable functions $\sigma$ and $\tau : \mathbb{N} \to \mathbb{N}$, for EVERY
   $n \in \mathbb{N}$ (both $n = 0$ and $n \ge 1$) and EVERY $A \in \{0, 1\}^{n \times n}$,
   $\sigma(A)$ is a $\{0, 1\}$-matrix of size $n^3 + n$ (or $1$ for $n = 0$),
   $\tau(\mathrm{per}^*(\sigma(A))) = \mathrm{per}(A)$, and for $n \ge 1$ the recovery loop in
   $\tau(Y)$ executes at most $n \le (\lfloor \log_2 Y \rfloor)^{1/3}$ iterations on integers of
   size bounded by $\mathrm{poly}(Y)$.
-/

namespace OpenMath.Briquel2009PartialPermanent

open scoped BigOperators

/-! ## Section 1: 0/1 Permanent, 0/1 Partial Permanent, and `#P` Witness Bijection -/

/-- A natural-valued square matrix is a `0/1` matrix if every entry is `0` or `1`. -/
def IsZeroOne {N : ℕ} (B : Matrix (Fin N) (Fin N) ℕ) : Prop :=
  ∀ i j : Fin N, B i j = 0 ∨ B i j = 1

/-- The permanent of an `n × n` matrix over `ℕ`:
`per(A) = ∑_{π ∈ S_n} ∏_{i=1}^n A_{i, π(i)}`. -/
def per {n : ℕ} (A : Matrix (Fin n) (Fin n) ℕ) : ℕ :=
  ∑ π : Equiv.Perm (Fin n), ∏ i : Fin n, A i (π i)

/-- A partial map `π : α → Option β` is injective on its domain if `π i₁ = some j` and
`π i₂ = some j` imply `i₁ = i₂`. -/
def IsPartialInj {α β : Type*} (π : α → Option β) : Prop :=
  ∀ i₁ i₂ j, π i₁ = some j → π i₂ = some j → i₁ = i₂

instance instDecidableIsPartialInj {α β : Type*} [Fintype α] [Fintype β]
    [DecidableEq α] [DecidableEq β] (π : α → Option β) :
    Decidable (IsPartialInj π) := by
  unfold IsPartialInj
  infer_instance

/-- The type of injective partial maps from `α` to `β`. -/
abbrev PartialInj (α β : Type*) := { π : α → Option β // IsPartialInj π }

/-- The partial permanent of a square matrix `B : Matrix (Fin N) (Fin N) ℕ`, defined as the sum
over all injective partial maps `π` from `Fin N` to `Fin N` of `∏_{i ∈ dom(π)} B_{i, π(i)}`. -/
def partialPerm {N : ℕ} (B : Matrix (Fin N) (Fin N) ℕ) : ℕ :=
  ∑ π : PartialInj (Fin N) (Fin N),
    ∏ i : Fin N, match π.1 i with
      | none => 1
      | some j => B i j

/-- Equivalent form restricting the inner product to `dom(π) = {i | (π i).isSome}`, matching
`TARGET.md` verbatim. -/
theorem partialPerm_eq_dom_prod {N : ℕ} (B : Matrix (Fin N) (Fin N) ℕ) :
    partialPerm B =
      ∑ π : PartialInj (Fin N) (Fin N),
        ∏ i ∈ Finset.univ.filter (fun i : Fin N => (π.1 i).isSome),
          match π.1 i with
          | none => 1
          | some j => B i j := by
  unfold partialPerm
  refine Finset.sum_congr rfl fun π _ => ?_
  symm
  refine Finset.prod_subset (Finset.filter_subset _ _) fun i _ hi => ?_
  have hnone : π.1 i = none := by
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, Option.isSome_iff_ne_none] at hi
    exact Classical.not_not.mp hi
  simp [hnone]

/-- Injective partial maps whose selected entries all equal `1` in `B`. -/
abbrev ValidPartialInj {α β : Type*} (B : α → β → ℕ) :=
  { π : PartialInj α β // ∀ i j, π.1 i = some j → B i j = 1 }

/-- A `0/1` matrix `E` is a matching submatrix of `B` if `E ≤ B` entrywise and every row sum and
every column sum of `E` is at most `1` (`PROOF.md`, §1). -/
def IsMatchingSubmatrix {N : ℕ} (B E : Matrix (Fin N) (Fin N) ℕ) : Prop :=
  IsZeroOne E ∧
  (∀ i j : Fin N, E i j ≤ B i j) ∧
  (∀ i : Fin N, ∑ j : Fin N, E i j ≤ 1) ∧
  (∀ j : Fin N, ∑ i : Fin N, E i j ≤ 1)

/-- Convert a Boolean matrix to a `0/1` matrix over `ℕ`. -/
def boolToNatMatrix {N : ℕ} (E : Fin N → Fin N → Bool) : Matrix (Fin N) (Fin N) ℕ :=
  fun i j => if E i j then 1 else 0

/-- Domain cardinality (number of matched left vertices) of a partial injection. -/
def domCard {n : ℕ} (π : PartialInj (Fin n) (Fin n)) : ℕ :=
  (Finset.univ.filter (fun i : Fin n => (π.1 i).isSome)).card

lemma domCard_le {n : ℕ} (π : PartialInj (Fin n) (Fin n)) : domCard π ≤ n := by
  unfold domCard
  calc
    (Finset.univ.filter (fun i : Fin n => (π.1 i).isSome)).card
      ≤ (Finset.univ : Finset (Fin n)).card := Finset.card_filter_le _ _
    _ = n := by simp

section MatchingCounts
open scoped Classical

/-- For any `0/1` matrix `B`, the product along a partial injection `π` is `1` if every selected
entry equals `1`, and `0` otherwise. -/
lemma prod_partialInj_eq_ite {N : ℕ} {B : Matrix (Fin N) (Fin N) ℕ} (hB : IsZeroOne B)
    (π : PartialInj (Fin N) (Fin N)) :
    (∏ i : Fin N, match π.1 i with | none => 1 | some j => B i j) =
      if ∀ i j, π.1 i = some j → B i j = 1 then 1 else 0 := by
  by_cases h : ∀ i j, π.1 i = some j → B i j = 1
  · rw [ite_eq_left_iff.mpr (fun hn => (hn h).elim)]
    refine Finset.prod_eq_one fun i _ => ?_
    cases hπ : π.1 i with
    | none => rfl
    | some j => exact h i j hπ
  · rw [ite_eq_right_iff.mpr (fun hy => (h hy).elim)]
    push Not at h
    rcases h with ⟨i, j, hπ, hne⟩
    have hzero : B i j = 0 := by
      rcases hB i j with h0 | h1
      · exact h0
      · exact (hne h1).elim
    refine Finset.prod_eq_zero (Finset.mem_univ i) ?_
    simp [hπ, hzero]

/-- For a `0/1` matrix `B`, `partialPerm B` equals the number of valid injective partial maps. -/
theorem partialPerm_eq_card_valid {N : ℕ} {B : Matrix (Fin N) (Fin N) ℕ} (hB : IsZeroOne B) :
    partialPerm B = Fintype.card (ValidPartialInj B) := by
  unfold partialPerm
  calc
    (∑ π : PartialInj (Fin N) (Fin N),
      ∏ i : Fin N, match π.1 i with | none => 1 | some j => B i j)
    _ = ∑ π : PartialInj (Fin N) (Fin N),
          if ∀ i j, π.1 i = some j → B i j = 1 then 1 else 0 := by
        refine Finset.sum_congr rfl fun π _ => prod_partialInj_eq_ite hB π
    _ = (Finset.univ.filter (fun π : PartialInj (Fin N) (Fin N) =>
          ∀ i j, π.1 i = some j → B i j = 1)).card := by
        simp [Finset.sum_boole]
    _ = Fintype.card (ValidPartialInj B) := by
        rw [← Fintype.card_subtype]

/-- Helper: if a `0/1`-valued function has sum `≤ 1`, at most one index maps to `true`. -/
private lemma eq_of_bool_sum_le_one {N : ℕ} {f : Fin N → Bool}
    (hsum : (∑ x : Fin N, if f x then (1 : ℕ) else 0) ≤ 1)
    {x₁ x₂ : Fin N} (h₁ : f x₁ = true) (h₂ : f x₂ = true) :
    x₁ = x₂ := by
  by_contra hne
  have hle : (if f x₁ then (1 : ℕ) else 0) + (if f x₂ then 1 else 0) ≤
      ∑ x : Fin N, if f x then (1 : ℕ) else 0 := by
    have hsub : ({x₁, x₂} : Finset (Fin N)) ⊆ Finset.univ := Finset.subset_univ _
    have h := Finset.sum_le_sum_of_subset (f := fun x => if f x then (1 : ℕ) else 0) hsub
    rw [Finset.sum_pair hne] at h
    exact h
  simp only [h₁, h₂, ↓reduceIte] at hle
  omega

/-- Exact bijection between valid injective partial maps and matching `0/1` submatrices of `B`. -/
noncomputable def validPartialInjEquivMatchingSubmatrix {N : ℕ}
    {B : Matrix (Fin N) (Fin N) ℕ} (hB : IsZeroOne B) :
    ValidPartialInj B ≃
      { E : Fin N → Fin N → Bool // IsMatchingSubmatrix B (boolToNatMatrix E) } where
  toFun π :=
    ⟨fun i j => decide (π.1.1 i = some j), by
      refine ⟨?_, ?_, ?_, ?_⟩
      · intro i j
        unfold boolToNatMatrix
        by_cases h : π.1.1 i = some j <;> simp [h]
      · intro i j
        unfold boolToNatMatrix
        by_cases h : π.1.1 i = some j
        · simp [h, π.2 i j h]
        · simp [h]
      · intro i
        unfold boolToNatMatrix
        cases hπ : π.1.1 i with
        | none =>
          simp [hπ]
        | some j₀ =>
          have hsum : (∑ j : Fin N, if decide (π.1.1 i = some j) then (1 : ℕ) else 0) = 1 := by
            rw [Finset.sum_eq_single j₀]
            · simp [hπ]
            · intro j _ hne
              have : j₀ ≠ j := Ne.symm hne
              simp [hπ, this]
            · intro hmem
              exact (hmem (Finset.mem_univ j₀)).elim
          exact hsum.le
      · intro j
        unfold boolToNatMatrix
        by_cases hex : ∃ i : Fin N, π.1.1 i = some j
        · rcases hex with ⟨i₀, hi₀⟩
          have hsum : (∑ i : Fin N, if decide (π.1.1 i = some j) then (1 : ℕ) else 0) = 1 := by
            rw [Finset.sum_eq_single i₀]
            · simp [hi₀]
            · intro i _ hne
              have hne' : π.1.1 i ≠ some j := fun h => hne (π.1.2 i i₀ j h hi₀)
              simp [hne']
            · intro hmem
              exact (hmem (Finset.mem_univ i₀)).elim
          exact hsum.le
        · push Not at hex
          have hsum : (∑ i : Fin N, if decide (π.1.1 i = some j) then (1 : ℕ) else 0) = 0 := by
            refine Finset.sum_eq_zero fun i _ => ?_
            simp [hex i]
          exact hsum.le.trans (Nat.zero_le 1)⟩
  invFun E :=
    ⟨⟨fun i =>
        if h : ∃ j : Fin N, E.1 i j = true then some (Classical.choose h) else none,
      by
        intro i₁ i₂ j h₁ h₂
        dsimp only at h₁ h₂
        have he₁ : E.1 i₁ j = true := by
          split_ifs at h₁ with hex₁
          · injection h₁ with hEq
            rw [← hEq]
            exact Classical.choose_spec hex₁
        have he₂ : E.1 i₂ j = true := by
          split_ifs at h₂ with hex₂
          · injection h₂ with hEq
            rw [← hEq]
            exact Classical.choose_spec hex₂
        exact eq_of_bool_sum_le_one (f := fun i => E.1 i j) (E.2.2.2.2 j) he₁ he₂⟩,
      by
        intro i j hij
        dsimp only at hij
        have he : E.1 i j = true := by
          split_ifs at hij with hex
          · injection hij with hEq
            rw [← hEq]
            exact Classical.choose_spec hex
        have hle := E.2.2.1 i j
        unfold boolToNatMatrix at hle
        simp [he] at hle
        rcases hB i j with h0 | h1
        · omega
        · exact h1⟩
  left_inv π := by
    apply Subtype.ext
    apply Subtype.ext
    funext i
    dsimp only
    by_cases hex : ∃ j : Fin N, decide (π.1.1 i = some j) = true
    · simp only [hex, ↓reduceDIte]
      have hspec := Classical.choose_spec hex
      simp only [decide_eq_true_eq] at hspec
      convert hspec.symm
      simp
    · simp only [hex, ↓reduceDIte]
      cases hπ : π.1.1 i with
      | none => rfl
      | some j₀ => exact (hex ⟨j₀, by simp [hπ]⟩).elim
  right_inv E := by
    apply Subtype.ext
    funext i j
    dsimp only
    by_cases hij : E.1 i j = true
    · have hex : ∃ j' : Fin N, E.1 i j' = true := ⟨j, hij⟩
      have hch : Classical.choose hex = j :=
        eq_of_bool_sum_le_one (f := fun j' => E.1 i j') (E.2.2.2.1 i)
          (Classical.choose_spec hex) hij
      simp [hex, hch, hij]
    · have hfalse : E.1 i j = false := Bool.eq_false_iff.mpr hij
      rw [hfalse]
      simp only [decide_eq_false_iff_not]
      intro hsome
      split_ifs at hsome with hex
      injection hsome with hEq
      have hspec := Classical.choose_spec hex
      rw [hEq] at hspec
      exact hij hspec

/-- **`#P` Membership Characterization (`PROOF.md`, §1):**
For every `0/1` matrix `B`, `partialPerm B` equals the number of `0/1`-submatrices `E ≤ B` whose
row sums and column sums are all at most `1`. -/
theorem partialPerm_eq_card_matchingSubmatrix {N : ℕ} {B : Matrix (Fin N) (Fin N) ℕ}
    (hB : IsZeroOne B) :
    partialPerm B =
      Fintype.card { E : Fin N → Fin N → Bool // IsMatchingSubmatrix B (boolToNatMatrix E) } := by
  rw [partialPerm_eq_card_valid hB]
  exact Fintype.card_congr (validPartialInjEquivMatchingSubmatrix hB)

/-- Number of `k`-edge matchings `m_k(G)` in the bipartite graph with biadjacency matrix `A`. -/
noncomputable def matchingCount {n : ℕ} (A : Matrix (Fin n) (Fin n) ℕ) (k : ℕ) : ℕ :=
  Fintype.card { π : ValidPartialInj A // domCard π.1 = k }

/-- Every graph has exactly one `0`-edge matching (`m_0(G) = 1`). -/
theorem matchingCount_zero {n : ℕ} (A : Matrix (Fin n) (Fin n) ℕ) :
    matchingCount A 0 = 1 := by
  unfold matchingCount
  refine Fintype.card_eq_one_iff.mpr ?_
  refine ⟨⟨⟨⟨fun _ => none, fun _ _ _ h => by cases h⟩, fun _ _ h => by cases h⟩, by
    simp [domCard]⟩, ?_⟩
  rintro ⟨⟨⟨f, hf⟩, hval⟩, hcard⟩
  apply Subtype.ext
  apply Subtype.ext
  apply Subtype.ext
  funext i
  have hempty : Finset.univ.filter (fun x : Fin n => (f x).isSome) = ∅ :=
    Finset.card_eq_zero.mp hcard
  have hnotmem : i ∉ Finset.univ.filter (fun x : Fin n => (f x).isSome) := by
    rw [hempty]
    simp
  simp only [Finset.mem_filter, Finset.mem_univ, true_and, Option.isSome_iff_ne_none] at hnotmem
  exact Classical.not_not.mp hnotmem

/-- For a `0/1` matrix `A`, `per A` counts permutations whose selected entries are all `1`. -/
lemma per_eq_card_valid_perm {n : ℕ} {A : Matrix (Fin n) (Fin n) ℕ} (hA : IsZeroOne A) :
    per A = Fintype.card { σ : Equiv.Perm (Fin n) // ∀ i : Fin n, A i (σ i) = 1 } := by
  unfold per
  have hterm : ∀ σ : Equiv.Perm (Fin n),
      (∏ i : Fin n, A i (σ i)) = if ∀ i : Fin n, A i (σ i) = 1 then 1 else 0 := by
    intro σ
    by_cases h : ∀ i : Fin n, A i (σ i) = 1
    · rw [ite_eq_left_iff.mpr (fun hn => (hn h).elim)]
      exact Finset.prod_eq_one fun i _ => h i
    · rw [ite_eq_right_iff.mpr (fun hy => (h hy).elim)]
      push Not at h
      rcases h with ⟨i, hi⟩
      have h0 : A i (σ i) = 0 := by
        rcases hA i (σ i) with h0 | h1
        · exact h0
        · exact (hi h1).elim
      exact Finset.prod_eq_zero (Finset.mem_univ i) h0
  calc
    (∑ σ : Equiv.Perm (Fin n), ∏ i : Fin n, A i (σ i))
    _ = ∑ σ : Equiv.Perm (Fin n), if ∀ i : Fin n, A i (σ i) = 1 then 1 else 0 :=
        Finset.sum_congr rfl fun σ _ => hterm σ
    _ = (Finset.univ.filter (fun σ : Equiv.Perm (Fin n) => ∀ i : Fin n, A i (σ i) = 1)).card := by
        simp [Finset.sum_boole]
    _ = Fintype.card { σ : Equiv.Perm (Fin n) // ∀ i : Fin n, A i (σ i) = 1 } := by
        rw [← Fintype.card_subtype]

/-- Perfect matchings biject with valid permutations: `m_n(G) = per(A)`. -/
theorem matchingCount_full {n : ℕ} {A : Matrix (Fin n) (Fin n) ℕ} (hA : IsZeroOne A) :
    matchingCount A n = per A := by
  rw [per_eq_card_valid_perm hA]
  unfold matchingCount
  refine Fintype.card_congr ?_
  refine
    { toFun := fun ⟨π, hcard⟩ =>
        have hall : ∀ i : Fin n, (π.1.1 i).isSome := by
          have hEq : Finset.univ.filter (fun i : Fin n => (π.1.1 i).isSome) = Finset.univ :=
            Finset.eq_of_subset_of_card_le (Finset.filter_subset _ _)
              (by simp [domCard] at hcard; simp [hcard])
          intro i
          have hmem : i ∈ Finset.univ.filter (fun i : Fin n => (π.1.1 i).isSome) := by
            rw [hEq]
            exact Finset.mem_univ i
          exact (Finset.mem_filter.mp hmem).2
        let f : Fin n → Fin n := fun i => (π.1.1 i).get (hall i)
        have hsome : ∀ i, π.1.1 i = some (f i) := fun i => (Option.some_get (hall i)).symm
        have hinj : Function.Injective f := fun i₁ i₂ h =>
          π.1.2 i₁ i₂ (f i₁) (hsome i₁) (by rw [h]; exact hsome i₂)
        ⟨Equiv.ofBijective f (Finite.injective_iff_bijective.mp hinj), fun i =>
          π.2 i (f i) (hsome i)⟩
      invFun := fun ⟨σ, hσ⟩ =>
        ⟨⟨⟨fun i => some (σ i), fun i₁ i₂ j h₁ h₂ => by
            injection h₁ with h₁'
            injection h₂ with h₂'
            exact σ.injective (h₁'.trans h₂'.symm)⟩,
          fun i j h => by
            injection h with h'
            rw [← h']
            exact hσ i⟩,
         by simp [domCard]⟩
      left_inv := fun ⟨π, hcard⟩ => by
        apply Subtype.ext
        apply Subtype.ext
        apply Subtype.ext
        funext i
        exact Option.some_get _
      right_inv := fun ⟨σ, hσ⟩ => by
        apply Subtype.ext
        ext i
        rfl }

/-- For `n = 0`, the empty matrix has `per(∅) = 1`. -/
theorem per_zero (A : Matrix (Fin 0) (Fin 0) ℕ) : per A = 1 := by
  simp [per]

/-- Every `0/1` matrix satisfies `per(A) ≤ n!`. -/
theorem per_le_factorial {n : ℕ} {A : Matrix (Fin n) (Fin n) ℕ} (hA : IsZeroOne A) :
    per A ≤ n.factorial := by
  rw [per_eq_card_valid_perm hA]
  calc
    Fintype.card { σ : Equiv.Perm (Fin n) // ∀ i : Fin n, A i (σ i) = 1 }
      ≤ Fintype.card (Equiv.Perm (Fin n)) := Fintype.card_subtype_le _
    _ = n.factorial := by rw [Fintype.card_perm, Fintype.card_fin]

/-- Total number of matchings in `G` is at most `(n + 1)^n`. -/
theorem sum_matchingCount_le {n : ℕ} (A : Matrix (Fin n) (Fin n) ℕ) :
    ∑ k ∈ Finset.range (n + 1), matchingCount A k ≤ (n + 1) ^ n := by
  have hsum : ∑ k ∈ Finset.range (n + 1), matchingCount A k = Fintype.card (ValidPartialInj A) := by
    have hfib := Finset.card_eq_sum_card_fiberwise
      (s := (Finset.univ : Finset (ValidPartialInj A)))
      (t := Finset.range (n + 1))
      (f := fun π : ValidPartialInj A => domCard π.1)
      (fun π _ => Finset.mem_range.mpr (Nat.lt_succ_of_le (domCard_le π.1)))
    rw [Finset.card_univ] at hfib
    rw [hfib]
    refine Finset.sum_congr rfl fun k _ => ?_
    unfold matchingCount
    rw [Fintype.card_subtype]
  rw [hsum]
  calc
    Fintype.card (ValidPartialInj A)
      ≤ Fintype.card (PartialInj (Fin n) (Fin n)) := Fintype.card_subtype_le _
    _ ≤ Fintype.card (Fin n → Option (Fin n)) := Fintype.card_subtype_le _
    _ = (n + 1) ^ n := by simp [Fintype.card_option]

/-! ## Section 2: Path Matchings and Bipartite Chain Gadgets -/

/-- A matching in the simple path `P_r` on `r` vertices, encoded as a subset of its `r - 1` edges
containing no two consecutive edges (`PROOF.md`, §2). -/
abbrev PathMatching (r : ℕ) :=
  { e : Fin (r - 1) → Bool //
    ∀ (a : Fin (r - 1)) (ha : a.val + 1 < r - 1), ¬ (e a = true ∧ e ⟨a.val + 1, ha⟩ = true) }

/-- Recurrence bijection `PathMatching (m + 3) ≃ PathMatching (m + 2) ⊕ PathMatching (m + 1)`. -/
private def pathMatchingSucc3Equiv (m : ℕ) :
    PathMatching (m + 3) ≃ PathMatching (m + 2) ⊕ PathMatching (m + 1) where
  toFun e :=
    if h0 : e.1 ⟨0, by omega⟩ = false then
      Sum.inl ⟨fun a => e.1 ⟨a.val + 1, by have := a.isLt; omega⟩, fun a ha => by
        exact e.2 ⟨a.val + 1, by have := a.isLt; omega⟩ (by dsimp; omega)⟩
    else
      Sum.inr ⟨fun a => e.1 ⟨a.val + 2, by have := a.isLt; omega⟩, fun a ha => by
        exact e.2 ⟨a.val + 2, by have := a.isLt; omega⟩ (by dsimp; omega)⟩
  invFun
    | Sum.inl e₁ =>
      ⟨fun a => if h : a.val = 0 then false else e₁.1 ⟨a.val - 1, by have := a.isLt; omega⟩, by
        intro a ha
        by_cases h0 : a.val = 0
        · simp [h0]
        · have h1 : a.val + 1 ≠ 0 := by omega
          simp only [h0, h1, ↓reduceDIte]
          have hsub : a.val + 1 - 1 = a.val - 1 + 1 := by omega
          simpa [hsub] using e₁.2 ⟨a.val - 1, by have := a.isLt; omega⟩ (by dsimp; omega)⟩
    | Sum.inr e₂ =>
      ⟨fun a =>
          if h0 : a.val = 0 then true
          else if h1 : a.val = 1 then false
          else e₂.1 ⟨a.val - 2, by have := a.isLt; omega⟩,
       by
        intro a ha
        by_cases h0 : a.val = 0
        · simp [h0]
        · by_cases h1 : a.val = 1
          · simp [h1]
          · have h20 : a.val + 1 ≠ 0 := by omega
            have h21 : a.val + 1 ≠ 1 := by omega
            simp only [h0, h1, h20, h21, ↓reduceDIte]
            have hsub : a.val + 1 - 2 = a.val - 2 + 1 := by omega
            simpa [hsub] using e₂.2 ⟨a.val - 2, by have := a.isLt; omega⟩ (by dsimp; omega)⟩
  left_inv e := by
    apply Subtype.ext
    funext a
    by_cases h0 : e.1 ⟨0, by omega⟩ = false
    · simp only [h0, ↓reduceDIte]
      by_cases ha : a.val = 0
      · simp only [ha, ↓reduceDIte]
        have ha0 : a = ⟨0, by omega⟩ := Fin.ext ha
        rw [ha0, h0]
      · simp only [ha, ↓reduceDIte]
        have hidx : (⟨a.val - 1 + 1, by have := a.isLt; omega⟩ : Fin (m + 3 - 1)) = a :=
          Fin.ext (by dsimp; omega)
        rw [hidx]
    · have ht : e.1 ⟨0, by omega⟩ = true := Bool.eq_true_of_not_eq_false h0
      dsimp only
      simp only [ht, Bool.true_eq_false, ↓reduceDIte]
      by_cases ha0 : a.val = 0
      · simp only [ha0, ↓reduceDIte]
        have : a = ⟨0, by omega⟩ := Fin.ext ha0
        rw [this, ht]
      · by_cases ha1 : a.val = 1
        · have hno := e.2 ⟨0, by omega⟩ (by dsimp; omega)
          have h1f : e.1 ⟨1, by omega⟩ = false := by
            cases hval : e.1 ⟨1, by omega⟩
            · rfl
            · exact (hno ⟨ht, hval⟩).elim
          have : a = ⟨1, by omega⟩ := Fin.ext ha1
          rw [this, h1f]
          simp
        · simp only [ha0, ha1, ↓reduceDIte]
          have hidx : (⟨a.val - 2 + 2, by have := a.isLt; omega⟩ : Fin (m + 3 - 1)) = a :=
            Fin.ext (by dsimp; omega)
          rw [hidx]
  right_inv s := by
    cases s with
    | inl e₁ =>
      dsimp only
      simp only [↓reduceDIte]
      refine congrArg Sum.inl (Subtype.ext (funext fun a => ?_))
      simp
    | inr e₂ =>
      dsimp only
      simp only [↓reduceDIte, Bool.true_eq_false]
      refine congrArg Sum.inr (Subtype.ext (funext fun a => ?_))
      have hne1 : a.val + 2 ≠ 1 := by omega
      simp [hne1]

/-- **Path Matching Count (`PROOF.md`, §2):**
The number of matchings (of all sizes, including empty) in the simple path `P_r` on `r` vertices
equals the Fibonacci number `F_{r+1}`. -/
theorem card_pathMatching (r : ℕ) : Fintype.card (PathMatching r) = Nat.fib (r + 1) := by
  induction r using Nat.strongRecOn with
  | ind r ih =>
    match r with
    | 0 =>
      have : Fintype.card (PathMatching 0) = 1 := by
        refine Fintype.card_eq_one_iff.mpr ⟨⟨fun a => Fin.elim0 a, fun a => Fin.elim0 a⟩, ?_⟩
        intro e
        apply Subtype.ext
        funext a
        exact Fin.elim0 a
      simpa using this
    | 1 =>
      have : Fintype.card (PathMatching 1) = 1 := by
        refine Fintype.card_eq_one_iff.mpr ⟨⟨fun a => Fin.elim0 a, fun a => Fin.elim0 a⟩, ?_⟩
        intro e
        apply Subtype.ext
        funext a
        exact Fin.elim0 a
      simpa using this
    | 2 =>
      have e2 : PathMatching 2 ≃ Bool :=
        { toFun := fun e => e.1 ⟨0, by omega⟩
          invFun := fun b => ⟨fun _ => b, fun a ha => by omega⟩
          left_inv := fun e => by
            apply Subtype.ext
            funext a
            have ha : a = ⟨0, by omega⟩ := Fin.ext (by omega)
            rw [ha]
          right_inv := fun _ => rfl }
      rw [Fintype.card_congr e2]
      decide
    | m + 3 =>
      rw [Fintype.card_congr (pathMatchingSucc3Equiv m), Fintype.card_sum]
      rw [ih (m + 2) (by omega), ih (m + 1) (by omega)]
      have hfib : Nat.fib (m + 3 + 1) = Nat.fib (m + 1 + 1) + Nat.fib (m + 2 + 1) := by
        have h1 : m + 3 + 1 = (m + 2) + 2 := by omega
        have h2 : m + 1 + 1 = m + 2 := by omega
        have h3 : m + 2 + 1 = (m + 2) + 1 := by omega
        rw [h1, h2, h3, Nat.fib_add_two]
      omega

/-- Bipartite matching of the private even path `P_{2s}` when its anchor `u_i` is covered:
left vertices `a ∈ Fin s` represent `w_{i, 2a+2}`, right vertices `b ∈ Fin s` represent
`w_{i, 2b+1}`, with edges `(a, a)` and `(a, a + 1)`. -/
abbrev ChainMatchClosed (s : ℕ) :=
  { π : PartialInj (Fin s) (Fin s) //
    ∀ (a b : Fin s), π.1 a = some b → b.val = a.val ∨ b.val = a.val + 1 }

/-- Bipartite matching of the private path `u_i - P_{2s}` (`P_{2s+1}`) when its anchor `u_i` is
uncovered: left vertices are `Option (Fin s)` (`none` for `u_i`, `some a` for `w_{i, 2a+2}`),
right vertices are `Fin s` (`w_{i, 2b+1}`), with edges `(none, 0)` and `(some a, a)`, `(some a, a + 1)`. -/
abbrev ChainMatchOpen (s : ℕ) :=
  { π : PartialInj (Option (Fin s)) (Fin s) //
    (∀ b : Fin s, π.1 none = some b → b.val = 0) ∧
    (∀ (a b : Fin s), π.1 (some a) = some b → b.val = a.val ∨ b.val = a.val + 1) }

/-- Un-shift a nonzero `Fin (s + 1)` to `Fin s`, sending `0` to `none`. -/
private def unsuccOpt {s : ℕ} : Option (Fin (s + 1)) → Option (Fin s)
  | none => none
  | some b => Fin.cases none some b

private lemma unsuccOpt_eq_some_iff {s : ℕ} {o : Option (Fin (s + 1))} {b : Fin s} :
    unsuccOpt o = some b ↔ o = some b.succ := by
  cases o with
  | none => simp [unsuccOpt]
  | some x =>
    induction x using Fin.cases with
    | zero =>
      simp [unsuccOpt, (Fin.succ_ne_zero b).symm]
    | succ y =>
      simp [unsuccOpt]

private lemma unsuccOpt_map_succ {s : ℕ} (o : Option (Fin s)) :
    unsuccOpt (o.map Fin.succ) = o := by
  cases o <;> simp [unsuccOpt]

private lemma map_succ_unsuccOpt {s : ℕ} {o : Option (Fin (s + 1))} (h0 : o ≠ some 0) :
    (unsuccOpt o).map Fin.succ = o := by
  cases o with
  | none => rfl
  | some x =>
    induction x using Fin.cases with
    | zero => exact (h0 rfl).elim
    | succ y => simp [unsuccOpt]

/-- Decomposition `ChainMatchClosed (s + 1) ≃ ChainMatchClosed s ⊕ ChainMatchOpen s`, splitting on
whether the first edge `(0, 0)` is used. -/
private def chainMatchClosedSuccEquiv (s : ℕ) :
    ChainMatchClosed (s + 1) ≃ ChainMatchClosed s ⊕ ChainMatchOpen s where
  toFun π :=
    if h0 : π.1.1 0 = some 0 then
      Sum.inl
        ⟨⟨fun k => unsuccOpt (π.1.1 k.succ),
          fun k₁ k₂ b h₁ h₂ => by
            rw [unsuccOpt_eq_some_iff] at h₁ h₂
            exact Fin.succ_injective _ (π.1.2 k₁.succ k₂.succ b.succ h₁ h₂)⟩,
          fun k b h => by
            rw [unsuccOpt_eq_some_iff] at h
            have hleg := π.2 k.succ b.succ h
            simp only [Fin.val_succ] at hleg
            omega⟩
    else
      Sum.inr
        ⟨⟨fun o => match o with
            | none => unsuccOpt (π.1.1 0)
            | some k => unsuccOpt (π.1.1 k.succ),
          fun o₁ o₂ b h₁ h₂ => by
            cases o₁ <;> cases o₂
            · rfl
            · rw [unsuccOpt_eq_some_iff] at h₁ h₂
              have hEq := π.1.2 0 _ b.succ h₁ h₂
              exact (Fin.succ_ne_zero _ hEq.symm).elim
            · rw [unsuccOpt_eq_some_iff] at h₁ h₂
              have hEq := π.1.2 _ 0 b.succ h₁ h₂
              exact (Fin.succ_ne_zero _ hEq).elim
            · rw [unsuccOpt_eq_some_iff] at h₁ h₂
              exact congrArg some (Fin.succ_injective _ (π.1.2 _ _ b.succ h₁ h₂))⟩,
          ⟨fun b h => by
            rw [unsuccOpt_eq_some_iff] at h
            have hleg := π.2 0 b.succ h
            simp only [Fin.val_zero, Fin.val_succ] at hleg
            omega,
           fun k b h => by
            rw [unsuccOpt_eq_some_iff] at h
            have hleg := π.2 k.succ b.succ h
            simp only [Fin.val_succ] at hleg
            omega⟩⟩
  invFun
    | Sum.inl ψ =>
      ⟨⟨Fin.cases (some 0) (fun k => (ψ.1.1 k).map Fin.succ),
        by
          intro a₁ a₂ b h₁ h₂
          induction a₁ using Fin.cases with
          | zero =>
            induction a₂ using Fin.cases with
            | zero => rfl
            | succ k₂ =>
              simp only [Fin.cases_zero, Fin.cases_succ, Option.some.injEq] at h₁ h₂
              rw [Option.map_eq_some_iff] at h₂
              rcases h₂ with ⟨b₂, _, hb₂⟩
              rw [← h₁] at hb₂
              exact (Fin.succ_ne_zero b₂ hb₂).elim
          | succ k₁ =>
            induction a₂ using Fin.cases with
            | zero =>
              simp only [Fin.cases_zero, Fin.cases_succ, Option.some.injEq] at h₁ h₂
              rw [Option.map_eq_some_iff] at h₁
              rcases h₁ with ⟨b₁, _, hb₁⟩
              rw [← h₂] at hb₁
              exact (Fin.succ_ne_zero b₁ hb₁).elim
            | succ k₂ =>
              simp only [Fin.cases_succ, Option.map_eq_some_iff] at h₁ h₂
              rcases h₁ with ⟨b₁, hb₁, rfl⟩
              rcases h₂ with ⟨b₂, hb₂, hEq⟩
              have hbEq : b₂ = b₁ := Fin.succ_injective _ hEq
              rw [hbEq] at hb₂
              exact congrArg Fin.succ (ψ.1.2 k₁ k₂ b₁ hb₁ hb₂)⟩,
        by
          intro a b h
          induction a using Fin.cases with
          | zero =>
            simp only [Fin.cases_zero, Option.some.injEq] at h
            subst h
            left; rfl
          | succ k =>
            simp only [Fin.cases_succ, Option.map_eq_some_iff] at h
            rcases h with ⟨b', hb', rfl⟩
            have hleg := ψ.2 k b' hb'
            simp only [Fin.val_succ]
            omega⟩
    | Sum.inr ψ =>
      ⟨⟨Fin.cases ((ψ.1.1 none).map Fin.succ) (fun k => (ψ.1.1 (some k)).map Fin.succ),
        by
          intro a₁ a₂ b h₁ h₂
          induction a₁ using Fin.cases with
          | zero =>
            induction a₂ using Fin.cases with
            | zero => rfl
            | succ k₂ =>
              simp only [Fin.cases_zero, Fin.cases_succ, Option.map_eq_some_iff] at h₁ h₂
              rcases h₁ with ⟨b₁, hb₁, rfl⟩
              rcases h₂ with ⟨b₂, hb₂, hEq⟩
              have hbEq : b₂ = b₁ := Fin.succ_injective _ hEq
              rw [hbEq] at hb₂
              cases ψ.1.2 none (some k₂) b₁ hb₁ hb₂
          | succ k₁ =>
            induction a₂ using Fin.cases with
            | zero =>
              simp only [Fin.cases_zero, Fin.cases_succ, Option.map_eq_some_iff] at h₁ h₂
              rcases h₁ with ⟨b₁, hb₁, rfl⟩
              rcases h₂ with ⟨b₂, hb₂, hEq⟩
              have hbEq : b₂ = b₁ := Fin.succ_injective _ hEq
              rw [hbEq] at hb₂
              cases ψ.1.2 (some k₁) none b₁ hb₁ hb₂
            | succ k₂ =>
              simp only [Fin.cases_succ, Option.map_eq_some_iff] at h₁ h₂
              rcases h₁ with ⟨b₁, hb₁, rfl⟩
              rcases h₂ with ⟨b₂, hb₂, hEq⟩
              have hbEq : b₂ = b₁ := Fin.succ_injective _ hEq
              rw [hbEq] at hb₂
              have hEqk := ψ.1.2 (some k₁) (some k₂) b₁ hb₁ hb₂
              injection hEqk with hk
              exact congrArg Fin.succ hk⟩,
        by
          intro a b h
          induction a using Fin.cases with
          | zero =>
            simp only [Fin.cases_zero, Option.map_eq_some_iff] at h
            rcases h with ⟨b', hb', rfl⟩
            have h0 := ψ.2.1 b' hb'
            right
            simp [h0]
          | succ k =>
            simp only [Fin.cases_succ, Option.map_eq_some_iff] at h
            rcases h with ⟨b', hb', rfl⟩
            have hleg := ψ.2.2 k b' hb'
            simp only [Fin.val_succ]
            omega⟩
  left_inv π := by
    apply Subtype.ext
    apply Subtype.ext
    funext a
    by_cases h0 : π.1.1 0 = some 0
    · simp only [h0, ↓reduceDIte]
      induction a using Fin.cases with
      | zero => simp [h0]
      | succ k =>
        simp only [Fin.cases_succ]
        have hne : π.1.1 k.succ ≠ some 0 := fun hk =>
          Fin.succ_ne_zero k (π.1.2 k.succ 0 0 hk h0)
        exact map_succ_unsuccOpt hne
    · simp only [h0, ↓reduceDIte]
      induction a using Fin.cases with
      | zero =>
        simp only [Fin.cases_zero]
        exact map_succ_unsuccOpt h0
      | succ k =>
        simp only [Fin.cases_succ]
        have hne : π.1.1 k.succ ≠ some 0 := by
          intro hk
          have hleg := π.2 k.succ 0 hk
          simp only [Fin.val_zero, Fin.val_succ] at hleg
          omega
        exact map_succ_unsuccOpt hne
  right_inv x := by
    cases x with
    | inl ψ =>
      dsimp only
      simp only [Fin.cases_zero, ↓reduceDIte]
      refine congrArg Sum.inl (Subtype.ext (Subtype.ext (funext fun k => ?_)))
      simp only [Fin.cases_succ]
      exact unsuccOpt_map_succ _
    | inr ψ =>
      dsimp only
      have hne : (ψ.1.1 none).map Fin.succ ≠ some 0 := by
        intro h
        rw [Option.map_eq_some_iff] at h
        rcases h with ⟨b, _, hb⟩
        exact Fin.succ_ne_zero b hb
      simp only [Fin.cases_zero, hne, ↓reduceDIte]
      refine congrArg Sum.inr (Subtype.ext (Subtype.ext (funext fun o => ?_)))
      cases o with
      | none =>
        exact unsuccOpt_map_succ _
      | some k =>
        simp only [Fin.cases_succ]
        exact unsuccOpt_map_succ _

/-- Decomposition `ChainMatchOpen (s + 1) ≃ ChainMatchClosed (s + 1) ⊕ ChainMatchOpen s`, splitting
on whether the anchor `none` (`u_i`) is unmatched or matched to `0` (`w_{i,1}`). -/
private def chainMatchOpenSuccEquiv (s : ℕ) :
    ChainMatchOpen (s + 1) ≃ ChainMatchClosed (s + 1) ⊕ ChainMatchOpen s where
  toFun π :=
    if h0 : π.1.1 none = none then
      Sum.inl
        ⟨⟨fun a => π.1.1 (some a),
          fun a₁ a₂ b h₁ h₂ => by
            have hEq := π.1.2 (some a₁) (some a₂) b h₁ h₂
            injection hEq⟩,
          fun a b h => π.2.2 a b h⟩
    else
      Sum.inr
        ⟨⟨fun o => match o with
            | none => unsuccOpt (π.1.1 (some 0))
            | some k => unsuccOpt (π.1.1 (some k.succ)),
          fun o₁ o₂ b h₁ h₂ => by
            cases o₁ <;> cases o₂
            · rfl
            · rw [unsuccOpt_eq_some_iff] at h₁ h₂
              have hEq := π.1.2 (some 0) (some _) b.succ h₁ h₂
              injection hEq with h0s
              exact (Fin.succ_ne_zero _ h0s.symm).elim
            · rw [unsuccOpt_eq_some_iff] at h₁ h₂
              have hEq := π.1.2 (some _) (some 0) b.succ h₁ h₂
              injection hEq with h0s
              exact (Fin.succ_ne_zero _ h0s).elim
            · rw [unsuccOpt_eq_some_iff] at h₁ h₂
              have hEq := π.1.2 (some _) (some _) b.succ h₁ h₂
              injection hEq with hs
              exact congrArg some (Fin.succ_injective _ hs)⟩,
          ⟨fun b h => by
            rw [unsuccOpt_eq_some_iff] at h
            have hleg := π.2.2 0 b.succ h
            simp only [Fin.val_zero, Fin.val_succ] at hleg
            omega,
           fun k b h => by
            rw [unsuccOpt_eq_some_iff] at h
            have hleg := π.2.2 k.succ b.succ h
            simp only [Fin.val_succ] at hleg
            omega⟩⟩
  invFun
    | Sum.inl ψ =>
      ⟨⟨fun o => match o with
          | none => none
          | some a => ψ.1.1 a,
        fun o₁ o₂ b h₁ h₂ => by
          cases o₁ <;> cases o₂
          · rfl
          · cases h₁
          · cases h₂
          · exact congrArg some (ψ.1.2 _ _ b h₁ h₂)⟩,
        ⟨fun _ h => (by cases h), fun a b h => ψ.2 a b h⟩⟩
    | Sum.inr ψ =>
      ⟨⟨fun o => match o with
          | none => some 0
          | some a =>
            Fin.cases ((ψ.1.1 none).map Fin.succ) (fun k => (ψ.1.1 (some k)).map Fin.succ) a,
        fun o₁ o₂ b h₁ h₂ => by
          cases o₁ with
          | none =>
            cases o₂ with
            | none => rfl
            | some a₂ =>
              dsimp only at h₁ h₂
              injection h₁ with h1'
              induction a₂ using Fin.cases with
              | zero =>
                simp only [Fin.cases_zero, Option.map_eq_some_iff] at h₂
                rcases h₂ with ⟨b₂, _, hb₂⟩
                rw [← h1'] at hb₂
                exact (Fin.succ_ne_zero b₂ hb₂).elim
              | succ k₂ =>
                simp only [Fin.cases_succ, Option.map_eq_some_iff] at h₂
                rcases h₂ with ⟨b₂, _, hb₂⟩
                rw [← h1'] at hb₂
                exact (Fin.succ_ne_zero b₂ hb₂).elim
          | some a₁ =>
            cases o₂ with
            | none =>
              dsimp only at h₁ h₂
              injection h₂ with h2'
              induction a₁ using Fin.cases with
              | zero =>
                simp only [Fin.cases_zero, Option.map_eq_some_iff] at h₁
                rcases h₁ with ⟨b₁, _, hb₁⟩
                rw [← h2'] at hb₁
                exact (Fin.succ_ne_zero b₁ hb₁).elim
              | succ k₁ =>
                simp only [Fin.cases_succ, Option.map_eq_some_iff] at h₁
                rcases h₁ with ⟨b₁, _, hb₁⟩
                rw [← h2'] at hb₁
                exact (Fin.succ_ne_zero b₁ hb₁).elim
            | some a₂ =>
              dsimp only at h₁ h₂
              congr 1
              induction a₁ using Fin.cases with
              | zero =>
                induction a₂ using Fin.cases with
                | zero => rfl
                | succ k₂ =>
                  simp only [Fin.cases_zero, Fin.cases_succ, Option.map_eq_some_iff] at h₁ h₂
                  rcases h₁ with ⟨b₁, hb₁, rfl⟩
                  rcases h₂ with ⟨b₂, hb₂, hEq⟩
                  have hbEq : b₂ = b₁ := Fin.succ_injective _ hEq
                  rw [hbEq] at hb₂
                  cases ψ.1.2 none (some k₂) b₁ hb₁ hb₂
              | succ k₁ =>
                induction a₂ using Fin.cases with
                | zero =>
                  simp only [Fin.cases_zero, Fin.cases_succ, Option.map_eq_some_iff] at h₁ h₂
                  rcases h₁ with ⟨b₁, hb₁, rfl⟩
                  rcases h₂ with ⟨b₂, hb₂, hEq⟩
                  have hbEq : b₂ = b₁ := Fin.succ_injective _ hEq
                  rw [hbEq] at hb₂
                  cases ψ.1.2 (some k₁) none b₁ hb₁ hb₂
                | succ k₂ =>
                  simp only [Fin.cases_succ, Option.map_eq_some_iff] at h₁ h₂
                  rcases h₁ with ⟨b₁, hb₁, rfl⟩
                  rcases h₂ with ⟨b₂, hb₂, hEq⟩
                  have hbEq : b₂ = b₁ := Fin.succ_injective _ hEq
                  rw [hbEq] at hb₂
                  have hEqk := ψ.1.2 (some k₁) (some k₂) b₁ hb₁ hb₂
                  injection hEqk with hk
                  exact congrArg Fin.succ hk⟩,
        ⟨fun b h => by
          dsimp only at h
          injection h with h'
          rw [← h']
          rfl,
         fun a b h => by
          dsimp only at h
          induction a using Fin.cases with
          | zero =>
            simp only [Fin.cases_zero, Option.map_eq_some_iff] at h
            rcases h with ⟨b', hb', rfl⟩
            have h0 := ψ.2.1 b' hb'
            right
            simp [h0]
          | succ k =>
            simp only [Fin.cases_succ, Option.map_eq_some_iff] at h
            rcases h with ⟨b', hb', rfl⟩
            have hleg := ψ.2.2 k b' hb'
            simp only [Fin.val_succ]
            omega⟩⟩
  left_inv π := by
    apply Subtype.ext
    apply Subtype.ext
    funext o
    by_cases h0 : π.1.1 none = none
    · simp only [h0, ↓reduceDIte]
      cases o with
      | none => exact h0.symm
      | some a => rfl
    · have hnone0 : π.1.1 none = some 0 := by
        cases hval : π.1.1 none with
        | none => exact (h0 hval).elim
        | some b =>
          have hb0 : b.val = 0 := π.2.1 b hval
          have : b = 0 := Fin.ext hb0
          rw [this]
      simp only [h0, ↓reduceDIte]
      cases o with
      | none => exact hnone0.symm
      | some a =>
        induction a using Fin.cases with
        | zero =>
          simp only [Fin.cases_zero]
          have hne : π.1.1 (some 0) ≠ some 0 := fun hs => by
            cases π.1.2 (some 0) none 0 hs hnone0
          exact map_succ_unsuccOpt hne
        | succ k =>
          simp only [Fin.cases_succ]
          have hne : π.1.1 (some k.succ) ≠ some 0 := fun hs => by
            cases π.1.2 (some k.succ) none 0 hs hnone0
          exact map_succ_unsuccOpt hne
  right_inv x := by
    cases x with
    | inl ψ =>
      dsimp only
      simp only [↓reduceDIte]
    | inr ψ =>
      dsimp only
      simp only [reduceCtorEq, ↓reduceDIte]
      refine congrArg Sum.inr (Subtype.ext (Subtype.ext (funext fun o => ?_)))
      cases o with
      | none =>
        simp only [Fin.cases_zero]
        exact unsuccOpt_map_succ _
      | some k =>
        simp only [Fin.cases_succ]
        exact unsuccOpt_map_succ _

/-- Exact matching counts for the private even path gadgets:
`card (ChainMatchClosed s) = F_{2s+1}` and `card (ChainMatchOpen s) = F_{2s+2}`. -/
theorem card_chainMatchClosed_and_open (s : ℕ) :
    Fintype.card (ChainMatchClosed s) = Nat.fib (2 * s + 1) ∧
    Fintype.card (ChainMatchOpen s) = Nat.fib (2 * s + 2) := by
  induction s with
  | zero =>
    constructor
    · have h1 : Fintype.card (ChainMatchClosed 0) = 1 := by
        refine Fintype.card_eq_one_iff.mpr
          ⟨⟨⟨fun a => Fin.elim0 a, fun a => Fin.elim0 a⟩, fun a => Fin.elim0 a⟩, ?_⟩
        intro π
        apply Subtype.ext; apply Subtype.ext; funext a
        exact Fin.elim0 a
      simpa using h1
    · have h2 : Fintype.card (ChainMatchOpen 0) = 1 := by
        refine Fintype.card_eq_one_iff.mpr
          ⟨⟨⟨fun _ => none, fun _ _ _ h => by cases h⟩,
            ⟨fun b => Fin.elim0 b, fun a => Fin.elim0 a⟩⟩, ?_⟩
        intro π
        apply Subtype.ext; apply Subtype.ext; funext o
        cases hval : π.1.1 o with
        | none => rfl
        | some b => exact Fin.elim0 b
      simpa using h2
  | succ s ih =>
    have hc : Fintype.card (ChainMatchClosed (s + 1)) = Nat.fib (2 * (s + 1) + 1) := by
      rw [Fintype.card_congr (chainMatchClosedSuccEquiv s), Fintype.card_sum, ih.1, ih.2]
      have hfib : Nat.fib (2 * (s + 1) + 1) = Nat.fib (2 * s + 1) + Nat.fib (2 * s + 2) := by
        rw [show 2 * (s + 1) + 1 = (2 * s + 1) + 2 by omega, Nat.fib_add_two]
      omega
    have ho : Fintype.card (ChainMatchOpen (s + 1)) = Nat.fib (2 * (s + 1) + 2) := by
      rw [Fintype.card_congr (chainMatchOpenSuccEquiv s), Fintype.card_sum, hc, ih.2]
      have hfib : Nat.fib (2 * (s + 1) + 2) = Nat.fib (2 * s + 2) + Nat.fib (2 * (s + 1) + 1) := by
        rw [show 2 * (s + 1) + 2 = (2 * s + 2) + 2 by omega,
            show 2 * (s + 1) + 1 = (2 * s + 2) + 1 by omega,
            Nat.fib_add_two]
      omega
    exact ⟨hc, ho⟩

end MatchingCounts

/-! ### Fibonacci Growth, Interval Separation, and Cassini's Identity -/

/-- Two-step doubling lower bound: `2 * F_{2k+2} ≤ F_{2(k+1)+2}` for all `k : ℕ`. -/
theorem fib_two_step_ge (k : ℕ) : 2 * Nat.fib (2 * k + 2) ≤ Nat.fib (2 * (k + 1) + 2) := by
  have h1 : Nat.fib (2 * (k + 1) + 2) = Nat.fib (2 * k + 2) + Nat.fib (2 * k + 3) := by
    have : 2 * (k + 1) + 2 = (2 * k + 2) + 2 := by omega
    rw [this, Nat.fib_add_two]
  have h2 : Nat.fib (2 * k + 3) = Nat.fib (2 * k + 1) + Nat.fib (2 * k + 2) := by
    have : 2 * k + 3 = (2 * k + 1) + 2 := by omega
    rw [this, Nat.fib_add_two]
  omega

/-- Iterated two-step doubling: `2^d * F_{2k+2} ≤ F_{2(k+d)+2}`. -/
theorem two_pow_mul_fib_le (k d : ℕ) :
    2 ^ d * Nat.fib (2 * k + 2) ≤ Nat.fib (2 * (k + d) + 2) := by
  induction d with
  | zero => simp
  | succ d ih =>
    calc
      2 ^ (d + 1) * Nat.fib (2 * k + 2)
        = 2 * (2 ^ d * Nat.fib (2 * k + 2)) := by ring
      _ ≤ 2 * Nat.fib (2 * (k + d) + 2) := Nat.mul_le_mul_left 2 ih
      _ ≤ Nat.fib (2 * (k + d + 1) + 2) := fib_two_step_ge (k + d)
      _ = Nat.fib (2 * (k + (d + 1)) + 2) := by ring_nf

/-- Exponential lower bound: `2^k ≤ F_{2k+2}` for all `k : ℕ`. -/
theorem two_pow_le_fib_even (k : ℕ) : 2 ^ k ≤ Nat.fib (2 * k + 2) := by
  have h := two_pow_mul_fib_le 0 k
  simpa using h

/-- Elementary factorial bound: `n! ≤ n^n` for all `n : ℕ`. -/
private lemma factorial_le_self_pow (n : ℕ) : n.factorial ≤ n ^ n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Nat.factorial_succ, Nat.pow_succ']
    refine Nat.mul_le_mul_left (n + 1) ?_
    exact ih.trans (Nat.pow_le_pow_left (Nat.le_succ n) n)

/-- Strict modulus bound: `n! < F_{2n^2+2}` for all `n ≥ 1`. -/
theorem factorial_lt_fib_sq (n : ℕ) (hn : 1 ≤ n) : n.factorial < Nat.fib (2 * n ^ 2 + 2) := by
  have h1 : n.factorial ≤ n ^ n := factorial_le_self_pow n
  have h2 : n ^ n < (2 ^ n) ^ n :=
    Nat.pow_lt_pow_left Nat.lt_two_pow_self (by omega)
  have h3 : (2 ^ n) ^ n = 2 ^ (n ^ 2) := by
    rw [← pow_mul, sq]
  have h4 : 2 ^ (n ^ 2) ≤ Nat.fib (2 * n ^ 2 + 2) := two_pow_le_fib_even (n ^ 2)
  omega

/-- Lower endpoint `L_n = F_{2n^2+2}^n` of the value interval for size `n`. -/
def L_bound (n : ℕ) : ℕ := Nat.fib (2 * n ^ 2 + 2) ^ n

/-- Upper endpoint `U_n = (n + 1)^n * F_{2n^2+2}^n` of the value interval for size `n`. -/
def U_bound (n : ℕ) : ℕ := (n + 1) ^ n * Nat.fib (2 * n ^ 2 + 2) ^ n

lemma fib_even_pos (k : ℕ) : 1 ≤ Nat.fib (2 * k + 2) := by
  have h := two_pow_le_fib_even k
  have h2 : 1 ≤ 2 ^ k := Nat.one_le_pow k 2 (by omega)
  omega

/-- **Strict Interval Separation (`PROOF.md`, §2):**
`U_n < L_{n+1}` for every `n ≥ 1`. -/
theorem U_bound_lt_L_bound_succ (n : ℕ) (hn : 1 ≤ n) : U_bound n < L_bound (n + 1) := by
  unfold U_bound L_bound
  have hstep : 2 ^ (2 * n + 1) * Nat.fib (2 * n ^ 2 + 2) ≤ Nat.fib (2 * (n + 1) ^ 2 + 2) := by
    have h := two_pow_mul_fib_le (n ^ 2) (2 * n + 1)
    have hsq : n ^ 2 + (2 * n + 1) = (n + 1) ^ 2 := by ring
    rw [hsq] at h
    exact h
  have hlt2 : n + 1 < 2 ^ (2 * n + 1) := by
    have h1 : n + 1 < 2 ^ (n + 1) := Nat.lt_two_pow_self
    have h2 : 2 ^ (n + 1) ≤ 2 ^ (2 * n + 1) :=
      Nat.pow_le_pow_right (by omega) (by omega)
    omega
  have hfib_pos : 0 < Nat.fib (2 * n ^ 2 + 2) := fib_even_pos (n ^ 2)
  have hbase : (n + 1) * Nat.fib (2 * n ^ 2 + 2) < Nat.fib (2 * (n + 1) ^ 2 + 2) := by
    have hm : (n + 1) * Nat.fib (2 * n ^ 2 + 2) < 2 ^ (2 * n + 1) * Nat.fib (2 * n ^ 2 + 2) :=
      Nat.mul_lt_mul_of_pos_right hlt2 hfib_pos
    exact lt_of_lt_of_le hm hstep
  have hpow : ((n + 1) * Nat.fib (2 * n ^ 2 + 2)) ^ n < Nat.fib (2 * (n + 1) ^ 2 + 2) ^ n :=
    Nat.pow_lt_pow_left hbase (by omega)
  rw [mul_pow] at hpow
  have hge1 : 1 ≤ Nat.fib (2 * (n + 1) ^ 2 + 2) := fib_even_pos ((n + 1) ^ 2)
  have hmono : Nat.fib (2 * (n + 1) ^ 2 + 2) ^ n ≤ Nat.fib (2 * (n + 1) ^ 2 + 2) ^ (n + 1) := by
    rw [pow_succ]
    exact Nat.le_mul_of_pos_right _ hge1
  exact lt_of_lt_of_le hpow hmono

lemma L_bound_le_U_bound (n : ℕ) : L_bound n ≤ U_bound n := by
  unfold L_bound U_bound
  have h1 : 1 ≤ (n + 1) ^ n := Nat.one_le_pow n (n + 1) (by omega)
  calc
    Nat.fib (2 * n ^ 2 + 2) ^ n
      = 1 * Nat.fib (2 * n ^ 2 + 2) ^ n := (one_mul _).symm
    _ ≤ (n + 1) ^ n * Nat.fib (2 * n ^ 2 + 2) ^ n := Nat.mul_le_mul_right _ h1

/-- `L_n` is strictly increasing for `n ≥ 1`. -/
theorem L_bound_strictMono {n₁ n₂ : ℕ} (h1 : 1 ≤ n₁) (hlt : n₁ < n₂) :
    L_bound n₁ < L_bound n₂ := by
  induction n₂ with
  | zero => omega
  | succ m ih =>
    have hstep : L_bound m < L_bound (m + 1) :=
      lt_of_le_of_lt (L_bound_le_U_bound m) (U_bound_lt_L_bound_succ m (by omega))
    by_cases hEq : n₁ = m
    · subst hEq
      exact hstep
    · exact lt_trans (ih (by omega)) hstep

lemma L_bound_mono {n₁ n₂ : ℕ} (h1 : 1 ≤ n₁) (hle : n₁ ≤ n₂) :
    L_bound n₁ ≤ L_bound n₂ := by
  rcases eq_or_lt_of_le hle with rfl | hlt
  · exact le_rfl
  · exact le_of_lt (L_bound_strictMono h1 hlt)

/-- Pairwise disjointness of all intervals `[L_n, U_n]` for `n ≥ 1`. -/
theorem U_bound_lt_L_bound_of_lt {n₁ n₂ : ℕ} (h1 : 1 ≤ n₁) (hlt : n₁ < n₂) :
    U_bound n₁ < L_bound n₂ := by
  have hstep : U_bound n₁ < L_bound (n₁ + 1) := U_bound_lt_L_bound_succ n₁ h1
  have hmono : L_bound (n₁ + 1) ≤ L_bound n₂ := L_bound_mono (by omega) hlt
  exact lt_of_lt_of_le hstep hmono

/-- **Cassini's Identity (`PROOF.md`, §2):**
Simultaneously for odd and even indices in `ℕ`:
`F_{2s+1}^2 = F_{2s+2} * F_{2s} + 1` and `F_{2s+2}^2 + 1 = F_{2s+3} * F_{2s+1}`. -/
theorem cassini_odd_even (s : ℕ) :
    Nat.fib (2 * s + 1) ^ 2 = Nat.fib (2 * s + 2) * Nat.fib (2 * s) + 1 ∧
    Nat.fib (2 * s + 2) ^ 2 + 1 = Nat.fib (2 * s + 3) * Nat.fib (2 * s + 1) := by
  induction s with
  | zero => decide
  | succ s ih =>
    have h3 : Nat.fib (2 * s + 3) = Nat.fib (2 * s + 1) + Nat.fib (2 * s + 2) := Nat.fib_add_two
    have h4 : Nat.fib (2 * s + 4) = Nat.fib (2 * s + 2) + Nat.fib (2 * s + 3) := Nat.fib_add_two
    have h5 : Nat.fib (2 * s + 5) = Nat.fib (2 * s + 3) + Nat.fib (2 * s + 4) := Nat.fib_add_two
    have hg1 : Nat.fib (2 * s + 3) ^ 2 = Nat.fib (2 * s + 4) * Nat.fib (2 * s + 2) + 1 := by
      nlinarith [ih.2, h3, h4]
    have hg2 : Nat.fib (2 * s + 4) ^ 2 + 1 = Nat.fib (2 * s + 5) * Nat.fib (2 * s + 3) := by
      nlinarith [hg1, h4, h5]
    rw [show 2 * (s + 1) + 1 = 2 * s + 3 by omega,
        show 2 * (s + 1) + 2 = 2 * s + 4 by omega,
        show 2 * (s + 1) + 3 = 2 * s + 5 by omega,
        show 2 * (s + 1) = 2 * s + 2 by omega]
    exact ⟨hg1, hg2⟩

/-- Modular self-inversion of `F_{2s+1}` modulo `F_{2s+2}` for all `s ≥ 1`. -/
theorem fib_odd_sq_mod (s : ℕ) (hs : 1 ≤ s) :
    Nat.fib (2 * s + 1) ^ 2 % Nat.fib (2 * s + 2) = 1 := by
  have hcas := (cassini_odd_even s).1
  have hgt1 : 1 < Nat.fib (2 * s + 2) := by
    have h := two_pow_le_fib_even s
    have h2 : 2 ≤ 2 ^ s := by
      have : 2 ^ 1 ≤ 2 ^ s := Nat.pow_le_pow_right (by omega) hs
      omega
    omega
  rw [hcas, Nat.mul_add_mod, Nat.mod_eq_of_lt hgt1]

/-- Power self-inversion: `(F_{2s+1}^n * F_{2s+1}^n) % F_{2s+2} = 1` for all `s ≥ 1` and `n : ℕ`. -/
theorem fib_odd_pow_mul_self_mod (s n : ℕ) (hs : 1 ≤ s) :
    (Nat.fib (2 * s + 1) ^ n * Nat.fib (2 * s + 1) ^ n) % Nat.fib (2 * s + 2) = 1 := by
  have hgt1 : 1 < Nat.fib (2 * s + 2) := by
    have h := two_pow_le_fib_even s
    have h2 : 2 ≤ 2 ^ s := by
      have : 2 ^ 1 ≤ 2 ^ s := Nat.pow_le_pow_right (by omega) hs
      omega
    omega
  have hmul : Nat.fib (2 * s + 1) ^ n * Nat.fib (2 * s + 1) ^ n = (Nat.fib (2 * s + 1) ^ 2) ^ n := by
    rw [← mul_pow, sq]
  rw [hmul, Nat.pow_mod, fib_odd_sq_mod s hs, one_pow, Nat.mod_eq_of_lt hgt1]

/-! ## Section 3: Construction of `σ(A) = B_H` and Exact Matching Decomposition (Eq. (1)) -/

/-- Output dimension `N = σSize(n)`: `1` for `n = 0`, and `n(n^2 + 1) = n^3 + n` for `n ≥ 1`. -/
def sigmaSize (n : ℕ) : ℕ :=
  if n = 0 then 1 else n * (n ^ 2 + 1)

/-- Explicit computable bijection between the structured bipartition side
`Fin n ⊕ (Fin n × Fin (n^2))` and `Fin (n * (n^2 + 1))`. -/
def sigmaIdxEquiv (n : ℕ) : Fin n ⊕ (Fin n × Fin (n ^ 2)) ≃ Fin (n * (n ^ 2 + 1)) where
  toFun
    | Sum.inl i => ⟨i.val, by nlinarith [i.isLt]⟩
    | Sum.inr (i, a) => ⟨n + i.val * n ^ 2 + a.val, by
        have hi : i.val + 1 ≤ n := i.isLt
        have ha : a.val + 1 ≤ n ^ 2 := a.isLt
        nlinarith⟩
  invFun x :=
    if h : x.val < n then
      Sum.inl ⟨x.val, h⟩
    else
      have hn : 0 < n := by
        by_contra h0
        have hn0 : n = 0 := by omega
        have hmul0 : n * (n ^ 2 + 1) = 0 := by simp [hn0]
        have hx := x.isLt
        omega
      have hn2 : 0 < n ^ 2 := by positivity
      Sum.inr
        (⟨(x.val - n) / n ^ 2, by
            rw [Nat.div_lt_iff_lt_mul hn2]
            have hx := x.isLt
            have hmul : n * (n ^ 2 + 1) = n + n * n ^ 2 := by ring
            omega⟩,
         ⟨(x.val - n) % n ^ 2, Nat.mod_lt _ hn2⟩)
  left_inv y := by
    cases y with
    | inl i =>
      simp [i.isLt]
    | inr p =>
      rcases p with ⟨i, a⟩
      have hge : ¬ (n + i.val * n ^ 2 + a.val < n) := by omega
      simp only [hge, ↓reduceDIte]
      have hn2 : 0 < n ^ 2 := by
        have := a.isLt
        omega
      have hsub : n + i.val * n ^ 2 + a.val - n = a.val + n ^ 2 * i.val := by
        have : i.val * n ^ 2 = n ^ 2 * i.val := mul_comm _ _
        omega
      congr 1
      ext
      · change (n + i.val * n ^ 2 + a.val - n) / n ^ 2 = i.val
        rw [hsub, Nat.add_mul_div_left _ _ hn2, Nat.div_eq_of_lt a.isLt, zero_add]
      · change (n + i.val * n ^ 2 + a.val - n) % n ^ 2 = a.val
        rw [hsub, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt a.isLt]
  right_inv x := by
    by_cases h : x.val < n
    · simp [h]
    · simp only [h, ↓reduceDIte]
      apply Fin.ext
      change n + (x.val - n) / n ^ 2 * n ^ 2 + (x.val - n) % n ^ 2 = x.val
      have hdm := Nat.div_add_mod (x.val - n) (n ^ 2)
      have hcomm : (x.val - n) / n ^ 2 * n ^ 2 = n ^ 2 * ((x.val - n) / n ^ 2) := mul_comm _ _
      omega

/-- Biadjacency matrix of the augmented bipartite graph `H = (L' ⊔ R', E_H)` indexed directly by
`L' = R' = Fin n ⊕ (Fin n × Fin (n^2))`:
- `(inl i, inl j)` encodes edge `(u_i, v_j)` of `G` (`A i j`),
- `(inl i, inr (i, 0))` encodes attachment edge `(u_i, w_{i,1})`,
- `(inr (i, a), inr (i, b))` with `b = a` or `b = a + 1` encodes edges `(w_{i,2a+2}, w_{i,2a+1})`
  and `(w_{i,2a+2}, w_{i,2a+3})` of the private even path `P_{2n^2}`. -/
def sigmaMatrixIndexed {n : ℕ} (A : Matrix (Fin n) (Fin n) ℕ) :
    (Fin n ⊕ (Fin n × Fin (n ^ 2))) → (Fin n ⊕ (Fin n × Fin (n ^ 2))) → ℕ
  | Sum.inl i, Sum.inl j => A i j
  | Sum.inl i, Sum.inr (i', b) => if i = i' ∧ b.val = 0 then 1 else 0
  | Sum.inr _, Sum.inl _ => 0
  | Sum.inr (i, a), Sum.inr (i', b) =>
      if i = i' ∧ (b.val = a.val ∨ b.val = a.val + 1) then 1 else 0

/-- The polynomial-time reduction map `σ(A) = B_H ∈ {0, 1}^{N × N}` (`PROOF.md`, §2):
for `n = 0`, `σ(∅) = (1) ∈ {0, 1}^{1 × 1}`;
for `n ≥ 1`, `σ(A)` is the `n(n^2+1) × n(n^2+1)` biadjacency matrix of `H`. -/
def sigmaMatrix {n : ℕ} (A : Matrix (Fin n) (Fin n) ℕ) :
    Matrix (Fin (sigmaSize n)) (Fin (sigmaSize n)) ℕ :=
  if hn : n = 0 then
    fun _ _ => 1
  else
    have hsz : sigmaSize n = n * (n ^ 2 + 1) := by simp [sigmaSize, hn]
    fun r c =>
      sigmaMatrixIndexed A
        ((sigmaIdxEquiv n).symm (r.cast hsz))
        ((sigmaIdxEquiv n).symm (c.cast hsz))

/-- `σ(A)` is always a `0/1` matrix whenever `A` is a `0/1` matrix. -/
theorem sigmaMatrix_isZeroOne {n : ℕ} {A : Matrix (Fin n) (Fin n) ℕ} (hA : IsZeroOne A) :
    IsZeroOne (sigmaMatrix A) := by
  intro r c
  by_cases hn : n = 0
  · simp [sigmaMatrix, hn]
  · simp only [sigmaMatrix, hn, ↓reduceDIte]
    cases hr : (sigmaIdxEquiv n).symm (r.cast _) with
    | inl i =>
      cases hc : (sigmaIdxEquiv n).symm (c.cast _) with
      | inl j => exact hA i j
      | inr q =>
        rcases q with ⟨i', b⟩
        simp only [sigmaMatrixIndexed]
        split_ifs <;> simp
    | inr p =>
      rcases p with ⟨i, a⟩
      cases hc : (sigmaIdxEquiv n).symm (c.cast _) with
      | inl j =>
        left; rfl
      | inr q =>
        rcases q with ⟨i', b⟩
        simp only [sigmaMatrixIndexed]
        split_ifs <;> simp

section Decomposition
open scoped Classical

/-- Base case `n = 0`: `per*(σ(∅)) = per*((1)) = 2`. -/
theorem partialPerm_sigmaMatrix_zero (A : Matrix (Fin 0) (Fin 0) ℕ) :
    partialPerm (sigmaMatrix A) = 2 := by
  have hmat : sigmaMatrix A = fun _ _ => 1 := by
    funext r c
    simp [sigmaMatrix]
  rw [partialPerm_eq_card_valid (sigmaMatrix_isZeroOne (fun i => Fin.elim0 i)), hmat]
  have hsz : sigmaSize 0 = 1 := rfl
  have e : ValidPartialInj (fun (_ _ : Fin (sigmaSize 0)) => (1 : ℕ)) ≃ Option (Fin 1) :=
    { toFun := fun π => π.1.1 ⟨0, by omega⟩
      invFun := fun o =>
        ⟨⟨fun _ => o, fun i₁ i₂ _ _ _ => Fin.ext (by have := i₁.isLt; have := i₂.isLt; omega)⟩,
          fun _ _ _ => rfl⟩
      left_inv := fun π => by
        apply Subtype.ext; apply Subtype.ext; funext i
        have hi : i = ⟨0, by omega⟩ := Fin.ext (by have := i.isLt; omega)
        rw [hi]
      right_inv := fun _ => rfl }
  have hcard : Fintype.card (Option (Fin 1)) = 2 := by decide
  convert (Fintype.card_congr e).trans hcard

/-- Pullback invariance of `ValidPartialInj` under an equivalence of index types. -/
private def validPartialInjCongr {α β : Type*} (e : α ≃ β) (B : β → β → ℕ) :
    ValidPartialInj (fun r c => B (e r) (e c)) ≃ ValidPartialInj B where
  toFun π :=
    ⟨⟨fun b => (π.1.1 (e.symm b)).map e,
      fun b₁ b₂ c h₁ h₂ => by
        rw [Option.map_eq_some_iff] at h₁ h₂
        rcases h₁ with ⟨a₁, ha₁, rfl⟩
        rcases h₂ with ⟨a₂, ha₂, hc⟩
        have haEq : a₂ = a₁ := e.injective hc
        rw [haEq] at ha₂
        exact e.symm.injective (π.1.2 (e.symm b₁) (e.symm b₂) a₁ ha₁ ha₂)⟩,
      fun b c h => by
        rw [Option.map_eq_some_iff] at h
        rcases h with ⟨a, ha, rfl⟩
        have hval := π.2 (e.symm b) a ha
        simpa using hval⟩
  invFun ψ :=
    ⟨⟨fun a => (ψ.1.1 (e a)).map e.symm,
      fun a₁ a₂ c h₁ h₂ => by
        rw [Option.map_eq_some_iff] at h₁ h₂
        rcases h₁ with ⟨b₁, hb₁, rfl⟩
        rcases h₂ with ⟨b₂, hb₂, hc⟩
        have hbEq : b₂ = b₁ := e.symm.injective hc
        rw [hbEq] at hb₂
        exact e.injective (ψ.1.2 (e a₁) (e a₂) b₁ hb₁ hb₂)⟩,
      fun a c h => by
        rw [Option.map_eq_some_iff] at h
        rcases h with ⟨b, hb, rfl⟩
        have hval := ψ.2 (e a) b hb
        simpa using hval⟩
  left_inv π := by
    apply Subtype.ext; apply Subtype.ext; funext a
    simp [Option.map_map]
  right_inv ψ := by
    apply Subtype.ext; apply Subtype.ext; funext b
    simp [Option.map_map]

/-- Non-dependent fiber type for each private path gadget: `ChainMatchClosed s` when `u_i` is
covered (`true`), `ChainMatchOpen s` when `u_i` is uncovered (`false`). -/
abbrev GadgetFiber (s : ℕ) : Bool → Type
  | true => ChainMatchClosed s
  | false => ChainMatchOpen s

private noncomputable instance instFintypeGadgetFiber (s : ℕ) (b : Bool) :
    Fintype (GadgetFiber s b) := by
  cases b <;> dsimp [GadgetFiber] <;> infer_instance

private lemma card_gadgetFiber (s : ℕ) (b : Bool) :
    Fintype.card (GadgetFiber s b) = if b then Nat.fib (2 * s + 1) else Nat.fib (2 * s + 2) := by
  cases b
  · simpa using (card_chainMatchClosed_and_open s).2
  · simpa using (card_chainMatchClosed_and_open s).1

/-- Extract the restricted matching `M = π ∩ E_G` from a valid matching `π` of `H`. -/
private def restrictToG {n : ℕ} {A : Matrix (Fin n) (Fin n) ℕ}
    (π : ValidPartialInj (sigmaMatrixIndexed A)) : ValidPartialInj A :=
  ⟨⟨fun i => match π.1.1 (Sum.inl i) with
      | some (Sum.inl j) => some j
      | _ => none,
    fun i₁ i₂ j h₁ h₂ => by
      cases hπ₁ : π.1.1 (Sum.inl i₁) with
      | none => simp [hπ₁] at h₁
      | some y₁ =>
        cases y₁ with
        | inl j₁ =>
          cases hπ₂ : π.1.1 (Sum.inl i₂) with
          | none => simp [hπ₂] at h₂
          | some y₂ =>
            cases y₂ with
            | inl j₂ =>
              simp [hπ₁] at h₁
              simp [hπ₂] at h₂
              have hEq := π.1.2 (Sum.inl i₁) (Sum.inl i₂) (Sum.inl j)
                (by rw [← h₁]; exact hπ₁) (by rw [← h₂]; exact hπ₂)
              injection hEq
            | inr _ => simp [hπ₂] at h₂
        | inr _ => simp [hπ₁] at h₁⟩,
    fun i j h => by
      cases hπ : π.1.1 (Sum.inl i) with
      | none => simp [hπ] at h
      | some y =>
        cases y with
        | inl j' =>
          simp [hπ] at h
          exact π.2 (Sum.inl i) (Sum.inl j) (by rw [← h]; exact hπ)
        | inr _ => simp [hπ] at h⟩

private lemma valid_inr_image {n : ℕ} {A : Matrix (Fin n) (Fin n) ℕ}
    (π : ValidPartialInj (sigmaMatrixIndexed A))
    {i : Fin n} {a : Fin (n ^ 2)} {y : Fin n ⊕ (Fin n × Fin (n ^ 2))}
    (h : π.1.1 (Sum.inr (i, a)) = some y) :
    ∃ b : Fin (n ^ 2), y = Sum.inr (i, b) ∧ (b.val = a.val ∨ b.val = a.val + 1) := by
  have hval := π.2 (Sum.inr (i, a)) y h
  cases y with
  | inl j => simp [sigmaMatrixIndexed] at hval
  | inr q =>
    rcases q with ⟨i', b⟩
    simp only [sigmaMatrixIndexed] at hval
    split_ifs at hval with hcond
    rcases hcond with ⟨rfl, hleg⟩
    exact ⟨b, rfl, hleg⟩

private lemma valid_inl_inr_image {n : ℕ} {A : Matrix (Fin n) (Fin n) ℕ}
    (π : ValidPartialInj (sigmaMatrixIndexed A))
    {i i' : Fin n} {b : Fin (n ^ 2)}
    (h : π.1.1 (Sum.inl i) = some (Sum.inr (i', b))) :
    i = i' ∧ b.val = 0 := by
  have hval := π.2 (Sum.inl i) (Sum.inr (i', b)) h
  simp only [sigmaMatrixIndexed] at hval
  split_ifs at hval with hcond
  exact hcond

/-- Extract the closed chain matching on path `i` from a matching `π` of `H`. -/
private def extractClosed {n : ℕ} {A : Matrix (Fin n) (Fin n) ℕ}
    (π : ValidPartialInj (sigmaMatrixIndexed A)) (i : Fin n) : ChainMatchClosed (n ^ 2) :=
  ⟨⟨fun a => match π.1.1 (Sum.inr (i, a)) with
      | some (Sum.inr (_, b)) => some b
      | _ => none,
    fun a₁ a₂ b h₁ h₂ => by
      cases hπ₁ : π.1.1 (Sum.inr (i, a₁)) with
      | none => simp [hπ₁] at h₁
      | some y₁ =>
        rcases valid_inr_image π hπ₁ with ⟨b₁, rfl, _⟩
        simp [hπ₁] at h₁
        cases hπ₂ : π.1.1 (Sum.inr (i, a₂)) with
        | none => simp [hπ₂] at h₂
        | some y₂ =>
          rcases valid_inr_image π hπ₂ with ⟨b₂, rfl, _⟩
          simp [hπ₂] at h₂
          have hEq := π.1.2 (Sum.inr (i, a₁)) (Sum.inr (i, a₂)) (Sum.inr (i, b))
            (by rw [← h₁]; exact hπ₁) (by rw [← h₂]; exact hπ₂)
          injection hEq with hp
          exact congrArg Prod.snd hp⟩,
    fun a b h => by
      cases hπ : π.1.1 (Sum.inr (i, a)) with
      | none => simp [hπ] at h
      | some y =>
        rcases valid_inr_image π hπ with ⟨b', rfl, hleg⟩
        simp [hπ] at h
        rw [← h]
        exact hleg⟩

/-- Extract the open chain matching on `u_i - P_{2n^2}` from a matching `π` of `H`. -/
private def extractOpen {n : ℕ} {A : Matrix (Fin n) (Fin n) ℕ}
    (π : ValidPartialInj (sigmaMatrixIndexed A)) (i : Fin n) : ChainMatchOpen (n ^ 2) :=
  ⟨⟨fun o => match o with
      | none => match π.1.1 (Sum.inl i) with
          | some (Sum.inr (_, b)) => some b
          | _ => none
      | some a => match π.1.1 (Sum.inr (i, a)) with
          | some (Sum.inr (_, b)) => some b
          | _ => none,
    fun o₁ o₂ b h₁ h₂ => by
      cases o₁ with
      | none =>
        cases hπ₁ : π.1.1 (Sum.inl i) with
        | none => simp [hπ₁] at h₁
        | some y₁ =>
          cases y₁ with
          | inl _ => simp [hπ₁] at h₁
          | inr q₁ =>
            rcases q₁ with ⟨i₁', b₁⟩
            rcases valid_inl_inr_image π hπ₁ with ⟨rfl, _⟩
            simp [hπ₁] at h₁
            cases o₂ with
            | none => rfl
            | some a₂ =>
              cases hπ₂ : π.1.1 (Sum.inr (i, a₂)) with
              | none => simp [hπ₂] at h₂
              | some y₂ =>
                rcases valid_inr_image π hπ₂ with ⟨b₂, rfl, _⟩
                simp [hπ₂] at h₂
                have hEq := π.1.2 (Sum.inl i) (Sum.inr (i, a₂)) (Sum.inr (i, b))
                  (by rw [← h₁]; exact hπ₁) (by rw [← h₂]; exact hπ₂)
                cases hEq
      | some a₁ =>
        cases hπ₁ : π.1.1 (Sum.inr (i, a₁)) with
        | none => simp [hπ₁] at h₁
        | some y₁ =>
          rcases valid_inr_image π hπ₁ with ⟨b₁, rfl, _⟩
          simp [hπ₁] at h₁
          cases o₂ with
          | none =>
            cases hπ₂ : π.1.1 (Sum.inl i) with
            | none => simp [hπ₂] at h₂
            | some y₂ =>
              cases y₂ with
              | inl _ => simp [hπ₂] at h₂
              | inr q₂ =>
                rcases q₂ with ⟨i₂', b₂⟩
                rcases valid_inl_inr_image π hπ₂ with ⟨rfl, _⟩
                simp [hπ₂] at h₂
                have hEq := π.1.2 (Sum.inr (i, a₁)) (Sum.inl i) (Sum.inr (i, b))
                  (by rw [← h₁]; exact hπ₁) (by rw [← h₂]; exact hπ₂)
                cases hEq
          | some a₂ =>
            cases hπ₂ : π.1.1 (Sum.inr (i, a₂)) with
            | none => simp [hπ₂] at h₂
            | some y₂ =>
              rcases valid_inr_image π hπ₂ with ⟨b₂, rfl, _⟩
              simp [hπ₂] at h₂
              have hEq := π.1.2 (Sum.inr (i, a₁)) (Sum.inr (i, a₂)) (Sum.inr (i, b))
                (by rw [← h₁]; exact hπ₁) (by rw [← h₂]; exact hπ₂)
              injection hEq with hp
              exact congrArg some (congrArg Prod.snd hp)⟩,
    ⟨fun b h => by
      cases hπ : π.1.1 (Sum.inl i) with
      | none => simp [hπ] at h
      | some y =>
        cases y with
        | inl _ => simp [hπ] at h
        | inr q =>
          rcases q with ⟨i', b'⟩
          rcases valid_inl_inr_image π hπ with ⟨rfl, hb0⟩
          simp [hπ] at h
          rw [← h]
          exact hb0,
     fun a b h => by
      cases hπ : π.1.1 (Sum.inr (i, a)) with
      | none => simp [hπ] at h
      | some y =>
        rcases valid_inr_image π hπ with ⟨b', rfl, hleg⟩
        simp [hπ] at h
        rw [← h]
        exact hleg⟩⟩

/-- Cast-free evaluator on `Sum.inl i` for reconstructing a matching of `H` from `(M, g)`. -/
private def gadgetEvalInl {n : ℕ} (i : Fin n) :
    ∀ (o : Option (Fin n)), GadgetFiber (n ^ 2) o.isSome →
      Option (Fin n ⊕ (Fin n × Fin (n ^ 2)))
  | some j, _ => some (Sum.inl j)
  | none, g => (g.1.1 none).map (fun b => Sum.inr (i, b))

/-- Cast-free evaluator on `Sum.inr (i, a)` for reconstructing a matching of `H` from `(M, g)`. -/
private def gadgetEvalInr {n : ℕ} (i : Fin n) (a : Fin (n ^ 2)) :
    ∀ (b : Bool), GadgetFiber (n ^ 2) b →
      Option (Fin n ⊕ (Fin n × Fin (n ^ 2)))
  | true, g => (g.1.1 a).map (fun c => Sum.inr (i, c))
  | false, g => (g.1.1 (some a)).map (fun c => Sum.inr (i, c))

/-- Cast-free extractor into `GadgetFiber (n^2) b`. -/
private def extractGadget {n : ℕ} {A : Matrix (Fin n) (Fin n) ℕ}
    (π : ValidPartialInj (sigmaMatrixIndexed A)) (i : Fin n) :
    ∀ (b : Bool), GadgetFiber (n ^ 2) b
  | true => extractClosed π i
  | false => extractOpen π i

/-- Reconstruct the partial map on `H` from a base matching `M` of `G` and private path matchings `g`. -/
private def reassembleFun {n : ℕ} {A : Matrix (Fin n) (Fin n) ℕ}
    (M : ValidPartialInj A) (g : ∀ i : Fin n, GadgetFiber (n ^ 2) (M.1.1 i).isSome) :
    Fin n ⊕ (Fin n × Fin (n ^ 2)) → Option (Fin n ⊕ (Fin n × Fin (n ^ 2)))
  | Sum.inl i => gadgetEvalInl i (M.1.1 i) (g i)
  | Sum.inr (i, a) => gadgetEvalInr i a (M.1.1 i).isSome (g i)

private lemma gadgetEvalInl_spec {n : ℕ} {i : Fin n} :
    ∀ (o : Option (Fin n)) (f : GadgetFiber (n ^ 2) o.isSome) {y},
      gadgetEvalInl i o f = some y →
      (∃ j, o = some j ∧ y = Sum.inl j) ∨
      (o = none ∧ ∃ b : Fin (n ^ 2), y = Sum.inr (i, b) ∧ b.val = 0)
  | some j, _, _, h => Or.inl ⟨j, rfl, by simpa [gadgetEvalInl] using h.symm⟩
  | none, f, _, h => by
      simp only [gadgetEvalInl, Option.map_eq_some_iff] at h
      rcases h with ⟨b, hb, rfl⟩
      exact Or.inr ⟨rfl, b, rfl, f.2.1 b hb⟩

private lemma gadgetEvalInr_spec {n : ℕ} {i : Fin n} {a : Fin (n ^ 2)} :
    ∀ (b : Bool) (f : GadgetFiber (n ^ 2) b) {y},
      gadgetEvalInr i a b f = some y →
      ∃ c : Fin (n ^ 2), y = Sum.inr (i, c) ∧ (c.val = a.val ∨ c.val = a.val + 1)
  | true, f, _, h => by
      simp only [gadgetEvalInr, Option.map_eq_some_iff] at h
      rcases h with ⟨c, hc, rfl⟩
      exact ⟨c, rfl, f.2 a c hc⟩
  | false, f, _, h => by
      simp only [gadgetEvalInr, Option.map_eq_some_iff] at h
      rcases h with ⟨c, hc, rfl⟩
      exact ⟨c, rfl, f.2.2 a c hc⟩

private lemma gadget_same_i_inl_inr_ne {n : ℕ} {i : Fin n} :
    ∀ (o : Option (Fin n)) (f : GadgetFiber (n ^ 2) o.isSome) (a : Fin (n ^ 2)) {y},
      gadgetEvalInl i o f = some y → gadgetEvalInr i a o.isSome f = some y → False
  | some _, f, a, _, h₁, h₂ => by
      simp only [gadgetEvalInl, Option.some.injEq] at h₁
      subst h₁
      change (f.1.1 a).map (fun c => Sum.inr (i, c)) = some (Sum.inl _) at h₂
      rw [Option.map_eq_some_iff] at h₂
      rcases h₂ with ⟨_, _, hcon⟩
      cases hcon
  | none, f, a, _, h₁, h₂ => by
      simp only [gadgetEvalInl, Option.map_eq_some_iff] at h₁
      rcases h₁ with ⟨b₁, hb₁, rfl⟩
      change (f.1.1 (some a)).map (fun c => Sum.inr (i, c)) = some (Sum.inr (i, b₁)) at h₂
      rw [Option.map_eq_some_iff] at h₂
      rcases h₂ with ⟨b₂, hb₂, hp⟩
      injection hp with hp'
      have hb : b₂ = b₁ := congrArg Prod.snd hp'
      subst hb
      cases f.1.2 none (some a) b₂ hb₁ hb₂

private lemma gadget_same_i_inr_inj {n : ℕ} {i : Fin n} :
    ∀ (b : Bool) (f : GadgetFiber (n ^ 2) b) (a₁ a₂ : Fin (n ^ 2)) {y},
      gadgetEvalInr i a₁ b f = some y → gadgetEvalInr i a₂ b f = some y → a₁ = a₂
  | true, f, a₁, a₂, _, h₁, h₂ => by
      simp only [gadgetEvalInr, Option.map_eq_some_iff] at h₁ h₂
      rcases h₁ with ⟨b₁, hb₁, rfl⟩
      rcases h₂ with ⟨b₂, hb₂, hp⟩
      injection hp with hp'
      have hb : b₂ = b₁ := congrArg Prod.snd hp'
      subst hb
      exact f.1.2 a₁ a₂ b₂ hb₁ hb₂
  | false, f, a₁, a₂, _, h₁, h₂ => by
      simp only [gadgetEvalInr, Option.map_eq_some_iff] at h₁ h₂
      rcases h₁ with ⟨b₁, hb₁, rfl⟩
      rcases h₂ with ⟨b₂, hb₂, hp⟩
      injection hp with hp'
      have hb : b₂ = b₁ := congrArg Prod.snd hp'
      subst hb
      have hEq := f.1.2 (some a₁) (some a₂) b₂ hb₁ hb₂
      injection hEq

private lemma reassembleFun_inj {n : ℕ} {A : Matrix (Fin n) (Fin n) ℕ}
    (M : ValidPartialInj A) (g : ∀ i : Fin n, GadgetFiber (n ^ 2) (M.1.1 i).isSome) :
    IsPartialInj (reassembleFun M g) := by
  intro x₁ x₂ y h₁ h₂
  cases x₁ with
  | inl i₁ =>
    cases x₂ with
    | inl i₂ =>
      simp only [reassembleFun] at h₁ h₂
      rcases gadgetEvalInl_spec (M.1.1 i₁) (g i₁) h₁ with ⟨j₁, hM₁, rfl⟩ | ⟨_, b₁, rfl, _⟩
      · rcases gadgetEvalInl_spec (M.1.1 i₂) (g i₂) h₂ with ⟨j₂, hM₂, hEq⟩ | ⟨_, _, hEq, _⟩
        · injection hEq with hj
          subst hj
          exact congrArg Sum.inl (M.1.2 i₁ i₂ j₁ hM₁ hM₂)
        · cases hEq
      · rcases gadgetEvalInl_spec (M.1.1 i₂) (g i₂) h₂ with ⟨_, _, hEq⟩ | ⟨_, _, hEq, _⟩
        · cases hEq
        · injection hEq with hp
          exact congrArg Sum.inl (congrArg Prod.fst hp)
    | inr p₂ =>
      rcases p₂ with ⟨i₂, a₂⟩
      simp only [reassembleFun] at h₁ h₂
      rcases gadgetEvalInr_spec (M.1.1 i₂).isSome (g i₂) h₂ with ⟨c₂, rfl, _⟩
      rcases gadgetEvalInl_spec (M.1.1 i₁) (g i₁) h₁ with ⟨_, _, hEq⟩ | ⟨_, _, hEq, _⟩
      · cases hEq
      · injection hEq with hp
        have hi : i₂ = i₁ := congrArg Prod.fst hp
        subst hi
        exact (gadget_same_i_inl_inr_ne (M.1.1 i₂) (g i₂) a₂ h₁ h₂).elim
  | inr p₁ =>
    rcases p₁ with ⟨i₁, a₁⟩
    cases x₂ with
    | inl i₂ =>
      simp only [reassembleFun] at h₁ h₂
      rcases gadgetEvalInr_spec (M.1.1 i₁).isSome (g i₁) h₁ with ⟨c₁, rfl, _⟩
      rcases gadgetEvalInl_spec (M.1.1 i₂) (g i₂) h₂ with ⟨_, _, hEq⟩ | ⟨_, _, hEq, _⟩
      · cases hEq
      · injection hEq with hp
        have hi : i₁ = i₂ := congrArg Prod.fst hp
        subst hi
        exact (gadget_same_i_inl_inr_ne (M.1.1 i₁) (g i₁) a₁ h₂ h₁).elim
    | inr p₂ =>
      rcases p₂ with ⟨i₂, a₂⟩
      simp only [reassembleFun] at h₁ h₂
      rcases gadgetEvalInr_spec (M.1.1 i₁).isSome (g i₁) h₁ with ⟨c₁, rfl, _⟩
      rcases gadgetEvalInr_spec (M.1.1 i₂).isSome (g i₂) h₂ with ⟨c₂, hEq, _⟩
      injection hEq with hp
      have hi : i₂ = i₁ := (congrArg Prod.fst hp).symm
      subst hi
      have ha : a₁ = a₂ := gadget_same_i_inr_inj (M.1.1 i₂).isSome (g i₂) a₁ a₂ h₁ h₂
      subst ha
      rfl

private lemma reassembleFun_valid {n : ℕ} {A : Matrix (Fin n) (Fin n) ℕ}
    (M : ValidPartialInj A) (g : ∀ i : Fin n, GadgetFiber (n ^ 2) (M.1.1 i).isSome) :
    ∀ x y, reassembleFun M g x = some y → sigmaMatrixIndexed A x y = 1 := by
  intro x y h
  cases x with
  | inl i =>
    simp only [reassembleFun] at h
    rcases gadgetEvalInl_spec (M.1.1 i) (g i) h with ⟨j, hM, rfl⟩ | ⟨_, b, rfl, hb0⟩
    · exact M.2 i j hM
    · simp [sigmaMatrixIndexed, hb0]
  | inr p =>
    rcases p with ⟨i, a⟩
    simp only [reassembleFun] at h
    rcases gadgetEvalInr_spec (M.1.1 i).isSome (g i) h with ⟨c, rfl, hleg⟩
    simp [sigmaMatrixIndexed, hleg]

private def reassembleValid {n : ℕ} {A : Matrix (Fin n) (Fin n) ℕ}
    (M : ValidPartialInj A) (g : ∀ i : Fin n, GadgetFiber (n ^ 2) (M.1.1 i).isSome) :
    ValidPartialInj (sigmaMatrixIndexed A) :=
  ⟨⟨reassembleFun M g, reassembleFun_inj M g⟩, reassembleFun_valid M g⟩

private lemma gadgetEvalInl_extract {n : ℕ} {A : Matrix (Fin n) (Fin n) ℕ}
    (π : ValidPartialInj (sigmaMatrixIndexed A)) (i : Fin n) :
    gadgetEvalInl i ((restrictToG π).1.1 i) (extractGadget π i ((restrictToG π).1.1 i).isSome) =
      π.1.1 (Sum.inl i) := by
  cases hπ : π.1.1 (Sum.inl i) with
  | none =>
    have hM : (restrictToG π).1.1 i = none := by simp [restrictToG, hπ]
    generalize ho : (restrictToG π).1.1 i = o
    rw [ho] at hM
    subst hM
    simp [gadgetEvalInl, extractGadget, extractOpen, hπ]
  | some y =>
    cases y with
    | inl j =>
      have hM : (restrictToG π).1.1 i = some j := by simp [restrictToG, hπ]
      generalize ho : (restrictToG π).1.1 i = o
      rw [ho] at hM
      subst hM
      rfl
    | inr q =>
      rcases q with ⟨i', b⟩
      rcases valid_inl_inr_image π hπ with ⟨rfl, _⟩
      have hM : (restrictToG π).1.1 i = none := by simp [restrictToG, hπ]
      generalize ho : (restrictToG π).1.1 i = o
      rw [ho] at hM
      subst hM
      simp [gadgetEvalInl, extractGadget, extractOpen, hπ]

private lemma gadgetEvalInr_extract {n : ℕ} {A : Matrix (Fin n) (Fin n) ℕ}
    (π : ValidPartialInj (sigmaMatrixIndexed A)) (i : Fin n) (a : Fin (n ^ 2)) :
    gadgetEvalInr i a ((restrictToG π).1.1 i).isSome
        (extractGadget π i ((restrictToG π).1.1 i).isSome) =
      π.1.1 (Sum.inr (i, a)) := by
  cases hπ : π.1.1 (Sum.inr (i, a)) with
  | none =>
    cases ((restrictToG π).1.1 i).isSome
    · simp [gadgetEvalInr, extractGadget, extractOpen, hπ]
    · simp [gadgetEvalInr, extractGadget, extractClosed, hπ]
  | some y =>
    rcases valid_inr_image π hπ with ⟨b, rfl, _⟩
    cases ((restrictToG π).1.1 i).isSome
    · simp [gadgetEvalInr, extractGadget, extractOpen, hπ]
    · simp [gadgetEvalInr, extractGadget, extractClosed, hπ]

/-- Helper for equality in the dependent sigma type of decomposed matchings. -/
private lemma sigma_ext_gadget {n : ℕ} {A : Matrix (Fin n) (Fin n) ℕ}
    {M₁ M₂ : ValidPartialInj A}
    {g₁ : ∀ i : Fin n, GadgetFiber (n ^ 2) (M₁.1.1 i).isSome}
    {g₂ : ∀ i : Fin n, GadgetFiber (n ^ 2) (M₂.1.1 i).isSome}
    (hM : M₁ = M₂)
    (hg : ∀ i : Fin n, HEq (g₁ i) (g₂ i)) :
    (⟨M₁, g₁⟩ : Σ M : ValidPartialInj A, ∀ i : Fin n, GadgetFiber (n ^ 2) (M.1.1 i).isSome) =
      ⟨M₂, g₂⟩ := by
  subst hM
  congr 1
  funext i
  exact eq_of_heq (hg i)

private lemma restrictToG_gadgetEvalInl {n : ℕ} (i : Fin n) :
    ∀ (o : Option (Fin n)) (f : GadgetFiber (n ^ 2) o.isSome),
      (match gadgetEvalInl i o f with | some (Sum.inl j) => some j | _ => none) = o
  | some _, _ => rfl
  | none, f => by
      simp only [gadgetEvalInl]
      cases f.1.1 none <;> rfl

private lemma restrictToG_reassemble_at {n : ℕ} {A : Matrix (Fin n) (Fin n) ℕ}
    (M : ValidPartialInj A) (g : ∀ i : Fin n, GadgetFiber (n ^ 2) (M.1.1 i).isSome) (i : Fin n) :
    (restrictToG (reassembleValid M g)).1.1 i = M.1.1 i :=
  restrictToG_gadgetEvalInl i (M.1.1 i) (g i)

private lemma gadgetEvalInl_heq {n : ℕ} (i : Fin n)
    {o₁ o₂ : Option (Fin n)} {f₁ : GadgetFiber (n ^ 2) o₁.isSome}
    {f₂ : GadgetFiber (n ^ 2) o₂.isSome}
    (ho : o₁ = o₂) (hf : HEq f₁ f₂) :
    gadgetEvalInl i o₁ f₁ = gadgetEvalInl i o₂ f₂ := by
  subst ho
  cases eq_of_heq hf
  rfl

private lemma gadgetEvalInr_heq {n : ℕ} (i : Fin n) (a : Fin (n ^ 2))
    {b₁ b₂ : Bool} {f₁ : GadgetFiber (n ^ 2) b₁} {f₂ : GadgetFiber (n ^ 2) b₂}
    (hb : b₁ = b₂) (hf : HEq f₁ f₂) :
    gadgetEvalInr i a b₁ f₁ = gadgetEvalInr i a b₂ f₂ := by
  subst hb
  cases eq_of_heq hf
  rfl

private lemma extractGadget_heq {n : ℕ} {A : Matrix (Fin n) (Fin n) ℕ}
    (π : ValidPartialInj (sigmaMatrixIndexed A)) (i : Fin n) {b₁ b₂ : Bool} (hb : b₁ = b₂) :
    HEq (extractGadget π i b₁) (extractGadget π i b₂) := by
  subst hb
  rfl

private lemma extractGadget_reassemble_eq {n : ℕ} {A : Matrix (Fin n) (Fin n) ℕ}
    (M : ValidPartialInj A) (g : ∀ i : Fin n, GadgetFiber (n ^ 2) (M.1.1 i).isSome) (i : Fin n) :
    extractGadget (reassembleValid M g) i (M.1.1 i).isSome = g i := by
  have haux :
      ∀ (o : Option (Fin n)) (f : GadgetFiber (n ^ 2) o.isSome),
        M.1.1 i = o → HEq (g i) f →
        extractGadget (reassembleValid M g) i o.isSome = f := by
    intro o f ho hgf
    cases o with
    | some j =>
      apply Subtype.ext; apply Subtype.ext; funext a
      change (match gadgetEvalInr i a (M.1.1 i).isSome (g i) with
        | some (Sum.inr (_, c)) => some c
        | _ => none) = f.1.1 a
      rw [gadgetEvalInr_heq i a (by rw [ho]) hgf]
      change (match (f.1.1 a).map (fun c => (Sum.inr (i, c) : Fin n ⊕ (Fin n × Fin (n ^ 2)))) with
        | some (Sum.inr (_, c)) => some c
        | _ => none) = f.1.1 a
      cases f.1.1 a <;> rfl
    | none =>
      apply Subtype.ext; apply Subtype.ext; funext x
      cases x with
      | none =>
        change (match gadgetEvalInl i (M.1.1 i) (g i) with
          | some (Sum.inr (_, c)) => some c
          | _ => none) = f.1.1 none
        rw [gadgetEvalInl_heq i ho hgf]
        simp only [gadgetEvalInl]
        cases f.1.1 none <;> rfl
      | some a =>
        change (match gadgetEvalInr i a (M.1.1 i).isSome (g i) with
          | some (Sum.inr (_, c)) => some c
          | _ => none) = f.1.1 (some a)
        rw [gadgetEvalInr_heq i a (by rw [ho]) hgf]
        change (match (f.1.1 (some a)).map
            (fun c => (Sum.inr (i, c) : Fin n ⊕ (Fin n × Fin (n ^ 2)))) with
          | some (Sum.inr (_, c)) => some c
          | _ => none) = f.1.1 (some a)
        cases f.1.1 (some a) <;> rfl
  exact haux (M.1.1 i) (g i) rfl HEq.rfl

/-- **Exact Bijection for Eq. (1):**
Every matching of `H` decomposes uniquely into a matching `M` of `G` together with, for each
`i ∈ Fin n`, a `ChainMatchClosed (n^2)` if `u_i` is covered by `M` and a `ChainMatchOpen (n^2)`
if `u_i` is uncovered by `M`. -/
private def validSigmaEquivDecomp {n : ℕ} (A : Matrix (Fin n) (Fin n) ℕ) :
    ValidPartialInj (sigmaMatrixIndexed A) ≃
      (Σ M : ValidPartialInj A, ∀ i : Fin n, GadgetFiber (n ^ 2) (M.1.1 i).isSome) where
  toFun π :=
    ⟨restrictToG π, fun i => extractGadget π i ((restrictToG π).1.1 i).isSome⟩
  invFun := fun ⟨M, g⟩ => reassembleValid M g
  left_inv π := by
    apply Subtype.ext
    apply Subtype.ext
    funext x
    cases x with
    | inl i => exact gadgetEvalInl_extract π i
    | inr p => exact gadgetEvalInr_extract π p.1 p.2
  right_inv := fun ⟨M, g⟩ => by
    refine sigma_ext_gadget ?_ ?_
    · apply Subtype.ext; apply Subtype.ext; funext i
      exact restrictToG_reassemble_at M g i
    · intro i
      exact (extractGadget_heq (reassembleValid M g) i
        (by rw [restrictToG_reassemble_at M g i])).trans
        (heq_of_eq (extractGadget_reassemble_eq M g i))

/-- **Exact Matching Decomposition (`PROOF.md`, Eq. (1)):**
For every `n ≥ 1` and every `0/1` matrix `A : Matrix (Fin n) (Fin n) ℕ`,
`per*(σ(A)) = ∑_{k=0}^n m_k(A) * F_{2n^2+1}^k * F_{2n^2+2}^{n-k}`. -/
theorem partialPerm_sigmaMatrix_eq {n : ℕ} (hn : 1 ≤ n) {A : Matrix (Fin n) (Fin n) ℕ}
    (hA : IsZeroOne A) :
    partialPerm (sigmaMatrix A) =
      ∑ k ∈ Finset.range (n + 1),
        matchingCount A k * Nat.fib (2 * n ^ 2 + 1) ^ k * Nat.fib (2 * n ^ 2 + 2) ^ (n - k) := by
  have hn0 : n ≠ 0 := by omega
  have hsz : sigmaSize n = n * (n ^ 2 + 1) := by simp [sigmaSize, hn0]
  rw [partialPerm_eq_card_valid (sigmaMatrix_isZeroOne hA)]
  have hmat : sigmaMatrix A =
      fun r c => sigmaMatrixIndexed A
        ((finCongr hsz |>.trans (sigmaIdxEquiv n).symm) r)
        ((finCongr hsz |>.trans (sigmaIdxEquiv n).symm) c) := by
    funext r c
    simp [sigmaMatrix, hn0]
  have hcard1 :
      Fintype.card (ValidPartialInj (sigmaMatrix A)) =
      Fintype.card (ValidPartialInj (sigmaMatrixIndexed A)) := by
    rw [hmat]
    convert Fintype.card_congr (validPartialInjCongr ((finCongr hsz).trans (sigmaIdxEquiv n).symm) _)
  rw [hcard1]
  rw [Fintype.card_congr (validSigmaEquivDecomp A), Fintype.card_sigma]
  have hfiber : ∀ M : ValidPartialInj A,
      Fintype.card (∀ i : Fin n, GadgetFiber (n ^ 2) (M.1.1 i).isSome) =
        Nat.fib (2 * n ^ 2 + 1) ^ domCard M.1 * Nat.fib (2 * n ^ 2 + 2) ^ (n - domCard M.1) := by
    intro M
    rw [Fintype.card_pi]
    have hprod :
        (∏ i : Fin n, Fintype.card (GadgetFiber (n ^ 2) (M.1.1 i).isSome)) =
        ∏ i : Fin n, if (M.1.1 i).isSome then Nat.fib (2 * n ^ 2 + 1) else Nat.fib (2 * n ^ 2 + 2) :=
      Finset.prod_congr rfl fun i _ => card_gadgetFiber (n ^ 2) (M.1.1 i).isSome
    rw [hprod, Finset.prod_ite, Finset.prod_const, Finset.prod_const]
    have hcompl :
        (Finset.univ.filter (fun i : Fin n => ¬ ((M.1.1 i).isSome = true))).card =
        n - domCard M.1 := by
      have hdisj : Disjoint
          (Finset.univ.filter (fun i : Fin n => (M.1.1 i).isSome = true))
          (Finset.univ.filter (fun i : Fin n => ¬ ((M.1.1 i).isSome = true))) :=
        Finset.disjoint_filter.mpr fun _ _ h1 h2 => h2 h1
      have hunion :
          Finset.univ.filter (fun i : Fin n => (M.1.1 i).isSome = true) ∪
          Finset.univ.filter (fun i : Fin n => ¬ ((M.1.1 i).isSome = true)) = Finset.univ := by
        ext i
        cases h : M.1.1 i <;> simp [h]
      have hadd := Finset.card_union_of_disjoint hdisj
      rw [hunion, Finset.card_univ, Fintype.card_fin] at hadd
      unfold domCard
      omega
    rw [hcompl]
    rfl
  calc
    (∑ M : ValidPartialInj A, Fintype.card (∀ i : Fin n, GadgetFiber (n ^ 2) (M.1.1 i).isSome))
    _ = ∑ M : ValidPartialInj A,
          Nat.fib (2 * n ^ 2 + 1) ^ domCard M.1 * Nat.fib (2 * n ^ 2 + 2) ^ (n - domCard M.1) :=
        Finset.sum_congr rfl fun M _ => hfiber M
    _ = ∑ k ∈ Finset.range (n + 1),
          ∑ M ∈ Finset.univ.filter (fun M : ValidPartialInj A => domCard M.1 = k),
            Nat.fib (2 * n ^ 2 + 1) ^ domCard M.1 * Nat.fib (2 * n ^ 2 + 2) ^ (n - domCard M.1) := by
        symm
        exact Finset.sum_fiberwise_of_maps_to
          (fun M _ => Finset.mem_range.mpr (Nat.lt_succ_of_le (domCard_le M.1))) _
    _ = ∑ k ∈ Finset.range (n + 1),
          matchingCount A k * Nat.fib (2 * n ^ 2 + 1) ^ k * Nat.fib (2 * n ^ 2 + 2) ^ (n - k) := by
        refine Finset.sum_congr rfl fun k _ => ?_
        have hconst :
            (∑ M ∈ Finset.univ.filter (fun M : ValidPartialInj A => domCard M.1 = k),
              Nat.fib (2 * n ^ 2 + 1) ^ domCard M.1 * Nat.fib (2 * n ^ 2 + 2) ^ (n - domCard M.1)) =
            ∑ _M ∈ Finset.univ.filter (fun M : ValidPartialInj A => domCard M.1 = k),
              Nat.fib (2 * n ^ 2 + 1) ^ k * Nat.fib (2 * n ^ 2 + 2) ^ (n - k) := by
          refine Finset.sum_congr rfl fun M hM => ?_
          rw [(Finset.mem_filter.mp hM).2]
        rw [hconst, Finset.sum_const, smul_eq_mul, ← Fintype.card_subtype]
        unfold matchingCount
        ring

end Decomposition

/-! ## Section 4: Interval Bounds, Modular Decoding, Single-Argument `τ`, and Main Theorem -/

/-- **Interval Bounds (`PROOF.md`, §2):**
For every `n ≥ 1` and `0/1` matrix `A : Matrix (Fin n) (Fin n) ℕ`,
`L_n ≤ per*(σ(A)) ≤ U_n`. -/
theorem partialPerm_sigmaMatrix_bounds {n : ℕ} (hn : 1 ≤ n) {A : Matrix (Fin n) (Fin n) ℕ}
    (hA : IsZeroOne A) :
    L_bound n ≤ partialPerm (sigmaMatrix A) ∧ partialPerm (sigmaMatrix A) ≤ U_bound n := by
  rw [partialPerm_sigmaMatrix_eq hn hA]
  constructor
  · have hmem : 0 ∈ Finset.range (n + 1) := Finset.mem_range.mpr (by omega)
    have hle := Finset.single_le_sum
      (f := fun k => matchingCount A k * Nat.fib (2 * n ^ 2 + 1) ^ k * Nat.fib (2 * n ^ 2 + 2) ^ (n - k))
      (fun k _ => Nat.zero_le _) hmem
    simpa [matchingCount_zero, L_bound] using hle
  · have hfib_le : Nat.fib (2 * n ^ 2 + 1) ≤ Nat.fib (2 * n ^ 2 + 2) :=
      Nat.fib_le_fib_succ
    have hterm : ∀ k ∈ Finset.range (n + 1),
        matchingCount A k * Nat.fib (2 * n ^ 2 + 1) ^ k * Nat.fib (2 * n ^ 2 + 2) ^ (n - k) ≤
        matchingCount A k * Nat.fib (2 * n ^ 2 + 2) ^ n := by
      intro k hk
      have hkn : k ≤ n := Nat.lt_succ_iff.mp (Finset.mem_range.mp hk)
      calc
        matchingCount A k * Nat.fib (2 * n ^ 2 + 1) ^ k * Nat.fib (2 * n ^ 2 + 2) ^ (n - k)
          = matchingCount A k * (Nat.fib (2 * n ^ 2 + 1) ^ k * Nat.fib (2 * n ^ 2 + 2) ^ (n - k)) := by
            ring
        _ ≤ matchingCount A k * (Nat.fib (2 * n ^ 2 + 2) ^ k * Nat.fib (2 * n ^ 2 + 2) ^ (n - k)) := by
            refine Nat.mul_le_mul_left _ (Nat.mul_le_mul_right _ (Nat.pow_le_pow_left hfib_le k))
        _ = matchingCount A k * Nat.fib (2 * n ^ 2 + 2) ^ n := by
            rw [← pow_add, Nat.add_sub_of_le hkn]
    calc
      (∑ k ∈ Finset.range (n + 1),
        matchingCount A k * Nat.fib (2 * n ^ 2 + 1) ^ k * Nat.fib (2 * n ^ 2 + 2) ^ (n - k))
      _ ≤ ∑ k ∈ Finset.range (n + 1), matchingCount A k * Nat.fib (2 * n ^ 2 + 2) ^ n :=
          Finset.sum_le_sum hterm
      _ = (∑ k ∈ Finset.range (n + 1), matchingCount A k) * Nat.fib (2 * n ^ 2 + 2) ^ n := by
          rw [Finset.sum_mul]
      _ ≤ (n + 1) ^ n * Nat.fib (2 * n ^ 2 + 2) ^ n :=
          Nat.mul_le_mul_right _ (sum_matchingCount_le A)

/-- **Congruence Modulo `F_{2n^2+2}` (`PROOF.md`, §2):**
`per*(σ(A)) ≡ per(A) * F_{2n^2+1}^n (mod F_{2n^2+2})`. -/
theorem partialPerm_sigmaMatrix_mod {n : ℕ} (hn : 1 ≤ n) {A : Matrix (Fin n) (Fin n) ℕ}
    (hA : IsZeroOne A) :
    partialPerm (sigmaMatrix A) % Nat.fib (2 * n ^ 2 + 2) =
      (per A * Nat.fib (2 * n ^ 2 + 1) ^ n) % Nat.fib (2 * n ^ 2 + 2) := by
  rw [partialPerm_sigmaMatrix_eq hn hA, Finset.sum_range_succ]
  have hdvd : Nat.fib (2 * n ^ 2 + 2) ∣
      ∑ k ∈ Finset.range n,
        matchingCount A k * Nat.fib (2 * n ^ 2 + 1) ^ k * Nat.fib (2 * n ^ 2 + 2) ^ (n - k) := by
    refine Finset.dvd_sum fun k hk => ?_
    have hlt : k < n := Finset.mem_range.mp hk
    have hpow : Nat.fib (2 * n ^ 2 + 2) ∣ Nat.fib (2 * n ^ 2 + 2) ^ (n - k) :=
      dvd_pow_self _ (by omega)
    exact dvd_mul_of_dvd_right hpow _
  rcases hdvd with ⟨q, hq⟩
  rw [hq, Nat.sub_self, pow_zero, mul_one, matchingCount_full hA]
  rw [Nat.mul_add_mod]

/-- **Exact Cassini Decoding Formula (`PROOF.md`, §2):**
`per(A) = (per*(σ(A)) * F_{2n^2+1}^n) mod F_{2n^2+2}` for every `n ≥ 1` and `0/1` matrix `A`. -/
theorem per_eq_cassini_decode {n : ℕ} (hn : 1 ≤ n) {A : Matrix (Fin n) (Fin n) ℕ}
    (hA : IsZeroOne A) :
    (partialPerm (sigmaMatrix A) * Nat.fib (2 * n ^ 2 + 1) ^ n) % Nat.fib (2 * n ^ 2 + 2) =
      per A := by
  set m := Nat.fib (2 * n ^ 2 + 2)
  set u := Nat.fib (2 * n ^ 2 + 1)
  have hsq : 1 ≤ n ^ 2 := by nlinarith
  have hper_lt : per A < m := lt_of_le_of_lt (per_le_factorial hA) (factorial_lt_fib_sq n hn)
  calc
    (partialPerm (sigmaMatrix A) * u ^ n) % m
      = ((partialPerm (sigmaMatrix A) % m) * (u ^ n % m)) % m := Nat.mul_mod _ _ _
    _ = (((per A * u ^ n) % m) * (u ^ n % m)) % m := by
        rw [partialPerm_sigmaMatrix_mod hn hA]
    _ = ((per A * u ^ n) * u ^ n) % m := (Nat.mul_mod _ _ _).symm
    _ = (per A * (u ^ n * u ^ n)) % m := by rw [mul_assoc]
    _ = ((per A % m) * ((u ^ n * u ^ n) % m)) % m := Nat.mul_mod _ _ _
    _ = ((per A % m) * 1) % m := by rw [fib_odd_pow_mul_self_mod (n ^ 2) n hsq]
    _ = per A % m := by rw [mul_one, Nat.mod_mod]
    _ = per A := Nat.mod_eq_of_lt hper_lt

/-- Bit-length lower bound: `n^3 ≤ Nat.log 2 (L_bound n)` for all `n : ℕ`. -/
theorem n_cube_le_log_L_bound (n : ℕ) : n ^ 3 ≤ Nat.log 2 (L_bound n) := by
  have hpow : 2 ^ (n ^ 3) ≤ L_bound n := by
    unfold L_bound
    have h1 : 2 ^ (n ^ 2) ≤ Nat.fib (2 * n ^ 2 + 2) := two_pow_le_fib_even (n ^ 2)
    have h2 : (2 ^ (n ^ 2)) ^ n ≤ Nat.fib (2 * n ^ 2 + 2) ^ n := Nat.pow_le_pow_left h1 n
    have h3 : (2 ^ (n ^ 2)) ^ n = 2 ^ (n ^ 3) := by
      rw [← pow_mul, show n ^ 2 * n = n ^ 3 by ring]
    rwa [h3] at h2
  exact Nat.le_log_of_pow_le (by omega) hpow

/-- Iterative search for the unique `n ≥ 1` with `Y < L_{n+1}`, matching `PROOF.md` §2 Step 2. -/
def findNLoop (Y : ℕ) : ℕ → ℕ → ℕ
  | 0, n => n
  | fuel + 1, n =>
    if Y < L_bound (n + 1) then n
    else findNLoop Y fuel (n + 1)

/-- Single-argument recovery of matrix dimension `n` from `Y = per*(σ(A))`. -/
def recoverN (Y : ℕ) : ℕ :=
  findNLoop Y (Nat.log 2 Y + 1) 1

/-- **Single-Argument Polynomial-Time Decoder `τ : ℕ → ℕ` (`PROOF.md`, §2):**
1. If `Y = 2`, return `1` (the `n = 0` case). If `Y < 3`, return `0`.
2. Increment `n = 1, 2, 3, ...` until `Y < L_{n+1}`.
3. If `Y > U_n`, return `0`; otherwise return `(Y * F_{2n^2+1}^n) mod F_{2n^2+2}`. -/
def tau (Y : ℕ) : ℕ :=
  if Y = 2 then 1
  else if Y < 3 then 0
  else
    let n := recoverN Y
    if U_bound n < Y then 0
    else (Y * Nat.fib (2 * n ^ 2 + 1) ^ n) % Nat.fib (2 * n ^ 2 + 2)

/-- Correctness of `findNLoop` whenever `Y ∈ [L_n, L_{n+1})` and `fuel ≥ n - k`. -/
lemma findNLoop_eq {Y n fuel k : ℕ}
    (hk1 : 1 ≤ k) (hkn : k ≤ n) (hfuel : n - k ≤ fuel)
    (hlo : L_bound n ≤ Y) (hhi : Y < L_bound (n + 1)) :
    findNLoop Y fuel k = n := by
  induction fuel generalizing k with
  | zero =>
    have hEq : k = n := by omega
    subst hEq
    rfl
  | succ fuel ih =>
    unfold findNLoop
    by_cases hEq : k = n
    · subst hEq
      simp only [hhi, ↓reduceIte]
    · have hlt : k + 1 ≤ n := by omega
      have hge : L_bound (k + 1) ≤ Y := le_trans (L_bound_mono (by omega) hlt) hlo
      have hnotlt : ¬ (Y < L_bound (k + 1)) := Nat.not_lt.mpr hge
      simp only [hnotlt, ↓reduceIte]
      exact ih (by omega) hlt (by omega)

/-- `recoverN Y` recovers the exact dimension `n` for every `Y ∈ [L_n, L_{n+1})` (`n ≥ 1`). -/
theorem recoverN_eq {Y n : ℕ} (hn : 1 ≤ n) (hlo : L_bound n ≤ Y) (hhi : Y < L_bound (n + 1)) :
    recoverN Y = n := by
  unfold recoverN
  have hlog : n ^ 3 ≤ Nat.log 2 Y :=
    le_trans (n_cube_le_log_L_bound n) (Nat.log_mono_right hlo)
  have hle : n ≤ n ^ 3 := Nat.le_self_pow (by omega) n
  exact findNLoop_eq (by omega) hn (by omega) hlo hhi

/-- **Main Theorem (Briquel–Koiran 2009 Open Problem Resolved Affirmatively):**
For EVERY `n : ℕ` (both `n = 0` and all `n ≥ 1`) and EVERY `0/1` matrix
`A : Matrix (Fin n) (Fin n) ℕ`:
1. `σ(A)` is a square `0/1` matrix of dimension `sigmaSize n` (`1` if `n = 0`, `n^3 + n` if `n ≥ 1`);
2. `τ(per*(σ(A))) = per(A)`, where `τ : ℕ → ℕ` depends ONLY on the single integer `per*(σ(A))`.

Combined with `partialPerm_eq_card_matchingSubmatrix` (`#P` membership) and Zankó's (1991)
`#P`-completeness of the `0/1` permanent under many-one reductions, this proves that the `0/1`
partial permanent is `#P`-complete under polynomial-time many-one reductions. -/
theorem briquel_koiran_many_one_reduction {n : ℕ} {A : Matrix (Fin n) (Fin n) ℕ}
    (hA : IsZeroOne A) :
    IsZeroOne (sigmaMatrix A) ∧ tau (partialPerm (sigmaMatrix A)) = per A := by
  refine ⟨sigmaMatrix_isZeroOne hA, ?_⟩
  by_cases hn0 : n = 0
  · subst hn0
    rw [partialPerm_sigmaMatrix_zero A, per_zero A]
    rfl
  · have hn : 1 ≤ n := by omega
    set Y := partialPerm (sigmaMatrix A)
    have hbounds := partialPerm_sigmaMatrix_bounds hn hA
    have hL1 : 3 ≤ L_bound n := by
      have h1 : L_bound 1 = 3 := by decide
      rw [← h1]
      exact L_bound_mono le_rfl hn
    have hY3 : 3 ≤ Y := le_trans hL1 hbounds.1
    have hne2 : Y ≠ 2 := by omega
    have hnotlt3 : ¬ (Y < 3) := by omega
    have hltNext : Y < L_bound (n + 1) :=
      lt_of_le_of_lt hbounds.2 (U_bound_lt_L_bound_succ n hn)
    have hrec : recoverN Y = n := recoverN_eq hn hbounds.1 hltNext
    have hnotgtU : ¬ (U_bound n < Y) := Nat.not_lt.mpr hbounds.2
    unfold tau
    simp only [hne2, hnotlt3, hrec, hnotgtU, ↓reduceIte]
    exact per_eq_cassini_decode hn hA

/-- **Explicit Polynomial Size & Decoding Complexity Bounds (`PROOF.md`, §2):**
1. The output matrix dimension satisfies `sigmaSize n = if n = 0 then 1 else n^3 + n`
   (at most `n^3 + n + 1`, so `O(n^6)` entries).
2. For `n ≥ 1` and `Y = per*(σ(A))`, `n^3 ≤ Nat.log 2 Y` (so the `recoverN` search runs in
   `O(b^{1/3})` iterations on a `b`-bit integer `Y`), and `F_{2n^2+2} ≤ Y` (all arithmetic in
   `τ(Y)` operates on integers of `O(b)` bits). -/
theorem reduction_complexity_bounds {n : ℕ} {A : Matrix (Fin n) (Fin n) ℕ} (hA : IsZeroOne A) :
    sigmaSize n = (if n = 0 then 1 else n ^ 3 + n) ∧
    (1 ≤ n →
      n ^ 3 ≤ Nat.log 2 (partialPerm (sigmaMatrix A)) ∧
      Nat.fib (2 * n ^ 2 + 2) ≤ partialPerm (sigmaMatrix A)) := by
  constructor
  · unfold sigmaSize
    split_ifs with h
    · rfl
    · ring
  · intro hn
    have hlo := (partialPerm_sigmaMatrix_bounds hn hA).1
    refine ⟨le_trans (n_cube_le_log_L_bound n) (Nat.log_mono_right hlo), ?_⟩
    have hfib_le_L : Nat.fib (2 * n ^ 2 + 2) ≤ L_bound n := by
      unfold L_bound
      exact Nat.le_self_pow (by omega) _
    exact le_trans hfib_le_L hlo

/-! ## Section 5: Concrete Sanity Checks -/

private lemma sanity_n0 :
    let A : Matrix (Fin 0) (Fin 0) ℕ := fun i => Fin.elim0 i
    partialPerm (sigmaMatrix A) = 2 ∧ tau (partialPerm (sigmaMatrix A)) = 1 ∧ per A = 1 := by
  intro A
  exact ⟨partialPerm_sigmaMatrix_zero A,
    by rw [partialPerm_sigmaMatrix_zero A]; rfl,
    per_zero A⟩

private lemma sanity_n1_zero :
    let A : Matrix (Fin 1) (Fin 1) ℕ := fun _ _ => 0
    tau (partialPerm (sigmaMatrix A)) = 0 ∧ per A = 0 := by
  intro A
  have hA : IsZeroOne A := fun _ _ => Or.inl rfl
  have hper : per A = 0 := by decide
  exact ⟨by rw [(briquel_koiran_many_one_reduction hA).2, hper], hper⟩

private lemma sanity_n1_one :
    let A : Matrix (Fin 1) (Fin 1) ℕ := fun _ _ => 1
    tau (partialPerm (sigmaMatrix A)) = 1 ∧ per A = 1 := by
  intro A
  have hA : IsZeroOne A := fun _ _ => Or.inr rfl
  have hper : per A = 1 := by decide
  exact ⟨by rw [(briquel_koiran_many_one_reduction hA).2, hper], hper⟩

private lemma sanity_n2_id :
    let A : Matrix (Fin 2) (Fin 2) ℕ := fun i j => if i = j then 1 else 0
    tau (partialPerm (sigmaMatrix A)) = 1 ∧ per A = 1 := by
  intro A
  have hA : IsZeroOne A := fun i j => by by_cases h : i = j <;> simp [A, h]
  have hper : per A = 1 := by decide
  exact ⟨by rw [(briquel_koiran_many_one_reduction hA).2, hper], hper⟩

private lemma sanity_n2_all_ones :
    let A : Matrix (Fin 2) (Fin 2) ℕ := fun _ _ => 1
    tau (partialPerm (sigmaMatrix A)) = 2 ∧ per A = 2 := by
  intro A
  have hA : IsZeroOne A := fun _ _ => Or.inr rfl
  have hper : per A = 2 := by decide
  exact ⟨by rw [(briquel_koiran_many_one_reduction hA).2, hper], hper⟩

private lemma sanity_tau_values :
    tau 2 = 1 ∧ tau 3 = 0 ∧ tau 5 = 1 ∧ tau 7921 = 1 ∧ tau 12817 = 2 := by
  decide

/-! ## Section 6: Axiom Audit -/

#print axioms partialPerm_eq_card_matchingSubmatrix
#print axioms card_pathMatching
#print axioms card_chainMatchClosed_and_open
#print axioms partialPerm_sigmaMatrix_eq
#print axioms partialPerm_sigmaMatrix_bounds
#print axioms U_bound_lt_L_bound_succ
#print axioms cassini_odd_even
#print axioms per_eq_cassini_decode
#print axioms briquel_koiran_many_one_reduction
#print axioms reduction_complexity_bounds

end OpenMath.Briquel2009PartialPermanent
