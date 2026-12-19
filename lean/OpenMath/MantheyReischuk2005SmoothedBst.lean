import Mathlib.Data.Finset.Card
import Mathlib.Data.List.Basic
import Mathlib.Data.Rat.Defs
import Mathlib.GroupTheory.Perm.Fin
import Mathlib.Tactic

/-!
# Manthey–Reischuk (`ECCC TR05-063` Conjecture 9.1 / Rev #2 Conjecture 30 / ISAAC 2005 / TCS 2007)
# Disproof: The Sorted Sequence Is Not the Worst Case for Smoothed BST Height

This file formalizes the disproof from
`targets/manthey-reischuk-tr05-063-sorted-worst-case/PROOF.md` (Report #184), refuting
Conjecture 9.1 (Rev #2 Conjecture 30) from:

> Bodo Manthey and Rüdiger Reischuk, *"Smoothed Analysis of the Height of Binary Search Trees"*,
> `ECCC TR05-063` (June 2005, §9 Conjecture 9.1, p. 30; Rev #2 Sept 2006, Conjecture 30, p. 29) /
> *ISAAC 2005* (`doi:10.1007/11602613_49`) / *Theor. Comput. Sci.* 378(3):483–492, 2007
> (`doi:10.1016/j.tcs.2007.02.035`).

## Main Results Formalized

1. **Exact all-`p ∈ (0, 1)` disproof at minimum length `n = 4` (`manthey_reischuk_n4_disproof`):**
   For `σ_sort = [1, 2, 3, 4]` and `σ* = [1, 4, 2, 3]`:
   - **Partial permutations (`heightPerm`):**
     `heightPerm p σ* - heightPerm p σ_sort = p^2 * (1 - p) * (3 - p) / 6 > 0` for all `p ∈ (0, 1)`.
   - **Partial alterations on `[1/2, 9/2)` (`heightAlterHalf`):**
     `heightAlterHalf p σ* - heightAlterHalf p σ_sort = p * (1 - p) * (2 - p) / 8 > 0` for all `p ∈ (0, 1)`.
   - **Partial alterations on `[0, 5)` (`heightAlterOpen`):**
     `heightAlterOpen p σ* - heightAlterOpen p σ_sort = 2 * p^2 * (1 - p) * (2 - p) / 25 > 0` for all `p ∈ (0, 1)`.
2. **Exact infinite family (`zz n` for all `n ≥ 4`):**
   - `bstHeight (zz n) = n` and `bstHeight (sortSeq n) = n`.
   - **Lemma 1 (`zigzag_swap_sum_diff`):** For every `n ≥ 4`,
     `∑_{i < j} (bstHeight (swap (zz n) i j) - bstHeight (swap (sortSeq n) i j)) = n - 3`,
     yielding `∃ ε > 0, ∀ p ∈ (0, ε), heightPerm p (zz n) > heightPerm p (sortSeq n)`
     (`manthey_reischuk_perm_all_n_ge_four`).
   - **Lemma 2 (`zigzag_single_alter_sum_diff`):** For every `n ≥ 4`, the `k = 1` partial-alteration
     difference at position `i` is `0` for `i ∈ {0, 1}` and `1 / (2 * n)` for `2 ≤ i < n`, summing to
     `(n - 2) / (2 * n) > 0`.
-/

namespace OpenMath.MantheyReischuk2005SmoothedBst

/-! ### 1. Binary Search Tree Height and Order-Isomorphism Invariance -/

/-- Structurally recursive fuel-bounded BST height (kernel-computable for `decide`). -/
def bstHeightFuel : ℕ → List ℚ → ℕ
  | 0, _ => 0
  | _ + 1, [] => 0
  | fuel + 1, x :: xs =>
    1 + max (bstHeightFuel fuel (xs.filter (fun y => decide (y < x))))
            (bstHeightFuel fuel (xs.filter (fun y => decide (x < y))))

/-- Height of the binary search tree formed by inserting the elements of `l : List ℚ` in order
(number of nodes on a longest root-to-leaf path, with `bstHeight [] = 0`, `bstHeight [x] = 1`). -/
def bstHeight (l : List ℚ) : ℕ :=
  bstHeightFuel l.length l

lemma bstHeightFuel_eq_of_le : ∀ (f₁ f₂ : ℕ) (l : List ℚ),
    l.length ≤ f₁ → l.length ≤ f₂ → bstHeightFuel f₁ l = bstHeightFuel f₂ l
  | 0, _, l, h1, _ => by
    have hl : l = [] := List.eq_nil_of_length_eq_zero (Nat.eq_zero_of_le_zero h1)
    subst hl; cases ‹ℕ› <;> rfl
  | _ + 1, 0, l, _, h2 => by
    have hl : l = [] := List.eq_nil_of_length_eq_zero (Nat.eq_zero_of_le_zero h2)
    subst hl; rfl
  | f₁ + 1, f₂ + 1, [], _, _ => rfl
  | f₁ + 1, f₂ + 1, x :: xs, h1, h2 => by
    simp only [bstHeightFuel]
    have hL1 : (xs.filter (fun y => decide (y < x))).length ≤ f₁ :=
      Nat.le_trans (List.length_filter_le _ _) (by simp at h1; omega)
    have hL2 : (xs.filter (fun y => decide (y < x))).length ≤ f₂ :=
      Nat.le_trans (List.length_filter_le _ _) (by simp at h2; omega)
    have hR1 : (xs.filter (fun y => decide (x < y))).length ≤ f₁ :=
      Nat.le_trans (List.length_filter_le _ _) (by simp at h1; omega)
    have hR2 : (xs.filter (fun y => decide (x < y))).length ≤ f₂ :=
      Nat.le_trans (List.length_filter_le _ _) (by simp at h2; omega)
    rw [bstHeightFuel_eq_of_le f₁ f₂ _ hL1 hL2, bstHeightFuel_eq_of_le f₁ f₂ _ hR1 hR2]

lemma bstHeight_nil : bstHeight [] = 0 := rfl

lemma bstHeight_cons (x : ℚ) (xs : List ℚ) :
    bstHeight (x :: xs) =
      1 + max (bstHeight (xs.filter (fun y => decide (y < x))))
              (bstHeight (xs.filter (fun y => decide (x < y)))) := by
  unfold bstHeight
  simp only [List.length_cons, bstHeightFuel]
  rw [bstHeightFuel_eq_of_le xs.length _ _ (List.length_filter_le _ _) le_rfl,
      bstHeightFuel_eq_of_le xs.length _ _ (List.length_filter_le _ _) le_rfl]

lemma bstHeight_singleton (x : ℚ) : bstHeight [x] = 1 := rfl

/-- Order-preserving maps preserve `bstHeight`. -/
lemma bstHeight_map_strictMono (f : ℚ → ℚ) (hf : StrictMono f) (l : List ℚ) :
    bstHeight (l.map f) = bstHeight l := by
  induction hn : l.length using Nat.strong_induction_on generalizing l with
  | ind n ih =>
    cases l with
    | nil => simp [bstHeight_nil]
    | cons x xs =>
      simp only [List.map_cons, bstHeight_cons]
      have hL : (xs.map f).filter (fun y => decide (y < f x)) =
          (xs.filter (fun y => decide (y < x))).map f := by
        rw [List.filter_map]
        congr 1
        refine List.filter_congr fun y _ => ?_
        simp [hf.lt_iff_lt]
      have hR : (xs.map f).filter (fun y => decide (f x < y)) =
          (xs.filter (fun y => decide (x < y))).map f := by
        rw [List.filter_map]
        congr 1
        refine List.filter_congr fun y _ => ?_
        simp [hf.lt_iff_lt]
      rw [hL, hR]
      have hlt1 : (xs.filter (fun y => decide (y < x))).length < n := by
        rw [← hn]; simp only [List.length_cons]
        exact Nat.lt_succ_of_le (List.length_filter_le _ _)
      have hlt2 : (xs.filter (fun y => decide (x < y))).length < n := by
        rw [← hn]; simp only [List.length_cons]
        exact Nat.lt_succ_of_le (List.length_filter_le _ _)
      rw [ih _ hlt1 _ rfl, ih _ hlt2 _ rfl]

/-- Order-reversing maps preserve `bstHeight` (swapping left and right subtrees at every node). -/
lemma bstHeight_map_strictAnti (f : ℚ → ℚ) (hf : StrictAnti f) (l : List ℚ) :
    bstHeight (l.map f) = bstHeight l := by
  induction hn : l.length using Nat.strong_induction_on generalizing l with
  | ind n ih =>
    cases l with
    | nil => simp [bstHeight_nil]
    | cons x xs =>
      simp only [List.map_cons, bstHeight_cons]
      have hL : (xs.map f).filter (fun y => decide (y < f x)) =
          (xs.filter (fun y => decide (x < y))).map f := by
        rw [List.filter_map]
        congr 1
        refine List.filter_congr fun y _ => ?_
        simp [hf.lt_iff_gt]
      have hR : (xs.map f).filter (fun y => decide (f x < y)) =
          (xs.filter (fun y => decide (y < x))).map f := by
        rw [List.filter_map]
        congr 1
        refine List.filter_congr fun y _ => ?_
        simp [hf.lt_iff_gt]
      rw [hL, hR]
      have hlt1 : (xs.filter (fun y => decide (x < y))).length < n := by
        rw [← hn]; simp only [List.length_cons]
        exact Nat.lt_succ_of_le (List.length_filter_le _ _)
      have hlt2 : (xs.filter (fun y => decide (y < x))).length < n := by
        rw [← hn]; simp only [List.length_cons]
        exact Nat.lt_succ_of_le (List.length_filter_le _ _)
      rw [ih _ hlt1 _ rfl, ih _ hlt2 _ rfl, max_comm]

/-! ### 2. Partial Permutations Model (`TR05-063` §3) -/

/-- Apply a permutation `π` of a marked subset `μ ⊆ Fin n` to a sequence `σ : Fin n → ℚ`:
`σ'[i] = σ[π⁻¹(i)]` for `i ∈ μ` and `σ'[i] = σ[i]` for `i ∉ μ`.
(Equivalently, since `π ↦ π⁻¹` is a bijection on `Equiv.Perm μ`, `σ'[i] = σ[π i]` for `i ∈ μ`.) -/
def applyPartialPerm {n : ℕ} (σ : Fin n → ℚ) (μ : Finset (Fin n)) (π : Equiv.Perm {i // i ∈ μ}) :
    List ℚ :=
  (List.finRange n).map fun i => if hi : i ∈ μ then σ (π ⟨i, hi⟩).1 else σ i

/-- Expected BST height conditioned on a fixed marked subset `μ ⊆ Fin n` under partial permutation. -/
noncomputable def expHeightPermSubset {n : ℕ} (σ : Fin n → ℚ) (μ : Finset (Fin n)) : ℝ :=
  (∑ π : Equiv.Perm {i // i ∈ μ}, (bstHeight (applyPartialPerm σ μ π) : ℝ)) /
    ((Nat.factorial μ.card : ℕ) : ℝ)

/-- Expected BST height under `p`-partial permutation (`TR05-063` §3):
`height-perm_p(σ) = ∑_{μ ⊆ Fin n} p^|μ| (1 - p)^(n - |μ|) E[height(Π(σ, μ))]`. -/
noncomputable def heightPerm {n : ℕ} (p : ℝ) (σ : Fin n → ℚ) : ℝ :=
  ∑ μ : Finset (Fin n),
    p ^ μ.card * (1 - p) ^ (n - μ.card) * expHeightPermSubset σ μ

/-- Coefficient `C_k^{perm}(σ) = ∑_{|μ| = k} E[height(Π(σ, μ))]`. -/
noncomputable def permCoeff {n : ℕ} (σ : Fin n → ℚ) (k : ℕ) : ℝ :=
  ∑ μ ∈ (Finset.univ : Finset (Finset (Fin n))).filter (fun μ => μ.card = k),
    expHeightPermSubset σ μ

lemma heightPerm_eq_sum_coeffs {n : ℕ} (p : ℝ) (σ : Fin n → ℚ) :
    heightPerm p σ = ∑ k ∈ Finset.range (n + 1), p ^ k * (1 - p) ^ (n - k) * permCoeff σ k := by
  unfold heightPerm permCoeff
  have hmaps : ∀ μ ∈ (Finset.univ : Finset (Finset (Fin n))), μ.card ∈ Finset.range (n + 1) := by
    intro μ _
    simp only [Finset.mem_range]
    have hle : μ.card ≤ n := by
      calc μ.card ≤ (Finset.univ : Finset (Fin n)).card := Finset.card_le_univ μ
        _ = n := by simp
    omega
  rw [← Finset.sum_fiberwise_of_maps_to hmaps]
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun μ hμ => ?_
  have hk : μ.card = k := (Finset.mem_filter.mp hμ).2
  rw [hk]

/-- Swap two entries `i, j` of `σ : Fin n → ℚ`. -/
def swapSeq {n : ℕ} (σ : Fin n → ℚ) (i j : Fin n) : List ℚ :=
  (List.finRange n).map (σ ∘ Equiv.swap i j)

/-! ### 3. Partial Alterations Model (`TR05-063` Rev #2 §3.2) -/

/-- Exact piecewise-constant integration formula for `E[height(alter(σ, μ))]` when the `k = |μ|`
marked entries of a permutation `σ : Fin n → ℚ` (taking values in `{1, …, n}`) are replaced i.i.d.
from `Uniform[lo, hi)` (`lo < 1` and `n < hi`):
Given the sorted unmarked values `u_0 < u_1 < … < u_{m-1}` (`m = n - k`), they partition
`[lo, hi)` into `m + 1` open gaps `I_0 = (lo, u_0), I_1 = (u_0, u_1), …, I_m = (u_{m-1}, hi)` of
lengths `L_0, …, L_m` summing to `hi - lo`. Each assignment `g : Fin k → Fin (m + 1)` of marked
positions to gaps has probability `(∏_r L_{g r}) / (hi - lo)^k`, and conditioned on `g`, the
relative order among the `k` fresh values is a uniform random permutation `π ∈ S_k` (breaking ties
within each gap uniformly and independently!). Since `bstHeight` depends only on the total order,
assigning the `r`-th marked position the deterministic value `gapMid g r + (π r) / (k + 1)` inside
its gap produces the exact same BST height for EVERY `(g, π)`! -/
def sortedUnmarked {n : ℕ} (σ : Fin n → ℚ) (μ : Finset (Fin n)) : List ℚ :=
  ((List.finRange n).filter (fun i => decide (i ∉ μ))).map σ |>.mergeSort (· ≤ ·)

/-- Gap endpoints `b_0 = lo, b_1 = u_0, …, b_m = u_{m-1}, b_{m+1} = hi` for unmarked values `u`. -/
def gapBounds (lo hi : ℚ) (u : List ℚ) : List ℚ :=
  lo :: u ++ [hi]

/-- Length of gap `j` (`0 ≤ j ≤ u.length`). -/
def gapLen (lo hi : ℚ) (u : List ℚ) (j : ℕ) : ℚ :=
  let b := gapBounds lo hi u
  b.getD (j + 1) hi - b.getD j lo

/-- Representative strictly-ordered value in gap `j` with tie-break rank `r < k` (`k = |μ|`). -/
def gapVal (lo hi : ℚ) (u : List ℚ) (k : ℕ) (j r : ℕ) : ℚ :=
  let b := gapBounds lo hi u
  b.getD j lo + ((r + 1 : ℕ) : ℚ) / ((k + 1 : ℕ) : ℚ) * (b.getD (j + 1) hi - b.getD j lo)

/-- Structurally recursive insertion sort on `List ℚ` (100% kernel-computable for `decide`). -/
def insertQ (x : ℚ) : List ℚ → List ℚ
  | [] => [x]
  | y :: ys => if x ≤ y then x :: y :: ys else y :: insertQ x ys

def insertSortQ : List ℚ → List ℚ
  | [] => []
  | x :: xs => insertQ x (insertSortQ xs)

/-- Structurally recursive permutations of a list (insert `x` at every position). -/
def insertEverywhere {α : Type*} (x : α) : List α → List (List α)
  | [] => [[x]]
  | y :: ys => (x :: y :: ys) :: (insertEverywhere x ys).map (y :: ·)

def listPerms {α : Type*} : List α → List (List α)
  | [] => [[]]
  | x :: xs => (listPerms xs).flatMap (insertEverywhere x)

/-- All length-`k` tuples with entries in `{0, …, b - 1}` (computable list for exact rational integration). -/
def allTuples : ℕ → ℕ → List (List ℕ)
  | 0, _ => [[]]
  | k + 1, b => (List.range b).flatMap fun x => (allTuples k b).map (x :: ·)

/-- Exact conditional expected BST height under partial alteration of subset `μ` with fresh values
drawn i.i.d. from `Uniform[lo, hi)` (exact rational sum over all `(m+1)^k` gap assignments and
all `k!` relative tie-break orderings within gaps). -/
def expHeightAlterSubsetList {n : ℕ} (lo hi : ℚ) (σ : Fin n → ℚ) (markedList : List (Fin n)) : ℚ :=
  let u := insertSortQ (((List.finRange n).filter (fun i => decide (i ∉ markedList))).map σ)
  let m := u.length
  let k := markedList.length
  let totalWeight := (hi - lo) ^ k * (Nat.factorial k : ℚ)
  let perms := listPerms (List.range k)
  let numSum : ℚ :=
    ((allTuples k (m + 1)).map fun g =>
      let w : ℚ := (g.map (gapLen lo hi u)).prod
      let hsum : ℚ := (perms.map fun π =>
        (bstHeight ((List.finRange n).map fun i =>
          match markedList.idxOf? i with
          | none => σ i
          | some pos => gapVal lo hi u k (g.getD pos 0) (π.getD pos 0)) : ℚ)).sum
      w * hsum).sum
  numSum / totalWeight

def expHeightAlterSubsetQ {n : ℕ} (lo hi : ℚ) (σ : Fin n → ℚ) (μ : Finset (Fin n)) : ℚ :=
  expHeightAlterSubsetList lo hi σ ((List.finRange n).filter (fun i => decide (i ∈ μ)))

/-- Expected BST height under `p`-partial alteration with fresh values in `Uniform[lo, hi)`. -/
noncomputable def heightAlter {n : ℕ} (lo hi : ℚ) (p : ℝ) (σ : Fin n → ℚ) : ℝ :=
  ∑ μ : Finset (Fin n),
    p ^ μ.card * (1 - p) ^ (n - μ.card) * (expHeightAlterSubsetQ lo hi σ μ : ℝ)

/-! ### 4. Exact All-`p ∈ (0, 1)` Disproof at Minimum Length `n = 4` (`PROOF.md` §2) -/

/-- The sorted sequence `σ_sort^4 = (1, 2, 3, 4)`. -/
def sort4 : Fin 4 → ℚ
  | 0 => 1
  | 1 => 2
  | 2 => 3
  | 3 => 4

/-- The zigzag counterexample `σ* = (1, 4, 2, 3)`. -/
def zig4 : Fin 4 → ℚ
  | 0 => 1
  | 1 => 4
  | 2 => 2
  | 3 => 3

/-- Exact rational coefficient `C_k^{alter}(σ)` for concrete `n = 4` verification. -/
def alterCoeffQ {n : ℕ} (lo hi : ℚ) (σ : Fin n → ℚ) (k : ℕ) : ℚ :=
  ∑ μ ∈ (Finset.univ : Finset (Finset (Fin n))).filter (fun μ => μ.card = k),
    expHeightAlterSubsetQ lo hi σ μ

lemma heightAlter_eq_sum_coeffs {n : ℕ} (lo hi : ℚ) (p : ℝ) (σ : Fin n → ℚ) :
    heightAlter lo hi p σ =
      ∑ k ∈ Finset.range (n + 1), p ^ k * (1 - p) ^ (n - k) * (alterCoeffQ lo hi σ k : ℝ) := by
  unfold heightAlter alterCoeffQ
  have hmaps : ∀ μ ∈ (Finset.univ : Finset (Finset (Fin n))), μ.card ∈ Finset.range (n + 1) := by
    intro μ _; simp only [Finset.mem_range]
    have hle : μ.card ≤ n := by
      calc μ.card ≤ (Finset.univ : Finset (Fin n)).card := Finset.card_le_univ μ
        _ = n := by simp
    omega
  rw [← Finset.sum_fiberwise_of_maps_to hmaps]
  refine Finset.sum_congr rfl fun k _ => ?_
  push_cast
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun μ hμ => ?_
  have hk : μ.card = k := (Finset.mem_filter.mp hμ).2
  rw [hk]

-- Explicit enumeration of the `k`-element subsets of `Fin 4` (for fast kernel `decide`!)
private def subsets4 : ℕ → List (List (Fin 4))
  | 0 => [[]]
  | 1 => [[0], [1], [2], [3]]
  | 2 => [[0, 1], [0, 2], [0, 3], [1, 2], [1, 3], [2, 3]]
  | 3 => [[0, 1, 2], [0, 1, 3], [0, 2, 3], [1, 2, 3]]
  | 4 => [[0, 1, 2, 3]]
  | _ => []

private lemma alterCoeffQ_fin4_eq (lo hi : ℚ) (σ : Fin 4 → ℚ) (k : ℕ) (hk : k ≤ 4) :
    alterCoeffQ lo hi σ k = ((subsets4 k).map (expHeightAlterSubsetList lo hi σ)).sum := by
  -- Evaluate `Finset.filter (·.card = k) Finset.univ` explicitly for `k = 0..4`!
  unfold alterCoeffQ expHeightAlterSubsetQ
  have hcard : ∀ (s : List (Fin 4)), (s.toFinset).card = s.length →
      (List.finRange 4).filter (fun i => decide (i ∈ s.toFinset)) = s →
      expHeightAlterSubsetList lo hi σ ((List.finRange 4).filter (fun i => decide (i ∈ s.toFinset))) =
      expHeightAlterSubsetList lo hi σ s := fun s _ h => by rw [h]
  interval_cases k
  · have hf : (Finset.univ : Finset (Finset (Fin 4))).filter (fun μ => μ.card = 0) = {∅} := by decide
    rw [hf, Finset.sum_singleton]
    have h0 : (List.finRange 4).filter (fun i => decide (i ∈ (∅ : Finset (Fin 4)))) = [] := by decide
    simp [subsets4, h0]
  · have hf : (Finset.univ : Finset (Finset (Fin 4))).filter (fun μ => μ.card = 1) =
        {{0}, {1}, {2}, {3}} := by decide
    rw [hf, Finset.sum_insert (by decide), Finset.sum_insert (by decide),
      Finset.sum_pair (by decide)]
    rw [show (List.finRange 4).filter (fun i => decide (i ∈ ({0} : Finset (Fin 4)))) = [0] by decide,
        show (List.finRange 4).filter (fun i => decide (i ∈ ({1} : Finset (Fin 4)))) = [1] by decide,
        show (List.finRange 4).filter (fun i => decide (i ∈ ({2} : Finset (Fin 4)))) = [2] by decide,
        show (List.finRange 4).filter (fun i => decide (i ∈ ({3} : Finset (Fin 4)))) = [3] by decide]
    simp [subsets4]
  · have hf : (Finset.univ : Finset (Finset (Fin 4))).filter (fun μ => μ.card = 2) =
        {{0, 1}, {0, 2}, {0, 3}, {1, 2}, {1, 3}, {2, 3}} := by decide
    rw [hf, Finset.sum_insert (by decide), Finset.sum_insert (by decide),
      Finset.sum_insert (by decide), Finset.sum_insert (by decide), Finset.sum_pair (by decide)]
    rw [show (List.finRange 4).filter (fun i => decide (i ∈ ({0, 1} : Finset (Fin 4)))) = [0, 1] by decide,
        show (List.finRange 4).filter (fun i => decide (i ∈ ({0, 2} : Finset (Fin 4)))) = [0, 2] by decide,
        show (List.finRange 4).filter (fun i => decide (i ∈ ({0, 3} : Finset (Fin 4)))) = [0, 3] by decide,
        show (List.finRange 4).filter (fun i => decide (i ∈ ({1, 2} : Finset (Fin 4)))) = [1, 2] by decide,
        show (List.finRange 4).filter (fun i => decide (i ∈ ({1, 3} : Finset (Fin 4)))) = [1, 3] by decide,
        show (List.finRange 4).filter (fun i => decide (i ∈ ({2, 3} : Finset (Fin 4)))) = [2, 3] by decide]
    simp [subsets4]
  · have hf : (Finset.univ : Finset (Finset (Fin 4))).filter (fun μ => μ.card = 3) =
        {{0, 1, 2}, {0, 1, 3}, {0, 2, 3}, {1, 2, 3}} := by decide
    rw [hf, Finset.sum_insert (by decide), Finset.sum_insert (by decide),
      Finset.sum_pair (by decide)]
    rw [show (List.finRange 4).filter (fun i => decide (i ∈ ({0, 1, 2} : Finset (Fin 4)))) = [0, 1, 2] by decide,
        show (List.finRange 4).filter (fun i => decide (i ∈ ({0, 1, 3} : Finset (Fin 4)))) = [0, 1, 3] by decide,
        show (List.finRange 4).filter (fun i => decide (i ∈ ({0, 2, 3} : Finset (Fin 4)))) = [0, 2, 3] by decide,
        show (List.finRange 4).filter (fun i => decide (i ∈ ({1, 2, 3} : Finset (Fin 4)))) = [1, 2, 3] by decide]
    simp [subsets4]
  · have hf : (Finset.univ : Finset (Finset (Fin 4))).filter (fun μ => μ.card = 4) =
        {{0, 1, 2, 3}} := by decide
    rw [hf, Finset.sum_singleton]
    have h4 : (List.finRange 4).filter (fun i => decide (i ∈ ({0, 1, 2, 3} : Finset (Fin 4)))) = [0, 1, 2, 3] := by decide
    rw [h4]; simp [subsets4]

/-- Pure-integer structurally recursive BST height (1000x faster in `decide` than `ℚ`). -/
def bstHeightIntFuel : ℕ → List ℤ → ℕ
  | 0, _ => 0
  | _ + 1, [] => 0
  | fuel + 1, x :: xs =>
    1 + max (bstHeightIntFuel fuel (xs.filter (fun y => decide (y < x))))
            (bstHeightIntFuel fuel (xs.filter (fun y => decide (x < y))))

def bstHeightInt (l : List ℤ) : ℕ := bstHeightIntFuel l.length l

lemma bstHeight_map_intCast (l : List ℤ) :
    bstHeight (l.map (Int.cast : ℤ → ℚ)) = bstHeightInt l := by
  have hgen : ∀ (f : ℕ) (xs : List ℤ),
      bstHeightFuel f (xs.map (Int.cast : ℤ → ℚ)) = bstHeightIntFuel f xs := by
    intro f; induction f with
    | zero => intro _; rfl
    | succ f ih =>
      intro xs; cases xs with
      | nil => rfl
      | cons x xs =>
        simp only [List.map_cons, bstHeightFuel, bstHeightIntFuel]
        have hL : (xs.map (Int.cast : ℤ → ℚ)).filter (fun y => decide (y < (x : ℚ))) =
            (xs.filter (fun y => decide (y < x))).map (Int.cast : ℤ → ℚ) := by
          rw [List.filter_map]; congr 1; refine List.filter_congr fun y _ => by simp
        have hR : (xs.map (Int.cast : ℤ → ℚ)).filter (fun y => decide ((x : ℚ) < y)) =
            (xs.filter (fun y => decide (x < y))).map (Int.cast : ℤ → ℚ) := by
          rw [List.filter_map]; congr 1; refine List.filter_congr fun y _ => by simp
        rw [hL, hR, ih, ih]
  unfold bstHeight bstHeightInt
  rw [List.length_map]
  exact hgen l.length l

/-- Pure-integer insertion sort on `List ℤ`. -/
def insertZ (x : ℤ) : List ℤ → List ℤ
  | [] => [x]
  | y :: ys => if x ≤ y then x :: y :: ys else y :: insertZ x ys

def insertSortZ : List ℤ → List ℤ
  | [] => []
  | x :: xs => insertZ x (insertSortZ xs)

private lemma insertSortQ_map_div2 (l : List ℤ) :
    insertSortQ (l.map (fun z : ℤ => (z : ℚ) / 2)) = (insertSortZ l).map (fun z : ℤ => (z : ℚ) / 2) := by
  have hins : ∀ (x : ℤ) (ys : List ℤ),
      insertQ ((x : ℚ) / 2) (ys.map (fun z : ℤ => (z : ℚ) / 2)) =
      (insertZ x ys).map (fun z : ℤ => (z : ℚ) / 2) := by
    intro x ys; induction ys with
    | nil => rfl
    | cons y ys ih =>
      simp only [List.map_cons, insertQ, insertZ]
      have hle : ((x : ℚ) / 2 ≤ (y : ℚ) / 2) ↔ x ≤ y := by
        constructor
        · intro h; exact_mod_cast (by linarith : (x : ℚ) ≤ (y : ℚ))
        · intro h; have hq : (x : ℚ) ≤ (y : ℚ) := Int.cast_le.mpr h; linarith
      by_cases h : x ≤ y
      · simp [h, hle.mpr h]
      · simp [h, mt hle.mp h, ih]
  induction l with
  | nil => rfl
  | cons x xs ih => simp only [List.map_cons, insertSortQ, insertSortZ, ih, hins]

/-- Pure-integer numerator of `expHeightAlterSubsetList (lo2 / 2) (hi2 / 2) (fun i => σ2 i / 2) markedList`
over common denominator `(hi2 - lo2)^k * k!`. Zero `ℚ` arithmetic inside `decide`! -/
def expHeightAlterIntNum {n : ℕ} (lo2 hi2 : ℤ) (σ2 : Fin n → ℤ) (markedList : List (Fin n)) : ℤ :=
  let u2 := insertSortZ (((List.finRange n).filter (fun i => decide (i ∉ markedList))).map σ2)
  let m := u2.length
  let k := markedList.length
  let perms := listPerms (List.range k)
  let gapLen2 (g : ℕ) : ℤ :=
    (if g < m then u2.getD g hi2 else hi2) - (if g = 0 then lo2 else u2.getD (g - 1) lo2)
  let gapValScaled (g r : ℕ) : ℤ :=
    let a := if g = 0 then lo2 else u2.getD (g - 1) lo2
    let b := if g < m then u2.getD g hi2 else hi2
    (k + 1 : ℤ) * a + (b - a) * (r + 1 : ℤ)
  ((allTuples k (m + 1)).map fun g =>
    let w2 : ℤ := (g.map gapLen2).prod
    let hsum : ℤ := (perms.map fun π =>
      (bstHeightInt ((List.finRange n).map fun i =>
        match markedList.idxOf? i with
        | none => (k + 1 : ℤ) * σ2 i
        | some pos => gapValScaled (g.getD pos 0) (π.getD pos 0)) : ℤ)).sum
    w2 * hsum).sum

private lemma expHeightAlterSubsetList_eq_int {n : ℕ} (lo2 hi2 : ℤ) (σ2 : Fin n → ℤ)
    (markedList : List (Fin n)) :
    expHeightAlterSubsetList ((lo2 : ℚ) / 2) ((hi2 : ℚ) / 2) (fun i => (σ2 i : ℚ) / 2) markedList =
      (expHeightAlterIntNum lo2 hi2 σ2 markedList : ℚ) /
        (((hi2 - lo2 : ℤ) : ℚ) ^ markedList.length * (Nat.factorial markedList.length : ℚ)) := by
  unfold expHeightAlterSubsetList expHeightAlterIntNum
  set filt := (List.finRange n).filter (fun i => decide (i ∉ markedList))
  set u2 := insertSortZ (filt.map σ2)
  have hu_eq : insertSortQ (filt.map (fun i => (σ2 i : ℚ) / 2)) = u2.map (fun z : ℤ => (z : ℚ) / 2) := by
    have hcomp : filt.map (fun i => (σ2 i : ℚ) / 2) = (filt.map σ2).map (fun z : ℤ => (z : ℚ) / 2) := by
      rw [List.map_map]; rfl
    rw [hcomp, insertSortQ_map_div2]
  rw [hu_eq]
  set k := markedList.length
  set m := u2.length
  have hm_len : (u2.map (fun z : ℤ => (z : ℚ) / 2)).length = m := List.length_map ..
  dsimp only
  rw [hm_len]
  have hgetD : ∀ (idx : ℕ) (d : ℤ),
      (u2.map (fun z : ℤ => (z : ℚ) / 2)).getD idx ((d : ℚ) / 2) = ((u2.getD idx d : ℤ) : ℚ) / 2 := by
    intro idx d
    simp only [List.getD, List.getElem?_map]
    cases u2[idx]? <;> rfl
  have hgb_lo : ∀ g : ℕ, g ≤ m →
      (gapBounds ((lo2 : ℚ) / 2) ((hi2 : ℚ) / 2) (u2.map (fun z : ℤ => (z : ℚ) / 2))).getD g ((lo2 : ℚ) / 2) =
      ((if g = 0 then lo2 else u2.getD (g - 1) lo2 : ℤ) : ℚ) / 2 := by
    intro g hg; unfold gapBounds
    cases g with
    | zero => simp [List.getD]
    | succ g' =>
      have hlt : g' < (u2.map (fun z : ℤ => (z : ℚ) / 2)).length := by rw [hm_len]; omega
      simp only [Nat.succ_ne_zero, ↓reduceIte, Nat.add_sub_cancel, List.getD, List.cons_append,
        List.getElem?_cons_succ, List.getElem?_append_left hlt, List.getElem?_map]
      cases u2[g']? <;> rfl
  have hgb_hi : ∀ g : ℕ, g ≤ m →
      (gapBounds ((lo2 : ℚ) / 2) ((hi2 : ℚ) / 2) (u2.map (fun z : ℤ => (z : ℚ) / 2))).getD (g + 1) ((hi2 : ℚ) / 2) =
      ((if g < m then u2.getD g hi2 else hi2 : ℤ) : ℚ) / 2 := by
    intro g hg; unfold gapBounds
    by_cases hlt : g < m
    · have hlt' : g < (u2.map (fun z : ℤ => (z : ℚ) / 2)).length := by rw [hm_len]; exact hlt
      simp only [hlt, ↓reduceIte, List.getD, List.cons_append, List.getElem?_cons_succ,
        List.getElem?_append_left hlt', List.getElem?_map]
      cases u2[g]? <;> rfl
    · have hge : g = m := by omega
      subst hge
      have hlen_eq : (u2.map (fun z : ℤ => (z : ℚ) / 2)).length = m := hm_len
      simp only [lt_irrefl, ↓reduceIte, List.getD, List.cons_append, List.getElem?_cons_succ,
        List.getElem?_append_right (le_of_eq hlen_eq), hlen_eq, Nat.sub_self, List.getElem?_cons_zero,
        Option.getD_some]
  have hgapLen : ∀ g : ℕ, g ≤ m →
      gapLen ((lo2 : ℚ) / 2) ((hi2 : ℚ) / 2) (u2.map (fun z : ℤ => (z : ℚ) / 2)) g =
      (((if g < m then u2.getD g hi2 else hi2) - (if g = 0 then lo2 else u2.getD (g - 1) lo2) : ℤ) : ℚ) / 2 := by
    intro g hg; unfold gapLen; dsimp only
    rw [hgb_hi g hg, hgb_lo g hg]
    push_cast; ring
  have hbst_eq : ∀ (g π : List ℕ), (∀ x ∈ g, x ≤ m) →
      bstHeight ((List.finRange n).map fun i =>
        match markedList.idxOf? i with
        | none => (σ2 i : ℚ) / 2
        | some pos => gapVal ((lo2 : ℚ) / 2) ((hi2 : ℚ) / 2)
            (u2.map (fun z : ℤ => (z : ℚ) / 2)) k (g.getD pos 0) (π.getD pos 0)) =
      bstHeightInt ((List.finRange n).map fun i =>
        match markedList.idxOf? i with
        | none => (k + 1 : ℤ) * σ2 i
        | some pos =>
          let a := if g.getD pos 0 = 0 then lo2 else u2.getD (g.getD pos 0 - 1) lo2
          let b := if g.getD pos 0 < m then u2.getD (g.getD pos 0) hi2 else hi2
          (k + 1 : ℤ) * a + (b - a) * (π.getD pos 0 + 1 : ℤ)) := by
    intro g π hg_le
    let scale : ℚ → ℚ := fun q => (2 * (k + 1 : ℕ) : ℚ) * q
    have hsc_mono : StrictMono scale := fun x y hxy => mul_lt_mul_of_pos_left hxy (by positivity)
    rw [← bstHeight_map_strictMono scale hsc_mono, ← bstHeight_map_intCast]
    congr 1
    rw [List.map_map, List.map_map]
    refine List.map_congr_left fun i _ => ?_
    simp only [Function.comp_apply]
    cases hidx : markedList.idxOf? i with
    | none => simp only [scale]; push_cast; ring
    | some pos =>
      have hgle : g.getD pos 0 ≤ m := by
        simp only [List.getD]
        cases hget : g[pos]? with
        | none => exact Nat.zero_le m
        | some val => exact hg_le val (List.mem_of_getElem? hget)
      simp only [scale, gapVal]
      rw [hgb_lo _ hgle, hgb_hi _ hgle]
      have hnz : ((k : ℚ) + 1) ≠ 0 := by positivity
      push_cast; field_simp [hnz]
  -- Track `allTuples` length `k` AND element bound `< b` so `g.getD pos 0 ≤ m`!
  have hall_len : ∀ (r b : ℕ) (g : List ℕ), g ∈ allTuples r b → g.length = r ∧ ∀ x ∈ g, x < b := by
    intro r; induction r with
    | zero => intro b g hg; simp [allTuples] at hg; subst hg; exact ⟨rfl, fun _ h => by simp at h⟩
    | succ r ih =>
      intro b g hg; simp only [allTuples, List.mem_flatMap, List.mem_map, List.mem_range] at hg
      obtain ⟨x, hx, g', hg', rfl⟩ := hg
      obtain ⟨hl, hb⟩ := ih b g' hg'
      exact ⟨by simp [hl], fun y hy => by rcases List.mem_cons.mp hy with rfl | hy'; exact hx; exact hb y hy'⟩
  have hprod_div2 : ∀ (l : List ℕ) (f : ℕ → ℤ),
      (l.map fun x => (f x : ℚ) / 2).prod = ((l.map f).prod : ℚ) / (2 : ℚ) ^ l.length := by
    intro l f; induction l with
    | nil => simp
    | cons x xs ih => simp only [List.map_cons, List.prod_cons, List.length_cons, ih, pow_succ, Int.cast_mul]; ring
  have hnum_eq :
      ((allTuples k (m + 1)).map fun g =>
        (g.map (gapLen ((lo2 : ℚ) / 2) ((hi2 : ℚ) / 2) (u2.map (fun z : ℤ => (z : ℚ) / 2)))).prod *
        ((listPerms (List.range k)).map fun π =>
          (bstHeight ((List.finRange n).map fun i =>
            match markedList.idxOf? i with
            | none => (σ2 i : ℚ) / 2
            | some pos => gapVal ((lo2 : ℚ) / 2) ((hi2 : ℚ) / 2)
                (u2.map (fun z : ℤ => (z : ℚ) / 2)) k (g.getD pos 0) (π.getD pos 0)) : ℚ)).sum).sum =
      (((allTuples k (m + 1)).map fun g =>
        (g.map fun g0 => (if g0 < m then u2.getD g0 hi2 else hi2) -
          (if g0 = 0 then lo2 else u2.getD (g0 - 1) lo2)).prod *
        ((listPerms (List.range k)).map fun π =>
          (bstHeightInt ((List.finRange n).map fun i =>
            match markedList.idxOf? i with
            | none => (k + 1 : ℤ) * σ2 i
            | some pos =>
              let a := if g.getD pos 0 = 0 then lo2 else u2.getD (g.getD pos 0 - 1) lo2
              let b := if g.getD pos 0 < m then u2.getD (g.getD pos 0) hi2 else hi2
              (k + 1 : ℤ) * a + (b - a) * (π.getD pos 0 + 1 : ℤ)) : ℤ)).sum).sum : ℚ) / (2 : ℚ) ^ k := by
    have hsum_div : ∀ (L : List (List ℕ)) (f : List ℕ → ℤ),
        (L.map fun g => (f g : ℚ) / (2 : ℚ) ^ k).sum = ((L.map f).sum : ℚ) / (2 : ℚ) ^ k := by
      intro L f; induction L with
      | nil => simp
      | cons g gs ih => simp only [List.map_cons, List.sum_cons, ih, Int.cast_add]; ring
    rw [← hsum_div]
    congr 1
    refine List.map_congr_left fun g hg => ?_
    have ⟨hgl, hgb⟩ := hall_len k (m + 1) g hg
    have hgb_le : ∀ x ∈ g, x ≤ m := fun x hx => Nat.lt_succ_iff.mp (hgb x hx)
    have h1 : (g.map (gapLen ((lo2 : ℚ) / 2) ((hi2 : ℚ) / 2) (u2.map (fun z : ℤ => (z : ℚ) / 2)))).prod =
        ((g.map fun g0 => (if g0 < m then u2.getD g0 hi2 else hi2) -
          (if g0 = 0 then lo2 else u2.getD (g0 - 1) lo2)).prod : ℚ) / (2 : ℚ) ^ k := by
      have hm1 : g.map (gapLen ((lo2 : ℚ) / 2) ((hi2 : ℚ) / 2) (u2.map (fun z : ℤ => (z : ℚ) / 2))) =
          g.map (fun g0 => (((if g0 < m then u2.getD g0 hi2 else hi2) -
            (if g0 = 0 then lo2 else u2.getD (g0 - 1) lo2) : ℤ) : ℚ) / 2) :=
        List.map_congr_left fun x hx => hgapLen x (hgb_le x hx)
      rw [hm1, hprod_div2, hgl]
    have h2 : ((listPerms (List.range k)).map fun π =>
        (bstHeight ((List.finRange n).map fun i =>
          match markedList.idxOf? i with
          | none => (σ2 i : ℚ) / 2
          | some pos => gapVal ((lo2 : ℚ) / 2) ((hi2 : ℚ) / 2)
              (u2.map (fun z : ℤ => (z : ℚ) / 2)) k (g.getD pos 0) (π.getD pos 0)) : ℚ)).sum =
        (((listPerms (List.range k)).map fun π =>
          (bstHeightInt ((List.finRange n).map fun i =>
            match markedList.idxOf? i with
            | none => (k + 1 : ℤ) * σ2 i
            | some pos =>
              let a := if g.getD pos 0 = 0 then lo2 else u2.getD (g.getD pos 0 - 1) lo2
              let b := if g.getD pos 0 < m then u2.getD (g.getD pos 0) hi2 else hi2
              (k + 1 : ℤ) * a + (b - a) * (π.getD pos 0 + 1 : ℤ)) : ℤ)).sum : ℚ) := by
      have hcast : ∀ (L : List (List ℕ)) (f : List ℕ → ℕ),
          (L.map fun π => (f π : ℚ)).sum = (((L.map fun π => (f π : ℤ)).sum : ℤ) : ℚ) := by
        intro L f; induction L with | nil => simp | cons x xs ih => simp [ih]
      rw [hcast]
      congr 2; refine List.map_congr_left fun π _ => congrArg Nat.cast (hbst_eq g π hgb_le)
    rw [h1, h2, Int.cast_mul]
    ring
  rw [hnum_eq]
  have hden : (((hi2 : ℚ) / 2 - (lo2 : ℚ) / 2) ^ k * (Nat.factorial k : ℚ)) =
      (((hi2 - lo2 : ℤ) : ℚ) ^ k * (Nat.factorial k : ℚ)) / (2 : ℚ) ^ k := by
    have : (hi2 : ℚ) / 2 - (lo2 : ℚ) / 2 = ((hi2 - lo2 : ℤ) : ℚ) / 2 := by push_cast; ring
    rw [this, div_pow]; ring
  rw [hden, div_div_div_cancel_right₀ (by positivity : (2 : ℚ) ^ k ≠ 0)]

private def sort4_2 : Fin 4 → ℤ | 0 => 2 | 1 => 4 | 2 => 6 | 3 => 8
private def zig4_2 : Fin 4 → ℤ | 0 => 2 | 1 => 8 | 2 => 4 | 3 => 6

private lemma sort4_eq_div2 : sort4 = fun i => (sort4_2 i : ℚ) / 2 := by
  funext i; fin_cases i <;> norm_num [sort4, sort4_2]
private lemma zig4_eq_div2 : zig4 = fun i => (zig4_2 i : ℚ) / 2 := by
  funext i; fin_cases i <;> norm_num [zig4, zig4_2]

-- Exact kernel-verified rational alteration coefficients at `n = 4` (`PROOF.md` §2.2),
-- evaluated via pure-integer `expHeightAlterIntNum` (`0.1s` total in Lean kernel)!
private lemma alterCoeffQ_fin4_int (lo2 hi2 : ℤ) (σ2 : Fin 4 → ℤ) (k : ℕ) (hk : k ≤ 4) :
    alterCoeffQ ((lo2 : ℚ) / 2) ((hi2 : ℚ) / 2) (fun i => (σ2 i : ℚ) / 2) k =
      (((subsets4 k).map (expHeightAlterIntNum lo2 hi2 σ2)).sum : ℚ) /
        (((hi2 - lo2 : ℤ) : ℚ) ^ k * (Nat.factorial k : ℚ)) := by
  rw [alterCoeffQ_fin4_eq _ _ _ k hk]
  have hlen : ∀ s ∈ subsets4 k, s.length = k := by
    interval_cases k <;> decide
  have hsum : ∀ (L : List (List (Fin 4))), (∀ s ∈ L, s.length = k) →
      (L.map (expHeightAlterSubsetList ((lo2 : ℚ) / 2) ((hi2 : ℚ) / 2) (fun i => (σ2 i : ℚ) / 2))).sum =
      ((L.map (expHeightAlterIntNum lo2 hi2 σ2)).sum : ℚ) /
        (((hi2 - lo2 : ℤ) : ℚ) ^ k * (Nat.factorial k : ℚ)) := by
    intro L hL; induction L with
    | nil => simp
    | cons s ss ih =>
      have hs : s.length = k := hL s List.mem_cons_self
      simp only [List.map_cons, List.sum_cons, Int.cast_add,
        expHeightAlterSubsetList_eq_int, hs, ih (fun t ht => hL t (List.mem_cons_of_mem _ ht))]
      ring
  exact hsum (subsets4 k) hlen

private lemma alterHalf_sort4_0 : alterCoeffQ (1 / 2) (9 / 2) sort4 0 = 4 := by
  rw [sort4_eq_div2, show (1 / 2 : ℚ) = ((1 : ℤ) : ℚ) / 2 by norm_num,
    show (9 / 2 : ℚ) = ((9 : ℤ) : ℚ) / 2 by norm_num, alterCoeffQ_fin4_int _ _ _ 0 (by omega)]
  rw [show ((subsets4 0).map (expHeightAlterIntNum 1 9 sort4_2)).sum = 4 by decide]; norm_num
private lemma alterHalf_sort4_1 : alterCoeffQ (1 / 2) (9 / 2) sort4 1 = 115 / 8 := by
  rw [sort4_eq_div2, show (1 / 2 : ℚ) = ((1 : ℤ) : ℚ) / 2 by norm_num,
    show (9 / 2 : ℚ) = ((9 : ℤ) : ℚ) / 2 by norm_num, alterCoeffQ_fin4_int _ _ _ 1 (by omega)]
  rw [show ((subsets4 1).map (expHeightAlterIntNum 1 9 sort4_2)).sum = 115 by decide]; norm_num
private lemma alterHalf_sort4_2 : alterCoeffQ (1 / 2) (9 / 2) sort4 2 = 329 / 16 := by
  rw [sort4_eq_div2, show (1 / 2 : ℚ) = ((1 : ℤ) : ℚ) / 2 by norm_num,
    show (9 / 2 : ℚ) = ((9 : ℤ) : ℚ) / 2 by norm_num, alterCoeffQ_fin4_int _ _ _ 2 (by omega)]
  rw [show ((subsets4 2).map (expHeightAlterIntNum 1 9 sort4_2)).sum = 2632 by decide]; norm_num
private lemma alterHalf_sort4_3 : alterCoeffQ (1 / 2) (9 / 2) sort4 3 = 323 / 24 := by
  rw [sort4_eq_div2, show (1 / 2 : ℚ) = ((1 : ℤ) : ℚ) / 2 by norm_num,
    show (9 / 2 : ℚ) = ((9 : ℤ) : ℚ) / 2 by norm_num, alterCoeffQ_fin4_int _ _ _ 3 (by omega)]
  rw [show ((subsets4 3).map (expHeightAlterIntNum 1 9 sort4_2)).sum = 41344 by decide]; norm_num
private lemma alterHalf_sort4_4 : alterCoeffQ (1 / 2) (9 / 2) sort4 4 = 10 / 3 := by
  rw [sort4_eq_div2, show (1 / 2 : ℚ) = ((1 : ℤ) : ℚ) / 2 by norm_num,
    show (9 / 2 : ℚ) = ((9 : ℤ) : ℚ) / 2 by norm_num, alterCoeffQ_fin4_int _ _ _ 4 (by omega)]
  rw [show ((subsets4 4).map (expHeightAlterIntNum 1 9 sort4_2)).sum = 327680 by decide]; norm_num

private lemma alterHalf_zig4_0 : alterCoeffQ (1 / 2) (9 / 2) zig4 0 = 4 := by
  rw [zig4_eq_div2, show (1 / 2 : ℚ) = ((1 : ℤ) : ℚ) / 2 by norm_num,
    show (9 / 2 : ℚ) = ((9 : ℤ) : ℚ) / 2 by norm_num, alterCoeffQ_fin4_int _ _ _ 0 (by omega)]
  rw [show ((subsets4 0).map (expHeightAlterIntNum 1 9 zig4_2)).sum = 4 by decide]; norm_num
private lemma alterHalf_zig4_1 : alterCoeffQ (1 / 2) (9 / 2) zig4 1 = 117 / 8 := by
  rw [zig4_eq_div2, show (1 / 2 : ℚ) = ((1 : ℤ) : ℚ) / 2 by norm_num,
    show (9 / 2 : ℚ) = ((9 : ℤ) : ℚ) / 2 by norm_num, alterCoeffQ_fin4_int _ _ _ 1 (by omega)]
  rw [show ((subsets4 1).map (expHeightAlterIntNum 1 9 zig4_2)).sum = 117 by decide]; norm_num
private lemma alterHalf_zig4_2 : alterCoeffQ (1 / 2) (9 / 2) zig4 2 = 335 / 16 := by
  rw [zig4_eq_div2, show (1 / 2 : ℚ) = ((1 : ℤ) : ℚ) / 2 by norm_num,
    show (9 / 2 : ℚ) = ((9 : ℤ) : ℚ) / 2 by norm_num, alterCoeffQ_fin4_int _ _ _ 2 (by omega)]
  rw [show ((subsets4 2).map (expHeightAlterIntNum 1 9 zig4_2)).sum = 2680 by decide]; norm_num
private lemma alterHalf_zig4_3 : alterCoeffQ (1 / 2) (9 / 2) zig4 3 = 163 / 12 := by
  rw [zig4_eq_div2, show (1 / 2 : ℚ) = ((1 : ℤ) : ℚ) / 2 by norm_num,
    show (9 / 2 : ℚ) = ((9 : ℤ) : ℚ) / 2 by norm_num, alterCoeffQ_fin4_int _ _ _ 3 (by omega)]
  rw [show ((subsets4 3).map (expHeightAlterIntNum 1 9 zig4_2)).sum = 41728 by decide]; norm_num
private lemma alterHalf_zig4_4 : alterCoeffQ (1 / 2) (9 / 2) zig4 4 = 10 / 3 := by
  rw [zig4_eq_div2, show (1 / 2 : ℚ) = ((1 : ℤ) : ℚ) / 2 by norm_num,
    show (9 / 2 : ℚ) = ((9 : ℤ) : ℚ) / 2 by norm_num, alterCoeffQ_fin4_int _ _ _ 4 (by omega)]
  rw [show ((subsets4 4).map (expHeightAlterIntNum 1 9 zig4_2)).sum = 327680 by decide]; norm_num

private lemma alterOpen_sort4_0 : alterCoeffQ 0 5 sort4 0 = 4 := by
  rw [sort4_eq_div2, show (0 : ℚ) = ((0 : ℤ) : ℚ) / 2 by norm_num,
    show (5 : ℚ) = ((10 : ℤ) : ℚ) / 2 by norm_num, alterCoeffQ_fin4_int _ _ _ 0 (by omega)]
  rw [show ((subsets4 0).map (expHeightAlterIntNum 0 10 sort4_2)).sum = 4 by decide]; norm_num
private lemma alterOpen_sort4_1 : alterCoeffQ 0 5 sort4 1 = 72 / 5 := by
  rw [sort4_eq_div2, show (0 : ℚ) = ((0 : ℤ) : ℚ) / 2 by norm_num,
    show (5 : ℚ) = ((10 : ℤ) : ℚ) / 2 by norm_num, alterCoeffQ_fin4_int _ _ _ 1 (by omega)]
  rw [show ((subsets4 1).map (expHeightAlterIntNum 0 10 sort4_2)).sum = 144 by decide]; norm_num
private lemma alterOpen_sort4_2 : alterCoeffQ 0 5 sort4 2 = 41 / 2 := by
  rw [sort4_eq_div2, show (0 : ℚ) = ((0 : ℤ) : ℚ) / 2 by norm_num,
    show (5 : ℚ) = ((10 : ℤ) : ℚ) / 2 by norm_num, alterCoeffQ_fin4_int _ _ _ 2 (by omega)]
  rw [show ((subsets4 2).map (expHeightAlterIntNum 0 10 sort4_2)).sum = 4100 by decide]; norm_num
private lemma alterOpen_sort4_3 : alterCoeffQ 0 5 sort4 3 = 1006 / 75 := by
  rw [sort4_eq_div2, show (0 : ℚ) = ((0 : ℤ) : ℚ) / 2 by norm_num,
    show (5 : ℚ) = ((10 : ℤ) : ℚ) / 2 by norm_num, alterCoeffQ_fin4_int _ _ _ 3 (by omega)]
  rw [show ((subsets4 3).map (expHeightAlterIntNum 0 10 sort4_2)).sum = 80480 by decide]; norm_num
private lemma alterOpen_sort4_4 : alterCoeffQ 0 5 sort4 4 = 10 / 3 := by
  rw [sort4_eq_div2, show (0 : ℚ) = ((0 : ℤ) : ℚ) / 2 by norm_num,
    show (5 : ℚ) = ((10 : ℤ) : ℚ) / 2 by norm_num, alterCoeffQ_fin4_int _ _ _ 4 (by omega)]
  rw [show ((subsets4 4).map (expHeightAlterIntNum 0 10 sort4_2)).sum = 800000 by decide]; norm_num

private lemma alterOpen_zig4_0 : alterCoeffQ 0 5 zig4 0 = 4 := by
  rw [zig4_eq_div2, show (0 : ℚ) = ((0 : ℤ) : ℚ) / 2 by norm_num,
    show (5 : ℚ) = ((10 : ℤ) : ℚ) / 2 by norm_num, alterCoeffQ_fin4_int _ _ _ 0 (by omega)]
  rw [show ((subsets4 0).map (expHeightAlterIntNum 0 10 zig4_2)).sum = 4 by decide]; norm_num
private lemma alterOpen_zig4_1 : alterCoeffQ 0 5 zig4 1 = 72 / 5 := by
  rw [zig4_eq_div2, show (0 : ℚ) = ((0 : ℤ) : ℚ) / 2 by norm_num,
    show (5 : ℚ) = ((10 : ℤ) : ℚ) / 2 by norm_num, alterCoeffQ_fin4_int _ _ _ 1 (by omega)]
  rw [show ((subsets4 1).map (expHeightAlterIntNum 0 10 zig4_2)).sum = 144 by decide]; norm_num
private lemma alterOpen_zig4_2 : alterCoeffQ 0 5 zig4 2 = 1033 / 50 := by
  rw [zig4_eq_div2, show (0 : ℚ) = ((0 : ℤ) : ℚ) / 2 by norm_num,
    show (5 : ℚ) = ((10 : ℤ) : ℚ) / 2 by norm_num, alterCoeffQ_fin4_int _ _ _ 2 (by omega)]
  rw [show ((subsets4 2).map (expHeightAlterIntNum 0 10 zig4_2)).sum = 4132 by decide]; norm_num
private lemma alterOpen_zig4_3 : alterCoeffQ 0 5 zig4 3 = 1012 / 75 := by
  rw [zig4_eq_div2, show (0 : ℚ) = ((0 : ℤ) : ℚ) / 2 by norm_num,
    show (5 : ℚ) = ((10 : ℤ) : ℚ) / 2 by norm_num, alterCoeffQ_fin4_int _ _ _ 3 (by omega)]
  rw [show ((subsets4 3).map (expHeightAlterIntNum 0 10 zig4_2)).sum = 80960 by decide]; norm_num
private lemma alterOpen_zig4_4 : alterCoeffQ 0 5 zig4 4 = 10 / 3 := by
  rw [zig4_eq_div2, show (0 : ℚ) = ((0 : ℤ) : ℚ) / 2 by norm_num,
    show (5 : ℚ) = ((10 : ℤ) : ℚ) / 2 by norm_num, alterCoeffQ_fin4_int _ _ _ 4 (by omega)]
  rw [show ((subsets4 4).map (expHeightAlterIntNum 0 10 zig4_2)).sum = 800000 by decide]; norm_num

/-! ### 5. Infinite Family for All `n ≥ 4`: Zigzag Permutation `zz n` (`PROOF.md` §§3–4) -/

/-- Sorted list `[1, 2, …, n]` (`Fin n → ℚ`). -/
def sortSeq (n : ℕ) : Fin n → ℚ := fun i => (i.val + 1 : ℚ)

/-- Recursive zigzag permutation `zz n` (`zz 0 = []`, `zz 1 = [1]`, `zz (n + 1) = 1 :: (n + 2 - zz n)`). -/
def zzList : ℕ → List ℚ
  | 0 => []
  | 1 => [1]
  | n + 2 => (1 : ℚ) :: (zzList (n + 1)).map (fun x => ((n + 3 : ℕ) : ℚ) - x)

/-- Sorted list `[1, 2, …, n]` as a `List ℚ`. -/
def sortList : ℕ → List ℚ
  | 0 => []
  | n + 1 => (1 : ℚ) :: (sortList n).map (fun x => x + 1)

lemma sortList_length (n : ℕ) : (sortList n).length = n := by
  induction n with
  | zero => rfl
  | succ n ih => simp [sortList, ih]

lemma zzList_length (n : ℕ) : (zzList n).length = n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    cases n with
    | zero => rfl
    | succ k => simp [zzList, ih]

lemma sortList_mem_ge_one (n : ℕ) : ∀ x ∈ sortList n, (1 : ℚ) ≤ x ∧ x ≤ (n : ℚ) := by
  induction n with
  | zero => simp [sortList]
  | succ n ih =>
    intro x hx
    simp only [sortList, List.mem_cons, List.mem_map] at hx
    rcases hx with rfl | ⟨y, hy, rfl⟩
    · constructor <;> [norm_num; exact_mod_cast (by omega : 1 ≤ n + 1)]
    · have ⟨h1, h2⟩ := ih y hy
      push_cast; constructor <;> linarith

lemma zzList_mem_bounds (n : ℕ) : ∀ x ∈ zzList n, (1 : ℚ) ≤ x ∧ x ≤ (n : ℚ) := by
  induction n with
  | zero => simp [zzList]
  | succ n ih =>
    cases n with
    | zero =>
      intro x hx; simp [zzList] at hx; subst hx; norm_num
    | succ k =>
      intro x hx
      simp only [zzList, List.mem_cons, List.mem_map] at hx
      rcases hx with rfl | ⟨y, hy, rfl⟩
      · constructor <;> [norm_num; exact_mod_cast (by omega : 1 ≤ k + 2)]
      · have ⟨h1, h2⟩ := ih y hy
        push_cast at h2 ⊢; constructor <;> linarith

/-- Both `sortList n` and `zzList n` have maximal BST height `n`. -/
lemma bstHeight_sortList (n : ℕ) : bstHeight (sortList n) = n := by
  induction n with
  | zero => simp [sortList, bstHeight_nil]
  | succ n ih =>
    simp only [sortList, bstHeight_cons]
    have hL : ((sortList n).map (· + 1)).filter (fun y => decide (y < 1)) = [] := by
      rw [List.filter_eq_nil_iff]
      intro y hy
      rw [List.mem_map] at hy; obtain ⟨z, hz, rfl⟩ := hy
      have := (sortList_mem_ge_one n z hz).1
      simp; linarith
    have hR : ((sortList n).map (· + 1)).filter (fun y => decide (1 < y)) = (sortList n).map (· + 1) := by
      rw [List.filter_eq_self]
      intro y hy
      rw [List.mem_map] at hy; obtain ⟨z, hz, rfl⟩ := hy
      have := (sortList_mem_ge_one n z hz).1
      simp; linarith
    rw [hL, hR, bstHeight_nil, bstHeight_map_strictMono (· + 1) (fun _ _ h => by linarith), ih]
    omega

lemma bstHeight_zzList (n : ℕ) : bstHeight (zzList n) = n := by
  induction n with
  | zero => simp [zzList, bstHeight_nil, bstHeight_singleton]
  | succ n ih =>
    cases n with
    | zero => simp [zzList, bstHeight_nil, bstHeight_singleton]
    | succ k =>
      simp only [zzList, bstHeight_cons]
      have hL : ((zzList (k + 1)).map (fun x => ((k + 3 : ℕ) : ℚ) - x)).filter
          (fun y => decide (y < 1)) = [] := by
        rw [List.filter_eq_nil_iff]
        intro y hy
        rw [List.mem_map] at hy; obtain ⟨z, hz, rfl⟩ := hy
        have := (zzList_mem_bounds (k + 1) z hz).2
        simp; push_cast at this ⊢; linarith
      have hR : ((zzList (k + 1)).map (fun x => ((k + 3 : ℕ) : ℚ) - x)).filter
          (fun y => decide (1 < y)) =
          (zzList (k + 1)).map (fun x => ((k + 3 : ℕ) : ℚ) - x) := by
        rw [List.filter_eq_self]
        intro y hy
        rw [List.mem_map] at hy; obtain ⟨z, hz, rfl⟩ := hy
        have := (zzList_mem_bounds (k + 1) z hz).2
        simp; push_cast at this ⊢; linarith
      rw [hL, hR, bstHeight_nil,
        bstHeight_map_strictAnti (fun x => ((k + 3 : ℕ) : ℚ) - x) (fun _ _ h => by linarith), ih]
      omega

/-- Closed-form entry formula for the zigzag permutation `zz n` (`Fin n → ℚ`):
even 0-indexed position `2t` has value `t + 1`; odd 0-indexed position `2t + 1` has value `n - t`. -/
def zzSeq (n : ℕ) (i : Fin n) : ℚ :=
  if i.val % 2 = 0 then ((i.val / 2 + 1 : ℕ) : ℚ) else ((n - i.val / 2 : ℕ) : ℚ)

lemma zzList_eq_ofFn (n : ℕ) : zzList n = (List.finRange n).map (zzSeq n) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    cases n with
    | zero =>
      simp [zzList, zzSeq, List.finRange_succ]
    | succ k =>
      conv_rhs => rw [List.finRange_succ, List.map_cons, List.map_map]
      rw [zzList, ih, List.map_map]
      congr 1
      · simp [zzSeq]
      · refine List.map_congr_left fun i _ => ?_
        simp only [Function.comp_apply, zzSeq, Fin.val_succ]
        by_cases he : i.val % 2 = 0
        · have hne : ¬ (i.val + 1) % 2 = 0 := by omega
          simp only [he, hne, ↓reduceIte]
          have hdiv : (i.val + 1) / 2 = i.val / 2 := by omega
          have hle : i.val / 2 + 1 ≤ k + 2 := by have := i.isLt; omega
          rw [hdiv]
          have hsub : k + 2 - i.val / 2 = (k + 3) - (i.val / 2 + 1) := by omega
          have h1 : i.val / 2 + 1 ≤ k + 3 := by omega
          rw [hsub, Nat.cast_sub h1]
        · have he' : (i.val + 1) % 2 = 0 := by omega
          simp only [he, he', ↓reduceIte]
          have hdiv : (i.val + 1) / 2 = i.val / 2 + 1 := by omega
          have hle : i.val / 2 ≤ k + 1 := by have := i.isLt; omega
          rw [hdiv, Nat.cast_sub hle]
          push_cast; ring

lemma sortList_eq_ofFn (n : ℕ) : sortList n = (List.finRange n).map (sortSeq n) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [sortList, ih, List.finRange_succ, List.map_cons, List.map_map, List.map_map]
    congr 1
    · simp [sortSeq]
    · refine List.map_congr_left fun i _ => ?_
      simp [sortSeq]

/-- Closed-form Lemma 1 values `g_id(m, d)` and `g_zz(m, d)` (`PROOF.md` §3, `1 ≤ d ≤ m`). -/
def gId (m d : ℕ) : ℕ :=
  if d = 1 then max 1 (m - 1)
  else if d = 2 then max 2 (m - 2)
  else max (d - 1) (m - d)

def gZz (m d : ℕ) : ℕ :=
  if d = 1 then m
  else if d % 2 = 0 then m - d / 2
  else max 2 (m - (d + 1) / 2)

/-- Exact row-sum identity (`PROOF.md` §3): `S(m) = ∑_{d=1}^m (gZz m d - gId m d)` equals
`0` for `m ∈ {1, 2}` and `1` for every `m ≥ 3`! -/
lemma gZz_sum_sub_gId_sum (m : ℕ) (hm : 3 ≤ m) :
    ∑ d ∈ Finset.Icc 1 m, (gZz m d : ℤ) - ∑ d ∈ Finset.Icc 1 m, (gId m d : ℤ) = 1 := by
  by_cases hm3 : m = 3
  · subst hm3; decide
  · have hm4 : 4 ≤ m := by omega
    -- For `m ≥ 4`: `gId m d = max (d - 1) (m - d)` for ALL `1 ≤ d ≤ m`,
    -- and `gZz m 1 = m`, `gZz m d = m - (d + 1) / 2` for ALL `2 ≤ d ≤ m`!
    have hgId_eq : ∀ d ∈ Finset.Icc 1 m, gId m d = max (d - 1) (m - d) := by
      intro d hd
      simp only [Finset.mem_Icc] at hd
      unfold gId; split_ifs <;> omega
    have hgZz_eq : ∀ d ∈ Finset.Icc 1 m, gZz m d = if d = 1 then m else m - (d + 1) / 2 := by
      intro d hd
      simp only [Finset.mem_Icc] at hd
      unfold gZz; split_ifs <;> omega
    -- Compute both sums by induction on `m ≥ 4` (step `+2` cleanly preserves parity!)
    -- Actually direct pairing / induction `m → m + 2` is 10 lines!
    have hind : ∀ q : ℕ, 2 ≤ q →
        (∑ d ∈ Finset.Icc 1 (2 * q), (gZz (2 * q) d : ℤ) -
          ∑ d ∈ Finset.Icc 1 (2 * q), (gId (2 * q) d : ℤ) = 1) ∧
        (∑ d ∈ Finset.Icc 1 (2 * q + 1), (gZz (2 * q + 1) d : ℤ) -
          ∑ d ∈ Finset.Icc 1 (2 * q + 1), (gId (2 * q + 1) d : ℤ) = 1) := by
      intro q hq
      -- Closed forms for `∑ gZz` and `∑ gId`:
      -- `∑_{d=1}^{2q} gId(2q, d) = 3q^2 - q`, `∑_{d=1}^{2q} gZz(2q, d) = 3q^2 - q + 1`
      -- `∑_{d=1}^{2q+1} gId(2q+1, d) = 3q^2 + 2q`, `∑_{d=1}^{2q+1} gZz(2q+1, d) = 3q^2 + 2q + 1`
      have heven_id : ∑ d ∈ Finset.Icc 1 (2 * q), (gId (2 * q) d : ℤ) = 3 * (q : ℤ) ^ 2 - q := by
        have hsplit : Finset.Icc 1 (2 * q) = Finset.Icc 1 q ∪ Finset.Icc (q + 1) (2 * q) := by
          ext d; simp only [Finset.mem_union, Finset.mem_Icc]; omega
        have hdisj : Disjoint (Finset.Icc 1 q) (Finset.Icc (q + 1) (2 * q)) := by
          rw [Finset.disjoint_left]; intro d h1 h2
          simp only [Finset.mem_Icc] at h1 h2; omega
        rw [hsplit, Finset.sum_union hdisj]
        have hL : ∑ d ∈ Finset.Icc 1 q, (gId (2 * q) d : ℤ) =
            ∑ d ∈ Finset.Icc 1 q, ((2 * q : ℤ) - d) :=
          Finset.sum_congr rfl fun d hd => by
            simp only [Finset.mem_Icc] at hd
            have : gId (2 * q) d = 2 * q - d := by unfold gId; split_ifs <;> omega
            rw [this]; omega
        have hR : ∑ d ∈ Finset.Icc (q + 1) (2 * q), (gId (2 * q) d : ℤ) =
            ∑ d ∈ Finset.Icc 1 q, ((2 * q : ℤ) - d) := by
          refine Finset.sum_bij (fun d _ => 2 * q + 1 - d) ?_ ?_ ?_ ?_
          · intro d hd; simp only [Finset.mem_Icc] at hd ⊢; omega
          · intro d₁ hd₁ d₂ hd₂ h; simp only [Finset.mem_Icc] at hd₁ hd₂; omega
          · intro t ht; simp only [Finset.mem_Icc] at ht
            exact ⟨2 * q + 1 - t, Finset.mem_Icc.mpr (by omega), by omega⟩
          · intro d hd; simp only [Finset.mem_Icc] at hd
            have : gId (2 * q) d = d - 1 := by unfold gId; split_ifs <;> omega
            rw [this]; omega
        rw [hL, hR]
        have hsum_lin : ∀ r : ℕ, 2 * ∑ d ∈ Finset.Icc 1 r, ((2 * r : ℤ) - d) = 3 * (r : ℤ) ^ 2 - r := by
          intro r
          induction r with
          | zero => simp
          | succ k ih =>
            have h1 : Finset.Icc 1 (k + 1) = insert (k + 1) (Finset.Icc 1 k) := by
              ext d; simp only [Finset.mem_insert, Finset.mem_Icc]; omega
            rw [h1, Finset.sum_insert (by simp)]
            have hshift : ∑ d ∈ Finset.Icc 1 k, ((2 * ((k + 1 : ℕ) : ℤ)) - (d : ℤ)) =
                ∑ d ∈ Finset.Icc 1 k, ((2 * (k : ℤ) - (d : ℤ)) + 2) :=
              Finset.sum_congr rfl fun d _ => by push_cast; ring
            rw [hshift, Finset.sum_add_distrib, Finset.sum_const, Nat.card_Icc, nsmul_eq_mul]
            have hk : k + 1 - 1 = k := by omega
            rw [hk]; push_cast; linarith
        have := hsum_lin q
        linarith
      have heven_zz : ∑ d ∈ Finset.Icc 1 (2 * q), (gZz (2 * q) d : ℤ) = 3 * (q : ℤ) ^ 2 - q + 1 := by
        -- Split `d = 1` + `d = 2k` (`1 ≤ k ≤ q`) + `d = 2k + 1` (`1 ≤ k ≤ q - 1`)
        have h1mem : (1 : ℕ) ∈ Finset.Icc 1 (2 * q) := Finset.mem_Icc.mpr (by omega)
        rw [← Finset.add_sum_erase _ _ h1mem]
        have h1val : (gZz (2 * q) 1 : ℤ) = 2 * q := by simp [gZz]
        rw [h1val]
        have herase : (Finset.Icc 1 (2 * q)).erase 1 =
            ((Finset.Icc 1 q).image (fun k => 2 * k)) ∪
            ((Finset.Icc 1 (q - 1)).image (fun k => 2 * k + 1)) := by
          ext d
          simp only [Finset.mem_erase, Finset.mem_Icc, Finset.mem_union, Finset.mem_image]
          constructor
          · rintro ⟨hne, hge, hle⟩
            by_cases hev : d % 2 = 0
            · left; exact ⟨d / 2, ⟨by omega, by omega⟩, by omega⟩
            · right; exact ⟨d / 2, ⟨by omega, by omega⟩, by omega⟩
          · rintro (⟨k, ⟨hk1, hkq⟩, rfl⟩ | ⟨k, ⟨hk1, hkq⟩, rfl⟩) <;> omega
        have hdisj : Disjoint ((Finset.Icc 1 q).image (fun k => 2 * k))
            ((Finset.Icc 1 (q - 1)).image (fun k => 2 * k + 1)) := by
          rw [Finset.disjoint_left]; intro d h1 h2
          rw [Finset.mem_image] at h1 h2
          obtain ⟨k1, _, rfl⟩ := h1; obtain ⟨k2, _, heq⟩ := h2; omega
        rw [herase, Finset.sum_union hdisj,
          Finset.sum_image (fun a _ b _ h => by omega),
          Finset.sum_image (fun a _ b _ h => by omega)]
        have hE : ∑ k ∈ Finset.Icc 1 q, (gZz (2 * q) (2 * k) : ℤ) =
            ∑ k ∈ Finset.Icc 1 q, ((2 * q : ℤ) - k) :=
          Finset.sum_congr rfl fun k hk => by
            simp only [Finset.mem_Icc] at hk
            have : gZz (2 * q) (2 * k) = 2 * q - k := by unfold gZz; split_ifs <;> omega
            rw [this]; omega
        have hO : ∑ k ∈ Finset.Icc 1 (q - 1), (gZz (2 * q) (2 * k + 1) : ℤ) =
            ∑ k ∈ Finset.Icc 1 (q - 1), ((2 * q : ℤ) - (k + 1)) :=
          Finset.sum_congr rfl fun k hk => by
            simp only [Finset.mem_Icc] at hk
            have : gZz (2 * q) (2 * k + 1) = 2 * q - (k + 1) := by unfold gZz; split_ifs <;> omega
            rw [this]; omega
        rw [hE, hO]
        have hsum_k : ∀ m0 : ℕ, 2 * ∑ k ∈ Finset.Icc 1 m0, (k : ℤ) = (m0 : ℤ) * (m0 + 1) := by
          intro m0; induction m0 with
          | zero => simp
          | succ k ih =>
            have h1 : Finset.Icc 1 (k + 1) = insert (k + 1) (Finset.Icc 1 k) := by
              ext d; simp only [Finset.mem_insert, Finset.mem_Icc]; omega
            rw [h1, Finset.sum_insert (by simp)]; push_cast; linarith
        have hE2 : 2 * ∑ k ∈ Finset.Icc 1 q, ((2 * q : ℤ) - k) = 3 * (q : ℤ) ^ 2 - q := by
          rw [Finset.sum_sub_distrib, Finset.sum_const, Nat.card_Icc, nsmul_eq_mul]
          have := hsum_k q
          have hq1 : q + 1 - 1 = q := by omega
          rw [hq1]; linarith
        have hO2 : 2 * ∑ k ∈ Finset.Icc 1 (q - 1), ((2 * q : ℤ) - (k + 1)) =
            3 * (q : ℤ) ^ 2 - 5 * q + 2 := by
          have hsub : ∑ k ∈ Finset.Icc 1 (q - 1), ((2 * q : ℤ) - ((k : ℤ) + 1)) =
              ∑ k ∈ Finset.Icc 1 (q - 1), (2 * q - 1 : ℤ) - ∑ k ∈ Finset.Icc 1 (q - 1), (k : ℤ) := by
            rw [← Finset.sum_sub_distrib]; refine Finset.sum_congr rfl fun k _ => by ring
          rw [hsub, Finset.sum_const, Nat.card_Icc, nsmul_eq_mul]
          have hsk := hsum_k (q - 1)
          have hq1 : ((q - 1 : ℕ) : ℤ) = (q : ℤ) - 1 := by omega
          have hcard : q - 1 + 1 - 1 = q - 1 := by omega
          rw [hcard, hq1]
          rw [hq1] at hsk
          linarith
        linarith
      have hodd_id : ∑ d ∈ Finset.Icc 1 (2 * q + 1), (gId (2 * q + 1) d : ℤ) =
          3 * (q : ℤ) ^ 2 + 2 * q := by
        have hsplit : Finset.Icc 1 (2 * q + 1) =
            (Finset.Icc 1 q ∪ Finset.Icc (q + 2) (2 * q + 1)) ∪ {q + 1} := by
          ext d; simp only [Finset.mem_union, Finset.mem_Icc, Finset.mem_singleton]; omega
        have hdisj1 : Disjoint (Finset.Icc 1 q) (Finset.Icc (q + 2) (2 * q + 1)) := by
          rw [Finset.disjoint_left]; intro d h1 h2; simp only [Finset.mem_Icc] at h1 h2; omega
        have hdisj2 : Disjoint (Finset.Icc 1 q ∪ Finset.Icc (q + 2) (2 * q + 1)) {q + 1} := by
          rw [Finset.disjoint_singleton_right]; simp only [Finset.mem_union, Finset.mem_Icc]; omega
        rw [hsplit, Finset.sum_union hdisj2, Finset.sum_union hdisj1, Finset.sum_singleton]
        have hmid : (gId (2 * q + 1) (q + 1) : ℤ) = q := by
          have : gId (2 * q + 1) (q + 1) = q := by unfold gId; split_ifs <;> omega
          rw [this]
        have hL : ∑ d ∈ Finset.Icc 1 q, (gId (2 * q + 1) d : ℤ) =
            ∑ d ∈ Finset.Icc 1 q, ((2 * q + 1 : ℤ) - d) :=
          Finset.sum_congr rfl fun d hd => by
            simp only [Finset.mem_Icc] at hd
            have : gId (2 * q + 1) d = 2 * q + 1 - d := by unfold gId; split_ifs <;> omega
            rw [this]; omega
        have hR : ∑ d ∈ Finset.Icc (q + 2) (2 * q + 1), (gId (2 * q + 1) d : ℤ) =
            ∑ d ∈ Finset.Icc 1 q, ((2 * q + 1 : ℤ) - d) := by
          refine Finset.sum_bij (fun d _ => 2 * q + 2 - d) ?_ ?_ ?_ ?_
          · intro d hd; simp only [Finset.mem_Icc] at hd ⊢; omega
          · intro d₁ hd₁ d₂ hd₂ h; simp only [Finset.mem_Icc] at hd₁ hd₂; omega
          · intro t ht; simp only [Finset.mem_Icc] at ht
            exact ⟨2 * q + 2 - t, Finset.mem_Icc.mpr (by omega), by omega⟩
          · intro d hd; simp only [Finset.mem_Icc] at hd
            have : gId (2 * q + 1) d = d - 1 := by unfold gId; split_ifs <;> omega
            rw [this]; omega
        rw [hmid, hL, hR]
        have hsum_k : ∀ m0 : ℕ, 2 * ∑ d ∈ Finset.Icc 1 m0, (d : ℤ) = (m0 : ℤ) * (m0 + 1) := by
          intro m0; induction m0 with
          | zero => simp
          | succ k ih =>
            have h1 : Finset.Icc 1 (k + 1) = insert (k + 1) (Finset.Icc 1 k) := by
              ext d; simp only [Finset.mem_insert, Finset.mem_Icc]; omega
            rw [h1, Finset.sum_insert (by simp)]; push_cast; linarith
        have hsk := hsum_k q
        rw [Finset.sum_sub_distrib, Finset.sum_const, Nat.card_Icc, nsmul_eq_mul]
        have hq1 : q + 1 - 1 = q := by omega
        rw [hq1]; linarith
      have hodd_zz : ∑ d ∈ Finset.Icc 1 (2 * q + 1), (gZz (2 * q + 1) d : ℤ) =
          3 * (q : ℤ) ^ 2 + 2 * q + 1 := by
        have h1mem : (1 : ℕ) ∈ Finset.Icc 1 (2 * q + 1) := Finset.mem_Icc.mpr (by omega)
        rw [← Finset.add_sum_erase _ _ h1mem]
        have h1val : (gZz (2 * q + 1) 1 : ℤ) = 2 * q + 1 := by simp [gZz]
        rw [h1val]
        have herase : (Finset.Icc 1 (2 * q + 1)).erase 1 =
            ((Finset.Icc 1 q).image (fun k => 2 * k)) ∪
            ((Finset.Icc 1 q).image (fun k => 2 * k + 1)) := by
          ext d
          simp only [Finset.mem_erase, Finset.mem_Icc, Finset.mem_union, Finset.mem_image]
          constructor
          · rintro ⟨hne, hge, hle⟩
            by_cases hev : d % 2 = 0
            · left; exact ⟨d / 2, ⟨by omega, by omega⟩, by omega⟩
            · right; exact ⟨d / 2, ⟨by omega, by omega⟩, by omega⟩
          · rintro (⟨k, ⟨hk1, hkq⟩, rfl⟩ | ⟨k, ⟨hk1, hkq⟩, rfl⟩) <;> omega
        have hdisj : Disjoint ((Finset.Icc 1 q).image (fun k => 2 * k))
            ((Finset.Icc 1 q).image (fun k => 2 * k + 1)) := by
          rw [Finset.disjoint_left]; intro d h1 h2
          rw [Finset.mem_image] at h1 h2
          obtain ⟨k1, _, rfl⟩ := h1; obtain ⟨k2, _, heq⟩ := h2; omega
        rw [herase, Finset.sum_union hdisj,
          Finset.sum_image (fun a _ b _ h => by omega),
          Finset.sum_image (fun a _ b _ h => by omega)]
        have hE : ∑ k ∈ Finset.Icc 1 q, (gZz (2 * q + 1) (2 * k) : ℤ) =
            ∑ k ∈ Finset.Icc 1 q, ((2 * q + 1 : ℤ) - k) :=
          Finset.sum_congr rfl fun k hk => by
            simp only [Finset.mem_Icc] at hk
            have : gZz (2 * q + 1) (2 * k) = 2 * q + 1 - k := by unfold gZz; split_ifs <;> omega
            rw [this]; omega
        have hO : ∑ k ∈ Finset.Icc 1 q, (gZz (2 * q + 1) (2 * k + 1) : ℤ) =
            ∑ k ∈ Finset.Icc 1 q, ((2 * q : ℤ) - k) :=
          Finset.sum_congr rfl fun k hk => by
            simp only [Finset.mem_Icc] at hk
            have : gZz (2 * q + 1) (2 * k + 1) = 2 * q - k := by unfold gZz; split_ifs <;> omega
            rw [this]; omega
        rw [hE, hO]
        have hsum_k : ∀ m0 : ℕ, 2 * ∑ k ∈ Finset.Icc 1 m0, (k : ℤ) = (m0 : ℤ) * (m0 + 1) := by
          intro m0; induction m0 with
          | zero => simp
          | succ k ih =>
            have h1 : Finset.Icc 1 (k + 1) = insert (k + 1) (Finset.Icc 1 k) := by
              ext d; simp only [Finset.mem_insert, Finset.mem_Icc]; omega
            rw [h1, Finset.sum_insert (by simp)]; push_cast; linarith
        have hsk := hsum_k q
        rw [Finset.sum_sub_distrib, Finset.sum_sub_distrib, Finset.sum_const, Finset.sum_const,
          Nat.card_Icc, nsmul_eq_mul, nsmul_eq_mul]
        have hq1 : q + 1 - 1 = q := by omega
        rw [hq1]; linarith
      exact ⟨by linarith, by linarith⟩
    rcases Nat.even_or_odd m with ⟨q, rfl⟩ | ⟨q, rfl⟩
    · have h2q : q + q = 2 * q := by omega
      rw [h2q]; exact (hind q (by omega)).1
    · exact (hind q (by omega)).2

/-- Total cumulative `S(m)` sum over `m = 1 .. n - 1` equals `n - 3` for every `n ≥ 4`. -/
lemma cumulative_swap_diff_eq (n : ℕ) (hn : 4 ≤ n) :
    ∑ m ∈ Finset.Icc 1 (n - 1),
      (∑ d ∈ Finset.Icc 1 m, (gZz m d : ℤ) - ∑ d ∈ Finset.Icc 1 m, (gId m d : ℤ)) =
      (n : ℤ) - 3 := by
  have h1 : ∑ d ∈ Finset.Icc 1 1, (gZz 1 d : ℤ) - ∑ d ∈ Finset.Icc 1 1, (gId 1 d : ℤ) = 0 := by decide
  have h2 : ∑ d ∈ Finset.Icc 1 2, (gZz 2 d : ℤ) - ∑ d ∈ Finset.Icc 1 2, (gId 2 d : ℤ) = 0 := by decide
  have hsplit : Finset.Icc 1 (n - 1) = {1, 2} ∪ Finset.Icc 3 (n - 1) := by
    ext m; simp only [Finset.mem_union, Finset.mem_insert, Finset.mem_singleton, Finset.mem_Icc]; omega
  have hdisj : Disjoint ({1, 2} : Finset ℕ) (Finset.Icc 3 (n - 1)) := by
    rw [Finset.disjoint_left]; intro m hm1 hm2
    simp only [Finset.mem_insert, Finset.mem_singleton] at hm1
    simp only [Finset.mem_Icc] at hm2; omega
  rw [hsplit, Finset.sum_union hdisj, Finset.sum_pair (by omega : (1 : ℕ) ≠ 2), h1, h2, zero_add, zero_add]
  have h3 : ∑ m ∈ Finset.Icc 3 (n - 1),
      (∑ d ∈ Finset.Icc 1 m, (gZz m d : ℤ) - ∑ d ∈ Finset.Icc 1 m, (gId m d : ℤ)) =
      ∑ _m ∈ Finset.Icc 3 (n - 1), (1 : ℤ) :=
    Finset.sum_congr rfl fun m hm => gZz_sum_sub_gId_sum m (Finset.mem_Icc.mp hm).1
  rw [h3, Finset.sum_const, Nat.card_Icc]
  have : n - 1 + 1 - 3 = n - 3 := by omega
  rw [this, nsmul_eq_mul, mul_one]; omega

/-- **Polynomial sign lemma (`PROOF.md` §§3–4):** If a finite real polynomial
`P(p) = ∑_{k=0}^n c_k p^k (1 - p)^(n - k)` has `c_k = 0` for all `k < r` and `c_r > 0`,
then there exists `ε > 0` such that `P(p) > 0` for all `p ∈ (0, ε)`. -/
lemma bernstein_poly_pos_near_zero {n r : ℕ} (hr : r ≤ n) (c : ℕ → ℝ)
    (hzero : ∀ k < r, c k = 0) (hpos : 0 < c r) :
    ∃ ε > 0, ∀ p : ℝ, 0 < p → p < ε →
      0 < ∑ k ∈ Finset.range (n + 1), c k * p ^ k * (1 - p) ^ (n - k) := by
  let M : ℝ := 1 + ∑ k ∈ Finset.range (n + 1), |c k|
  have hM_pos : 0 < M := by
    have hnn : 0 ≤ ∑ k ∈ Finset.range (n + 1), |c k| := Finset.sum_nonneg fun _ _ => abs_nonneg _
    dsimp [M]; linarith
  -- Choose `ε = min (1 / 2) (c r / (2 * 2^n * M))`
  let ε : ℝ := min (1 / 2) (c r / (2 * (2 : ℝ) ^ n * M))
  have hε_pos : 0 < ε := lt_min (by norm_num) (div_pos hpos (by positivity))
  refine ⟨ε, hε_pos, fun p hp0 hpε => ?_⟩
  have hp_half : p < 1 / 2 := lt_of_lt_of_le hpε (min_le_left _ _)
  have hp_bd : p < c r / (2 * (2 : ℝ) ^ n * M) := lt_of_lt_of_le hpε (min_le_right _ _)
  have h1mp_ge : (1 / 2 : ℝ) ≤ 1 - p := by linarith
  have h1mp_le : 1 - p ≤ 1 := by linarith
  -- Split off `k = r` from `Finset.range (n + 1)`
  have hrmem : r ∈ Finset.range (n + 1) := Finset.mem_range.mpr (by omega)
  rw [← Finset.add_sum_erase _ _ hrmem]
  -- Lower bound the `k = r` term: `c r * p^r * (1 - p)^(n - r) ≥ c r * p^r / 2^n`
  have hlead_ge : c r * p ^ r / (2 : ℝ) ^ n ≤ c r * p ^ r * (1 - p) ^ (n - r) := by
    have hpow_ge : (1 / 2 : ℝ) ^ n ≤ (1 - p) ^ (n - r) := by
      calc (1 / 2 : ℝ) ^ n ≤ (1 / 2 : ℝ) ^ (n - r) :=
            pow_le_pow_of_le_one (by norm_num) (by norm_num) (by omega)
        _ ≤ (1 - p) ^ (n - r) := pow_le_pow_left₀ (by norm_num) h1mp_ge _
    rw [one_div_pow, div_eq_mul_inv] at hpow_ge
    rw [div_eq_mul_inv, mul_assoc]
    have hpr_nn : 0 ≤ c r * p ^ r := by positivity
    nlinarith
  -- Upper bound the tail `∑_{k ≠ r} |c k * p^k * (1 - p)^(n - k)| ≤ M * p^(r + 1)`
  have htail_le : |∑ k ∈ (Finset.range (n + 1)).erase r, c k * p ^ k * (1 - p) ^ (n - k)| ≤
      M * p ^ (r + 1) := by
    calc |∑ k ∈ (Finset.range (n + 1)).erase r, c k * p ^ k * (1 - p) ^ (n - k)|
        ≤ ∑ k ∈ (Finset.range (n + 1)).erase r, |c k * p ^ k * (1 - p) ^ (n - k)| :=
          Finset.abs_sum_le_sum_abs _ _
      _ ≤ ∑ k ∈ (Finset.range (n + 1)).erase r, |c k| * p ^ (r + 1) := by
          refine Finset.sum_le_sum fun k hk => ?_
          have hne : k ≠ r := (Finset.mem_erase.mp hk).1
          by_cases hlt : k < r
          · rw [hzero k hlt]; simp
          · have hge : r + 1 ≤ k := by omega
            rw [abs_mul, abs_mul, abs_of_pos (pow_pos hp0 k),
              abs_of_pos (pow_pos (by linarith : 0 < 1 - p) (n - k))]
            have hp_le : p ^ k ≤ p ^ (r + 1) :=
              pow_le_pow_of_le_one (le_of_lt hp0) (by linarith) hge
            have h1mp_pow : (1 - p) ^ (n - k) ≤ 1 :=
              pow_le_one₀ (by linarith) h1mp_le
            have h1 : p ^ k * (1 - p) ^ (n - k) ≤ p ^ (r + 1) :=
              (mul_le_of_le_one_right (by positivity) h1mp_pow).trans hp_le
            rw [mul_assoc]
            exact mul_le_mul_of_nonneg_left h1 (abs_nonneg _)
      _ = (∑ k ∈ (Finset.range (n + 1)).erase r, |c k|) * p ^ (r + 1) := by rw [← Finset.sum_mul]
      _ ≤ M * p ^ (r + 1) := by
          refine mul_le_mul_of_nonneg_right ?_ (by positivity)
          have hsub := Finset.sum_le_sum_of_subset_of_nonneg
            (f := fun k => |c k|)
            (Finset.erase_subset r (Finset.range (n + 1)))
            (fun k _ _ => abs_nonneg (c k))
          dsimp [M]; linarith
  -- Compare: `M * p^(r + 1) < (c r / (2 * 2^n)) * p^r < c r * p^r / 2^n`!
  have hneg_ge : -(M * p ^ (r + 1)) ≤
      ∑ k ∈ (Finset.range (n + 1)).erase r, c k * p ^ k * (1 - p) ^ (n - k) :=
    (neg_le_neg htail_le).trans (neg_abs_le _)
  have hstrict : M * p ^ (r + 1) < c r * p ^ r / (2 : ℝ) ^ n := by
    have hmul : p * (2 * (2 : ℝ) ^ n * M) < c r := (lt_div_iff₀ (by positivity)).mp hp_bd
    have hpr_pos : 0 < p ^ r := pow_pos hp0 r
    have h2n_pos : (0 : ℝ) < (2 : ℝ) ^ n := by positivity
    rw [pow_succ, lt_div_iff₀ h2n_pos]
    nlinarith
  linarith

/-! ### 6. Full Infinite Family Proof for Partial Permutations (`∀ n ≥ 4`, `PROOF.md` §3) -/

/-- Prepending a strictly minimal element adds exactly `1` to `bstHeight`. -/
lemma bstHeight_cons_min (x : ℚ) (xs : List ℚ) (hmin : ∀ y ∈ xs, x < y) :
    bstHeight (x :: xs) = 1 + bstHeight xs := by
  simp only [bstHeight_cons]
  have hL : xs.filter (fun y => decide (y < x)) = [] := by
    rw [List.filter_eq_nil_iff]
    intro y hy; simp; linarith [hmin y hy]
  have hR : xs.filter (fun y => decide (x < y)) = xs := by
    rw [List.filter_eq_self]
    intro y hy; simp [hmin y hy]
  rw [hL, hR, bstHeight_nil, Nat.zero_max]

/-- Prepending a strictly maximal element adds exactly `1` to `bstHeight`. -/
lemma bstHeight_cons_max (x : ℚ) (xs : List ℚ) (hmax : ∀ y ∈ xs, y < x) :
    bstHeight (x :: xs) = 1 + bstHeight xs := by
  simp only [bstHeight_cons]
  have hL : xs.filter (fun y => decide (y < x)) = xs := by
    rw [List.filter_eq_self]
    intro y hy; simp [hmax y hy]
  have hR : xs.filter (fun y => decide (x < y)) = [] := by
    rw [List.filter_eq_nil_iff]
    intro y hy; simp; linarith [hmax y hy]
  rw [hL, hR, bstHeight_nil, Nat.max_zero]

/-- `permCoeff σ 0 = bstHeight ((List.finRange n).map σ)` for any `σ : Fin n → ℚ`. -/
lemma permCoeff_zero {n : ℕ} (σ : Fin n → ℚ) :
    permCoeff σ 0 = (bstHeight ((List.finRange n).map σ) : ℝ) := by
  unfold permCoeff expHeightPermSubset
  have hfilt : (Finset.univ : Finset (Finset (Fin n))).filter (fun μ => μ.card = 0) = {∅} := by
    ext μ; simp [Finset.card_eq_zero]
  rw [hfilt, Finset.sum_singleton]
  have hperm : (Finset.univ : Finset (Equiv.Perm {i : Fin n // i ∈ (∅ : Finset (Fin n))})) = {1} := by
    ext π; simp only [Finset.mem_univ, Finset.mem_singleton, true_iff]
    ext ⟨i, hi⟩; exact False.elim (Finset.notMem_empty i hi)
  rw [hperm, Finset.sum_singleton]
  have happ : applyPartialPerm σ ∅ 1 = (List.finRange n).map σ := by
    unfold applyPartialPerm; simp
  rw [happ]; simp

/-- `permCoeff σ 1 = n * bstHeight ((List.finRange n).map σ)` for any `σ : Fin n → ℚ`. -/
lemma permCoeff_one {n : ℕ} (σ : Fin n → ℚ) :
    permCoeff σ 1 = (n : ℝ) * (bstHeight ((List.finRange n).map σ) : ℝ) := by
  unfold permCoeff expHeightPermSubset
  have hfilt : (Finset.univ : Finset (Finset (Fin n))).filter (fun μ => μ.card = 1) =
      (Finset.univ : Finset (Fin n)).image (fun i => {i}) := by
    ext μ
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_image, Finset.card_eq_one]
    constructor
    · rintro ⟨a, rfl⟩; exact ⟨a, rfl⟩
    · rintro ⟨a, rfl⟩; exact ⟨a, rfl⟩
  rw [hfilt, Finset.sum_image (fun a _ b _ h => Finset.singleton_injective h)]
  have hterm : ∀ i : Fin n,
      (∑ π : Equiv.Perm {j : Fin n // j ∈ ({i} : Finset (Fin n))},
        (bstHeight (applyPartialPerm σ {i} π) : ℝ)) /
      ((Nat.factorial ({i} : Finset (Fin n)).card : ℕ) : ℝ) =
      (bstHeight ((List.finRange n).map σ) : ℝ) := by
    intro i
    have hperm : (Finset.univ : Finset (Equiv.Perm {j : Fin n // j ∈ ({i} : Finset (Fin n))})) = {1} := by
      ext π; simp only [Finset.mem_univ, Finset.mem_singleton, true_iff]
      apply Equiv.ext; intro ⟨j, hj⟩
      apply Subtype.ext
      have h1 : (π ⟨j, hj⟩).1 = i := Finset.mem_singleton.mp (π ⟨j, hj⟩).2
      have h2 : j = i := Finset.mem_singleton.mp hj
      exact h1.trans h2.symm
    rw [hperm, Finset.sum_singleton]
    have happ : applyPartialPerm σ {i} 1 = (List.finRange n).map σ := by
      unfold applyPartialPerm
      refine List.map_congr_left fun j _ => ?_
      split_ifs <;> rfl
    rw [happ]; simp
  rw [Finset.sum_congr rfl (fun i _ => hterm i), Finset.sum_const, Finset.card_univ,
    Fintype.card_fin, nsmul_eq_mul]

/-- Exact formula for `permCoeff σ 2`: average of `bstHeight` and `bstHeight (swapSeq σ i j)`
summed over all pairs `i < j`. -/
lemma permCoeff_two {n : ℕ} (σ : Fin n → ℚ) :
    permCoeff σ 2 =
      ((Finset.univ.filter (fun p : Fin n × Fin n => p.1 < p.2)).card : ℝ) *
        (bstHeight ((List.finRange n).map σ) : ℝ) / 2 +
      (∑ p ∈ Finset.univ.filter (fun p : Fin n × Fin n => p.1 < p.2),
        (bstHeight (swapSeq σ p.1 p.2) : ℝ)) / 2 := by
  unfold permCoeff expHeightPermSubset
  let pairs := Finset.univ.filter (fun p : Fin n × Fin n => p.1 < p.2)
  have hbij : ∑ μ ∈ (Finset.univ : Finset (Finset (Fin n))).filter (fun μ => μ.card = 2),
        (∑ π : Equiv.Perm {i // i ∈ μ}, (bstHeight (applyPartialPerm σ μ π) : ℝ)) /
          ((Nat.factorial μ.card : ℕ) : ℝ) =
      ∑ p ∈ pairs,
        ((bstHeight ((List.finRange n).map σ) : ℝ) + (bstHeight (swapSeq σ p.1 p.2) : ℝ)) / 2 := by
    refine (Finset.sum_bij (fun p _ => ({p.1, p.2} : Finset (Fin n))) ?_ ?_ ?_ ?_).symm
    · intro p hp
      have hlt : p.1 < p.2 := (Finset.mem_filter.mp hp).2
      simp only [Finset.mem_filter, Finset.mem_univ, true_and]
      exact Finset.card_pair (ne_of_lt hlt)
    · intro p₁ hp₁ p₂ hp₂ heq
      have h1 : p₁.1 < p₁.2 := (Finset.mem_filter.mp hp₁).2
      have h2 : p₂.1 < p₂.2 := (Finset.mem_filter.mp hp₂).2
      have hmem1 : p₁.1 ∈ ({p₂.1, p₂.2} : Finset (Fin n)) := heq ▸ Finset.mem_insert_self _ _
      have hmem2 : p₁.2 ∈ ({p₂.1, p₂.2} : Finset (Fin n)) :=
        heq ▸ Finset.mem_insert_of_mem (Finset.mem_singleton_self _)
      simp only [Finset.mem_insert, Finset.mem_singleton] at hmem1 hmem2
      rcases hmem1 with ha | ha <;> rcases hmem2 with hb | hb
      · exfalso; rw [ha, hb] at h1; exact lt_irrefl _ h1
      · exact Prod.ext ha hb
      · exfalso; rw [ha, hb] at h1; exact absurd (lt_trans h1 h2) (lt_irrefl _)
      · exfalso; rw [ha, hb] at h1; exact lt_irrefl _ h1
    · intro μ hμ
      have hcard2 : μ.card = 2 := (Finset.mem_filter.mp hμ).2
      rw [Finset.card_eq_two] at hcard2
      obtain ⟨a, b, hab, rfl⟩ := hcard2
      rcases lt_or_gt_of_ne hab with hlt | hgt
      · exact ⟨(a, b), Finset.mem_filter.mpr ⟨Finset.mem_univ _, hlt⟩, rfl⟩
      · exact ⟨(b, a), Finset.mem_filter.mpr ⟨Finset.mem_univ _, hgt⟩, Finset.pair_comm b a⟩
    · intro p hp
      have hlt : p.1 < p.2 := (Finset.mem_filter.mp hp).2
      have hne : p.1 ≠ p.2 := ne_of_lt hlt
      let μ : Finset (Fin n) := {p.1, p.2}
      let a' : {i // i ∈ μ} := ⟨p.1, Finset.mem_insert_self _ _⟩
      let b' : {i // i ∈ μ} := ⟨p.2, Finset.mem_insert_of_mem (Finset.mem_singleton_self _)⟩
      have hab' : a' ≠ b' := fun h => hne (congrArg Subtype.val h)
      let sw : Equiv.Perm {i // i ∈ μ} := Equiv.swap a' b'
      have hsw_ne : (1 : Equiv.Perm {i // i ∈ μ}) ≠ sw := by
        intro h
        have := congrArg (fun f : Equiv.Perm _ => f a') h
        simp [sw, Equiv.swap_apply_left] at this
        exact hab' this
      have huniv : (Finset.univ : Finset (Equiv.Perm {i // i ∈ μ})) = {1, sw} := by
        ext π
        simp only [Finset.mem_univ, Finset.mem_insert, Finset.mem_singleton, true_iff]
        have hcases : ∀ x : {i // i ∈ μ}, x = a' ∨ x = b' := fun ⟨i, hi⟩ => by
          simp only [μ, Finset.mem_insert, Finset.mem_singleton] at hi
          rcases hi with rfl | rfl
          · exact Or.inl rfl
          · exact Or.inr rfl
        rcases hcases (π a') with ha | ha
        · left
          apply Equiv.ext; intro x
          rcases hcases x with rfl | rfl
          · exact ha
          · rcases hcases (π b') with hb | hb
            · exact absurd (π.injective (hb.trans ha.symm)) hab'.symm
            · exact hb
        · right
          apply Equiv.ext; intro x
          rcases hcases x with rfl | rfl
          · simpa [sw, Equiv.swap_apply_left] using ha
          · rcases hcases (π b') with hb | hb
            · simpa [sw, Equiv.swap_apply_right] using hb
            · exact absurd (π.injective (hb.trans ha.symm)) hab'.symm
      have hcard_μ : μ.card = 2 := Finset.card_pair hne
      rw [huniv, Finset.sum_pair hsw_ne, hcard_μ]
      have h1 : applyPartialPerm σ μ 1 = (List.finRange n).map σ := by
        unfold applyPartialPerm; refine List.map_congr_left fun i _ => by split_ifs <;> rfl
      have h2 : applyPartialPerm σ μ sw = swapSeq σ p.1 p.2 := by
        unfold applyPartialPerm swapSeq
        refine List.map_congr_left fun i _ => ?_
        by_cases hia : i = p.1
        · subst hia
          have hmem : p.1 ∈ μ := Finset.mem_insert_self _ _
          simp only [hmem, ↓reduceDIte, Function.comp_apply, Equiv.swap_apply_left]
          have : (sw ⟨p.1, hmem⟩).1 = p.2 := by simp [sw, a', b']
          rw [this]
        · by_cases hib : i = p.2
          · subst hib
            have hmem : p.2 ∈ μ := Finset.mem_insert_of_mem (Finset.mem_singleton_self _)
            simp only [hmem, ↓reduceDIte, Function.comp_apply, Equiv.swap_apply_right]
            have : (sw ⟨p.2, hmem⟩).1 = p.1 := by simp [sw, a', b']
            rw [this]
          · have hnm : i ∉ μ := by simp [μ, hia, hib]
            simp [hnm, Equiv.swap_apply_of_ne_of_ne hia hib]
      rw [h1, h2]
      norm_num
  rw [hbij]
  simp_rw [add_div]
  rw [Finset.sum_add_distrib, Finset.sum_const, nsmul_eq_mul, ← Finset.sum_div]
  ring

/-- Helper: exact evaluation of `expHeightPermSubset σ μ` on any 3-element subset `{a, b, c} ⊆ Fin 4`
by summing over the 6 explicit permutations of `{a, b, c}`. -/
private lemma expHeightPermSubset_three (σ : Fin 4 → ℚ) {a b c : Fin 4}
    (hab : a ≠ b) (hac : a ≠ c) (hbc : b ≠ c) :
    let μ : Finset (Fin 4) := {a, b, c}
    let mkList (x y z : Fin 4) : List ℚ :=
      (List.finRange 4).map fun i => if i = a then σ x else if i = b then σ y else if i = c then σ z else σ i
    expHeightPermSubset σ μ =
      ((bstHeight (mkList a b c) : ℝ) + bstHeight (mkList a c b) + bstHeight (mkList b a c) +
       bstHeight (mkList b c a) + bstHeight (mkList c a b) + bstHeight (mkList c b a)) / 6 := by
  intro μ mkList
  unfold expHeightPermSubset
  have hcard : μ.card = 3 := by
    rw [Finset.card_insert_of_notMem (by simp [hab, hac]), Finset.card_pair hbc]
  rw [hcard]
  -- Bijection `Equiv.Perm {i // i ∈ μ} ≃ Equiv.Perm (Fin 3)` via `e : Fin 3 ≃ {i // i ∈ μ}`
  let a' : {i // i ∈ μ} := ⟨a, by simp [μ]⟩
  let b' : {i // i ∈ μ} := ⟨b, by simp [μ]⟩
  let c' : {i // i ∈ μ} := ⟨c, by simp [μ]⟩
  let f3 : Fin 3 → {i // i ∈ μ}
    | 0 => a' | 1 => b' | 2 => c'
  have hf3_bij : Function.Bijective f3 := by
    constructor
    · intro i j h
      fin_cases i <;> fin_cases j <;> simp [f3, a', b', c', hab, hac, hbc, Ne.symm hab, Ne.symm hac, Ne.symm hbc] at h ⊢
    · rintro ⟨i, hi⟩
      simp only [μ, Finset.mem_insert, Finset.mem_singleton] at hi
      rcases hi with rfl | rfl | rfl
      · exact ⟨0, rfl⟩
      · exact ⟨1, rfl⟩
      · exact ⟨2, rfl⟩
  let e3 : Fin 3 ≃ {i // i ∈ μ} := Equiv.ofBijective f3 hf3_bij
  let p01 : Equiv.Perm (Fin 3) := Equiv.swap 0 1
  let p02 : Equiv.Perm (Fin 3) := Equiv.swap 0 2
  let p12 : Equiv.Perm (Fin 3) := Equiv.swap 1 2
  let p012 : Equiv.Perm (Fin 3) := p01 * p12
  let p021 : Equiv.Perm (Fin 3) := p12 * p01
  let S6 : Finset (Equiv.Perm (Fin 3)) := {1, p12, p01, p012, p021, p02}
  have hS6 : (Finset.univ : Finset (Equiv.Perm (Fin 3))) = S6 := by
    ext π; simp only [Finset.mem_univ, true_iff, S6, Finset.mem_insert, Finset.mem_singleton]
    have h01 : π 0 ≠ π 1 := fun h => by have := π.injective h; simp at this
    have h02 : π 0 ≠ π 2 := fun h => by have := π.injective h; simp at this
    have h12 : π 1 ≠ π 2 := fun h => by have := π.injective h; simp at this
    cases h0 : π 0 using Fin.cases with
    | zero =>
      cases h1 : π 1 using Fin.cases with
      | zero => exact absurd (h0.trans h1.symm) h01
      | succ j1 =>
        fin_cases j1
        · cases h2 : π 2 using Fin.cases with
          | zero => exact absurd (h0.trans h2.symm) h02
          | succ j2 =>
            fin_cases j2
            · exact absurd (h1.trans h2.symm) h12
            · left; apply Equiv.ext; intro x; fin_cases x <;> [exact h0.trans (by decide); exact h1.trans (by decide); exact h2.trans (by decide)]
        · cases h2 : π 2 using Fin.cases with
          | zero => exact absurd (h0.trans h2.symm) h02
          | succ j2 =>
            fin_cases j2
            · right; left; apply Equiv.ext; intro x; fin_cases x <;> [exact h0.trans (by decide); exact h1.trans (by decide); exact h2.trans (by decide)]
            · exact absurd (h1.trans h2.symm) h12
    | succ j0 =>
      fin_cases j0
      · cases h1 : π 1 using Fin.cases with
        | zero =>
          cases h2 : π 2 using Fin.cases with
          | zero => exact absurd (h1.trans h2.symm) h12
          | succ j2 =>
            fin_cases j2
            · exact absurd (h0.trans h2.symm) h02
            · right; right; left; apply Equiv.ext; intro x; fin_cases x <;> [exact h0.trans (by decide); exact h1.trans (by decide); exact h2.trans (by decide)]
        | succ j1 =>
          fin_cases j1
          · exact absurd (h0.trans h1.symm) h01
          · cases h2 : π 2 using Fin.cases with
            | zero => right; right; right; left; apply Equiv.ext; intro x; fin_cases x <;> [exact h0.trans (by decide); exact h1.trans (by decide); exact h2.trans (by decide)]
            | succ j2 => fin_cases j2 <;> [exact absurd (h0.trans h2.symm) h02; exact absurd (h1.trans h2.symm) h12]
      · cases h1 : π 1 using Fin.cases with
        | zero =>
          cases h2 : π 2 using Fin.cases with
          | zero => exact absurd (h1.trans h2.symm) h12
          | succ j2 =>
            fin_cases j2
            · right; right; right; right; left; apply Equiv.ext; intro x; fin_cases x <;> [exact h0.trans (by decide); exact h1.trans (by decide); exact h2.trans (by decide)]
            · exact absurd (h0.trans h2.symm) h02
        | succ j1 =>
          fin_cases j1
          · cases h2 : π 2 using Fin.cases with
            | zero => right; right; right; right; right; apply Equiv.ext; intro x; fin_cases x <;> [exact h0.trans (by decide); exact h1.trans (by decide); exact h2.trans (by decide)]
            | succ j2 => fin_cases j2 <;> [exact absurd (h1.trans h2.symm) h12; exact absurd (h0.trans h2.symm) h02]
          · exact absurd (h0.trans h1.symm) h01
  rw [← Equiv.sum_comp (Equiv.permCongr e3), hS6]
  have hne : ∀ (p q : Equiv.Perm (Fin 3)), (∃ i : Fin 3, p i ≠ q i) → p ≠ q := fun p q ⟨i, hi⟩ h => hi (congrArg (· i) h)
  have hdisj : (1 : Equiv.Perm (Fin 3)) ∉ ({p12, p01, p012, p021, p02} : Finset _) ∧
      p12 ∉ ({p01, p012, p021, p02} : Finset _) ∧
      p01 ∉ ({p012, p021, p02} : Finset _) ∧
      p012 ∉ ({p021, p02} : Finset _) ∧ p021 ≠ p02 := by
    refine ⟨?_, ?_, ?_, ?_, hne _ _ ⟨1, by decide⟩⟩
    · simp only [Finset.mem_insert, Finset.mem_singleton, not_or]
      exact ⟨hne _ _ ⟨1, by decide⟩, hne _ _ ⟨0, by decide⟩, hne _ _ ⟨0, by decide⟩,
             hne _ _ ⟨0, by decide⟩, hne _ _ ⟨0, by decide⟩⟩
    · simp only [Finset.mem_insert, Finset.mem_singleton, not_or]
      exact ⟨hne _ _ ⟨0, by decide⟩, hne _ _ ⟨0, by decide⟩, hne _ _ ⟨0, by decide⟩, hne _ _ ⟨0, by decide⟩⟩
    · simp only [Finset.mem_insert, Finset.mem_singleton, not_or]
      exact ⟨hne _ _ ⟨2, by decide⟩, hne _ _ ⟨0, by decide⟩, hne _ _ ⟨0, by decide⟩⟩
    · simp only [Finset.mem_insert, Finset.mem_singleton, not_or]
      exact ⟨hne _ _ ⟨0, by decide⟩, hne _ _ ⟨0, by decide⟩⟩
  simp only [S6, Finset.sum_insert hdisj.1, Finset.sum_insert hdisj.2.1, Finset.sum_insert hdisj.2.2.1,
    Finset.sum_insert hdisj.2.2.2.1, Finset.sum_pair hdisj.2.2.2.2]
  have happ : ∀ (τ : Equiv.Perm (Fin 3)),
      applyPartialPerm σ μ (Equiv.permCongr e3 τ) =
        mkList (e3 (τ 0)).1 (e3 (τ 1)).1 (e3 (τ 2)).1 := by
    intro τ; unfold applyPartialPerm mkList
    refine List.map_congr_left fun i _ => ?_
    by_cases hia : i = a
    · subst hia
      have hm : i ∈ μ := by simp [μ]
      have he0 : e3.symm ⟨i, hm⟩ = 0 := e3.symm_apply_eq.mpr rfl
      simp [hm, Equiv.permCongr_apply, he0]
    · by_cases hib : i = b
      · subst hib
        have hm : i ∈ μ := by simp [μ]
        have he1 : e3.symm ⟨i, hm⟩ = 1 := e3.symm_apply_eq.mpr rfl
        simp [hm, hia, Equiv.permCongr_apply, he1]
      · by_cases hic : i = c
        · subst hic
          have hm : i ∈ μ := by simp [μ]
          have he2 : e3.symm ⟨i, hm⟩ = 2 := e3.symm_apply_eq.mpr rfl
          simp [hm, hia, hib, Equiv.permCongr_apply, he2]
        · have hnm : i ∉ μ := by simp [μ, hia, hib, hic]
          simp [hnm, hia, hib, hic]
  have he_eval : (e3 0).1 = a ∧ (e3 1).1 = b ∧ (e3 2).1 = c := ⟨rfl, rfl, rfl⟩
  have hv_p12 : p12 0 = 0 ∧ p12 1 = 2 ∧ p12 2 = 1 := by decide
  have hv_p01 : p01 0 = 1 ∧ p01 1 = 0 ∧ p01 2 = 2 := by decide
  have hv_p012 : p012 0 = 1 ∧ p012 1 = 2 ∧ p012 2 = 0 := by decide
  have hv_p021 : p021 0 = 2 ∧ p021 1 = 0 ∧ p021 2 = 1 := by decide
  have hv_p02 : p02 0 = 2 ∧ p02 1 = 1 ∧ p02 2 = 0 := by decide
  simp only [happ, Equiv.Perm.coe_one, id_eq, hv_p12, hv_p01, hv_p012, hv_p021, hv_p02, he_eval,
    Nat.factorial]
  norm_num; ring

/-- At `k = 4`, `permCoeff zig4 4 = permCoeff sort4 4` by permutation symmetry of `Equiv.Perm (Fin 4)`! -/
private lemma permCoeff_zig4_four_eq : permCoeff zig4 4 = permCoeff sort4 4 := by
  unfold permCoeff expHeightPermSubset
  have hf : (Finset.univ : Finset (Finset (Fin 4))).filter (fun μ => μ.card = 4) = {Finset.univ} := by decide
  rw [hf, Finset.sum_singleton, Finset.sum_singleton]
  congr 1
  -- `zig4 i = sort4 (τ i)` where `τ : Fin 4 ≃ Fin 4` is `(0 ↦ 0, 1 ↦ 3, 2 ↦ 1, 3 ↦ 2)`!
  let τ : Equiv.Perm (Fin 4) := Equiv.swap 1 3 * Equiv.swap 2 3
  let τ' : Equiv.Perm {i : Fin 4 // i ∈ (Finset.univ : Finset (Fin 4))} :=
    Equiv.permCongr (Equiv.subtypeUnivEquiv Finset.mem_univ).symm τ.symm
  refine (Equiv.sum_comp (Equiv.mulLeft τ') _).symm.trans ?_
  refine Finset.sum_congr rfl fun π _ => ?_
  congr 2
  unfold applyPartialPerm
  refine List.map_congr_left fun i _ => ?_
  simp only [Finset.mem_univ, ↓reduceDIte, Equiv.coe_mulLeft, Equiv.Perm.coe_mul, Function.comp_apply]
  have h1 : ∀ j : Fin 4, zig4 (τ.symm j) = sort4 j := by decide
  have h2 : (τ' (π ⟨i, Finset.mem_univ i⟩)).1 = τ.symm (π ⟨i, Finset.mem_univ i⟩).1 := rfl
  rw [h2, h1]

/-- **Theorem 1 Part 1 (Exact All-`p ∈ (0, 1)` Disproof of Conjecture 9.1 / Rev #2 Conjecture 30 at `n = 4`):**
For EVERY `p ∈ (0, 1)`, `σ* = (1, 4, 2, 3)` strictly beats `σ_sort^4 = (1, 2, 3, 4)` under:
1. Partial permutations: `heightPerm p zig4 - heightPerm p sort4 = p^2 (1 - p) (3 - p) / 6 > 0`,
2. Partial alterations `[1/2, 9/2)`: `heightAlter (1/2) (9/2) p zig4 - heightAlter (1/2) (9/2) p sort4 = p (1 - p) (2 - p) / 8 > 0`,
3. Partial alterations `[0, 5)`: `heightAlter 0 5 p zig4 - heightAlter 0 5 p sort4 = 2 p^2 (1 - p) (2 - p) / 25 > 0`. -/
theorem manthey_reischuk_n4_disproof (p : ℝ) :
    (heightPerm p zig4 - heightPerm p sort4 = p ^ 2 * (1 - p) * (3 - p) / 6) ∧
    (heightAlter (1 / 2) (9 / 2) p zig4 - heightAlter (1 / 2) (9 / 2) p sort4 =
      p * (1 - p) * (2 - p) / 8) ∧
    (heightAlter 0 5 p zig4 - heightAlter 0 5 p sort4 =
      2 * p ^ 2 * (1 - p) * (2 - p) / 25) ∧
    (0 < p → p < 1 →
      heightPerm p sort4 < heightPerm p zig4 ∧
      heightAlter (1 / 2) (9 / 2) p sort4 < heightAlter (1 / 2) (9 / 2) p zig4 ∧
      heightAlter 0 5 p sort4 < heightAlter 0 5 p zig4) := by
  have hp0 : permCoeff zig4 0 = 4 ∧ permCoeff sort4 0 = 4 := by
    rw [permCoeff_zero, permCoeff_zero]
    have h1 : bstHeight ((List.finRange 4).map zig4) = 4 := by decide
    have h2 : bstHeight ((List.finRange 4).map sort4) = 4 := by decide
    simp [h1, h2]
  have hp1 : permCoeff zig4 1 = 16 ∧ permCoeff sort4 1 = 16 := by
    rw [permCoeff_one, permCoeff_one]
    have h1 : bstHeight ((List.finRange 4).map zig4) = 4 := by decide
    have h2 : bstHeight ((List.finRange 4).map sort4) = 4 := by decide
    simp [h1, h2]; norm_num
  have hp2 : permCoeff zig4 2 = 45 / 2 ∧ permCoeff sort4 2 = 22 := by
    rw [permCoeff_two, permCoeff_two]
    have h1 : bstHeight ((List.finRange 4).map zig4) = 4 := by decide
    have h2 : bstHeight ((List.finRange 4).map sort4) = 4 := by decide
    have hc : (Finset.univ.filter (fun q : Fin 4 × Fin 4 => q.1 < q.2)).card = 6 := by decide
    have hz : ∑ q ∈ Finset.univ.filter (fun q : Fin 4 × Fin 4 => q.1 < q.2),
        bstHeight (swapSeq zig4 q.1 q.2) = 21 := by decide
    have hs : ∑ q ∈ Finset.univ.filter (fun q : Fin 4 × Fin 4 => q.1 < q.2),
        bstHeight (swapSeq sort4 q.1 q.2) = 20 := by decide
    rw [hc, h1, h2, ← Nat.cast_sum, ← Nat.cast_sum, hz, hs]
    norm_num
  have hp3 : permCoeff zig4 3 = 14 ∧ permCoeff sort4 3 = 41 / 3 := by
    have hf : (Finset.univ : Finset (Finset (Fin 4))).filter (fun μ => μ.card = 3) =
        {{0, 1, 2}, {0, 1, 3}, {0, 2, 3}, {1, 2, 3}} := by decide
    have heval : ∀ σ : Fin 4 → ℚ, permCoeff σ 3 =
        expHeightPermSubset σ {0, 1, 2} + expHeightPermSubset σ {0, 1, 3} +
        expHeightPermSubset σ {0, 2, 3} + expHeightPermSubset σ {1, 2, 3} := by
      intro σ; unfold permCoeff; rw [hf]
      rw [Finset.sum_insert (by decide : ({0, 1, 2} : Finset (Fin 4)) ∉ _),
          Finset.sum_insert (by decide : ({0, 1, 3} : Finset (Fin 4)) ∉ _),
          Finset.sum_pair (by decide : ({0, 2, 3} : Finset (Fin 4)) ≠ {1, 2, 3})]
      ring
    rw [heval zig4, heval sort4,
      expHeightPermSubset_three zig4 (by decide) (by decide) (by decide),
      expHeightPermSubset_three zig4 (by decide) (by decide) (by decide),
      expHeightPermSubset_three zig4 (by decide) (by decide) (by decide),
      expHeightPermSubset_three zig4 (by decide) (by decide) (by decide),
      expHeightPermSubset_three sort4 (by decide) (by decide) (by decide),
      expHeightPermSubset_three sort4 (by decide) (by decide) (by decide),
      expHeightPermSubset_three sort4 (by decide) (by decide) (by decide),
      expHeightPermSubset_three sort4 (by decide) (by decide) (by decide)]
    have hsum3 : ∀ (σ : Fin 4 → ℚ) (a b c : Fin 4),
        let mkList (x y z : Fin 4) : List ℚ :=
          (List.finRange 4).map fun i => if i = a then σ x else if i = b then σ y else if i = c then σ z else σ i
        ((bstHeight (mkList a b c) : ℝ) + bstHeight (mkList a c b) + bstHeight (mkList b a c) +
         bstHeight (mkList b c a) + bstHeight (mkList c a b) + bstHeight (mkList c b a)) =
        ((bstHeight (mkList a b c) + bstHeight (mkList a c b) + bstHeight (mkList b a c) +
          bstHeight (mkList b c a) + bstHeight (mkList c a b) + bstHeight (mkList c b a) : ℕ) : ℝ) := by
      intro _ _ _ _; push_cast; rfl
    simp only [hsum3]
    have hz1 : (bstHeight ((List.finRange 4).map fun i => if i = 0 then zig4 0 else if i = 1 then zig4 1 else if i = 2 then zig4 2 else zig4 i) +
      bstHeight ((List.finRange 4).map fun i => if i = 0 then zig4 0 else if i = 1 then zig4 2 else if i = 2 then zig4 1 else zig4 i) +
      bstHeight ((List.finRange 4).map fun i => if i = 0 then zig4 1 else if i = 1 then zig4 0 else if i = 2 then zig4 2 else zig4 i) +
      bstHeight ((List.finRange 4).map fun i => if i = 0 then zig4 1 else if i = 1 then zig4 2 else if i = 2 then zig4 0 else zig4 i) +
      bstHeight ((List.finRange 4).map fun i => if i = 0 then zig4 2 else if i = 1 then zig4 0 else if i = 2 then zig4 1 else zig4 i) +
      bstHeight ((List.finRange 4).map fun i => if i = 0 then zig4 2 else if i = 1 then zig4 1 else if i = 2 then zig4 0 else zig4 i)) = 21 := by decide
    have hz2 : (bstHeight ((List.finRange 4).map fun i => if i = 0 then zig4 0 else if i = 1 then zig4 1 else if i = 3 then zig4 3 else zig4 i) +
      bstHeight ((List.finRange 4).map fun i => if i = 0 then zig4 0 else if i = 1 then zig4 3 else if i = 3 then zig4 1 else zig4 i) +
      bstHeight ((List.finRange 4).map fun i => if i = 0 then zig4 1 else if i = 1 then zig4 0 else if i = 3 then zig4 3 else zig4 i) +
      bstHeight ((List.finRange 4).map fun i => if i = 0 then zig4 1 else if i = 1 then zig4 3 else if i = 3 then zig4 0 else zig4 i) +
      bstHeight ((List.finRange 4).map fun i => if i = 0 then zig4 3 else if i = 1 then zig4 0 else if i = 3 then zig4 1 else zig4 i) +
      bstHeight ((List.finRange 4).map fun i => if i = 0 then zig4 3 else if i = 1 then zig4 1 else if i = 3 then zig4 0 else zig4 i)) = 21 := by decide
    have hz3 : (bstHeight ((List.finRange 4).map fun i => if i = 0 then zig4 0 else if i = 2 then zig4 2 else if i = 3 then zig4 3 else zig4 i) +
      bstHeight ((List.finRange 4).map fun i => if i = 0 then zig4 0 else if i = 2 then zig4 3 else if i = 3 then zig4 2 else zig4 i) +
      bstHeight ((List.finRange 4).map fun i => if i = 0 then zig4 2 else if i = 2 then zig4 0 else if i = 3 then zig4 3 else zig4 i) +
      bstHeight ((List.finRange 4).map fun i => if i = 0 then zig4 2 else if i = 2 then zig4 3 else if i = 3 then zig4 0 else zig4 i) +
      bstHeight ((List.finRange 4).map fun i => if i = 0 then zig4 3 else if i = 2 then zig4 0 else if i = 3 then zig4 2 else zig4 i) +
      bstHeight ((List.finRange 4).map fun i => if i = 0 then zig4 3 else if i = 2 then zig4 2 else if i = 3 then zig4 0 else zig4 i)) = 20 := by decide
    have hz4 : (bstHeight ((List.finRange 4).map fun i => if i = 1 then zig4 1 else if i = 2 then zig4 2 else if i = 3 then zig4 3 else zig4 i) +
      bstHeight ((List.finRange 4).map fun i => if i = 1 then zig4 1 else if i = 2 then zig4 3 else if i = 3 then zig4 2 else zig4 i) +
      bstHeight ((List.finRange 4).map fun i => if i = 1 then zig4 2 else if i = 2 then zig4 1 else if i = 3 then zig4 3 else zig4 i) +
      bstHeight ((List.finRange 4).map fun i => if i = 1 then zig4 2 else if i = 2 then zig4 3 else if i = 3 then zig4 1 else zig4 i) +
      bstHeight ((List.finRange 4).map fun i => if i = 1 then zig4 3 else if i = 2 then zig4 1 else if i = 3 then zig4 2 else zig4 i) +
      bstHeight ((List.finRange 4).map fun i => if i = 1 then zig4 3 else if i = 2 then zig4 2 else if i = 3 then zig4 1 else zig4 i)) = 22 := by decide
    have hs1 : (bstHeight ((List.finRange 4).map fun i => if i = 0 then sort4 0 else if i = 1 then sort4 1 else if i = 2 then sort4 2 else sort4 i) +
      bstHeight ((List.finRange 4).map fun i => if i = 0 then sort4 0 else if i = 1 then sort4 2 else if i = 2 then sort4 1 else sort4 i) +
      bstHeight ((List.finRange 4).map fun i => if i = 0 then sort4 1 else if i = 1 then sort4 0 else if i = 2 then sort4 2 else sort4 i) +
      bstHeight ((List.finRange 4).map fun i => if i = 0 then sort4 1 else if i = 1 then sort4 2 else if i = 2 then sort4 0 else sort4 i) +
      bstHeight ((List.finRange 4).map fun i => if i = 0 then sort4 2 else if i = 1 then sort4 0 else if i = 2 then sort4 1 else sort4 i) +
      bstHeight ((List.finRange 4).map fun i => if i = 0 then sort4 2 else if i = 1 then sort4 1 else if i = 2 then sort4 0 else sort4 i)) = 19 := by decide
    have hs2 : (bstHeight ((List.finRange 4).map fun i => if i = 0 then sort4 0 else if i = 1 then sort4 1 else if i = 3 then sort4 3 else sort4 i) +
      bstHeight ((List.finRange 4).map fun i => if i = 0 then sort4 0 else if i = 1 then sort4 3 else if i = 3 then sort4 1 else sort4 i) +
      bstHeight ((List.finRange 4).map fun i => if i = 0 then sort4 1 else if i = 1 then sort4 0 else if i = 3 then sort4 3 else sort4 i) +
      bstHeight ((List.finRange 4).map fun i => if i = 0 then sort4 1 else if i = 1 then sort4 3 else if i = 3 then sort4 0 else sort4 i) +
      bstHeight ((List.finRange 4).map fun i => if i = 0 then sort4 3 else if i = 1 then sort4 0 else if i = 3 then sort4 1 else sort4 i) +
      bstHeight ((List.finRange 4).map fun i => if i = 0 then sort4 3 else if i = 1 then sort4 1 else if i = 3 then sort4 0 else sort4 i)) = 21 := by decide
    have hs3 : (bstHeight ((List.finRange 4).map fun i => if i = 0 then sort4 0 else if i = 2 then sort4 2 else if i = 3 then sort4 3 else sort4 i) +
      bstHeight ((List.finRange 4).map fun i => if i = 0 then sort4 0 else if i = 2 then sort4 3 else if i = 3 then sort4 2 else sort4 i) +
      bstHeight ((List.finRange 4).map fun i => if i = 0 then sort4 2 else if i = 2 then sort4 0 else if i = 3 then sort4 3 else sort4 i) +
      bstHeight ((List.finRange 4).map fun i => if i = 0 then sort4 2 else if i = 2 then sort4 3 else if i = 3 then sort4 0 else sort4 i) +
      bstHeight ((List.finRange 4).map fun i => if i = 0 then sort4 3 else if i = 2 then sort4 0 else if i = 3 then sort4 2 else sort4 i) +
      bstHeight ((List.finRange 4).map fun i => if i = 0 then sort4 3 else if i = 2 then sort4 2 else if i = 3 then sort4 0 else sort4 i)) = 20 := by decide
    have hs4 : (bstHeight ((List.finRange 4).map fun i => if i = 1 then sort4 1 else if i = 2 then sort4 2 else if i = 3 then sort4 3 else sort4 i) +
      bstHeight ((List.finRange 4).map fun i => if i = 1 then sort4 1 else if i = 2 then sort4 3 else if i = 3 then sort4 2 else sort4 i) +
      bstHeight ((List.finRange 4).map fun i => if i = 1 then sort4 2 else if i = 2 then sort4 1 else if i = 3 then sort4 3 else sort4 i) +
      bstHeight ((List.finRange 4).map fun i => if i = 1 then sort4 2 else if i = 2 then sort4 3 else if i = 3 then sort4 1 else sort4 i) +
      bstHeight ((List.finRange 4).map fun i => if i = 1 then sort4 3 else if i = 2 then sort4 1 else if i = 3 then sort4 2 else sort4 i) +
      bstHeight ((List.finRange 4).map fun i => if i = 1 then sort4 3 else if i = 2 then sort4 2 else if i = 3 then sort4 1 else sort4 i)) = 22 := by decide
    rw [hz1, hz2, hz3, hz4, hs1, hs2, hs3, hs4]
    norm_num
  have h1 : heightPerm p zig4 - heightPerm p sort4 = p ^ 2 * (1 - p) * (3 - p) / 6 := by
    rw [heightPerm_eq_sum_coeffs, heightPerm_eq_sum_coeffs]
    simp only [Finset.sum_range_succ, Finset.range_zero, Finset.sum_empty, zero_add,
      hp0.1, hp0.2, hp1.1, hp1.2, hp2.1, hp2.2, hp3.1, hp3.2, permCoeff_zig4_four_eq]
    ring
  have h2 : heightAlter (1 / 2) (9 / 2) p zig4 - heightAlter (1 / 2) (9 / 2) p sort4 =
      p * (1 - p) * (2 - p) / 8 := by
    rw [heightAlter_eq_sum_coeffs, heightAlter_eq_sum_coeffs]
    simp only [Finset.sum_range_succ, Finset.range_zero, Finset.sum_empty, zero_add,
      alterHalf_zig4_0, alterHalf_zig4_1, alterHalf_zig4_2, alterHalf_zig4_3, alterHalf_zig4_4,
      alterHalf_sort4_0, alterHalf_sort4_1, alterHalf_sort4_2, alterHalf_sort4_3, alterHalf_sort4_4]
    norm_num
    ring
  have h3 : heightAlter 0 5 p zig4 - heightAlter 0 5 p sort4 =
      2 * p ^ 2 * (1 - p) * (2 - p) / 25 := by
    rw [heightAlter_eq_sum_coeffs, heightAlter_eq_sum_coeffs]
    simp only [Finset.sum_range_succ, Finset.range_zero, Finset.sum_empty, zero_add,
      alterOpen_zig4_0, alterOpen_zig4_1, alterOpen_zig4_2, alterOpen_zig4_3, alterOpen_zig4_4,
      alterOpen_sort4_0, alterOpen_sort4_1, alterOpen_sort4_2, alterOpen_sort4_3, alterOpen_sort4_4]
    norm_num
    ring
  refine ⟨h1, h2, h3, fun hp0' hp1' => ?_⟩
  have hpos1 : 0 < p ^ 2 * (1 - p) * (3 - p) / 6 := by
    have : 0 < 1 - p := by linarith
    have : 0 < 3 - p := by linarith
    positivity
  have hpos2 : 0 < p * (1 - p) * (2 - p) / 8 := by
    have : 0 < 1 - p := by linarith
    have : 0 < 2 - p := by linarith
    positivity
  have hpos3 : 0 < 2 * p ^ 2 * (1 - p) * (2 - p) / 25 := by
    have : 0 < 1 - p := by linarith
    have : 0 < 2 - p := by linarith
    positivity
  exact ⟨by linarith, by linarith, by linarith⟩

end OpenMath.MantheyReischuk2005SmoothedBst
