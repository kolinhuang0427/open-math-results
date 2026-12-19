import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Nat.Log
import Mathlib.Tactic

/-!
# Exact Reset Threshold `(r - 1) * n + 1` and `Ω(n^{4/3})` Lower Bound for Class A7 (`arXiv:2508.15655v4` Item A7)

Formalization of `targets/volkov-2508.15655-a7-small-rank/PROOF.md`, establishing the first
superlinear lower bound `(6^{1/3} - o(1)) n^{4/3}` for synchronizing automata with a letter of
small rank `|Q · c| ≤ ∛(6n - 6)` (M. V. Volkov, `arXiv:2508.15655v4`, §2 Item A7, lines 423–433,
referencing J.-E. Pin 1978b and M. V. Berlinkov & M. Szykuła 2016 Cor. 13).

## Main Theorems Formalized

1. **`theorem1_Ark_exact`:** For every `r ≥ 2` and `k ≥ 1` (`n = k * r + 1`), the binary circular
   strongly connected DFA `A_{r, k}` on `Fin n` (`i · a = (i + 1) mod n`, `i · c = i mod r`) has:
   - `|Q · c| = r` (`stepC_image_card`),
   - strong connectivity and exact single `n`-cycle circularity via `a` (`Ark_strongly_connected`,
     `stepA_single_cycle`),
   - exact reset threshold `(r - 1) * n + 1`, witnessed by `w* = c (a^{n-1} c)^{r-1}`
     (`resetWord_resets`, `resetWord_length`) and matched unconditionally for every reset word
     via the cyclic-arc potential `Φ` (`Ark_reset_length_ge`).
2. **`corollary1_class_A7_circular`:** For every `r ≥ 2` and `k ≥ 1` with `r^3 ≤ 6 * (k * r)`,
   `A_{r, k}` is binary, circular, strongly connected, satisfies the exact Class A7 rank bound
   `r^3 ≤ 6 * n - 6`, and has exact `rt(A_{r, k}) = (r - 1) * n + 1`.
3. **`corollary2_class_A7_all_n`:** For **every** integer `n ≥ 6`, letting `r ≥ 2` be the largest
   integer with `r^3 ≤ 6 * n - 6`, `k = (n - 1) / r ≥ 1`, and `m = k * r + 1`, the binary DFA
   `B_{r, k, n}` on `Fin n` satisfies `|Q · c| = r`, `r^3 ≤ 6 * n - 6 < (r + 1)^3`, and exact reset
   threshold `rt(B_{r, k, n}) = (r - 1) * m + 1 ≥ (r - 1) * (n - r + 1) + 1`.
4. **`corollary3_pin_log_class`:** For every integer `n ≥ 4` with `r = 1 + Nat.log 2 n`
   (`2^(r - 1) ≤ n < 2^r`), `B_{r, k, n}` satisfies `|Q · c| = r = 1 + ⌊log₂ n⌋` and exact
   `rt(B_{r, k, n}) = (r - 1) * m + 1`.
-/

namespace OpenMath.Volkov250815655A7SmallRank

/-! ## Section 1: The Binary Circular Automaton `A_{r, k}` (`n = k * r + 1`) -/

/-- Transition of circular shift `a` (`true`) on `Fin (k * r + 1)`. -/
def stepA (r k : ℕ) (i : Fin (k * r + 1)) : Fin (k * r + 1) :=
  ⟨(i.val + 1) % (k * r + 1), Nat.mod_lt _ (Nat.succ_pos _)⟩

/-- Transition of small-rank idempotent `c` (`false`) on `Fin (k * r + 1)`. -/
def stepC (r k : ℕ) (hr : 2 ≤ r) (hk : 1 ≤ k) (i : Fin (k * r + 1)) : Fin (k * r + 1) :=
  ⟨i.val % r, by
    have h1 : i.val % r < r := Nat.mod_lt _ (by omega)
    have h2 : r ≤ k * r := Nat.le_mul_of_pos_left r (by omega)
    omega⟩

/-- Single-letter transition (`true = a`, `false = c`). -/
def step (r k : ℕ) (hr : 2 ≤ r) (hk : 1 ≤ k) (i : Fin (k * r + 1)) (b : Bool) : Fin (k * r + 1) :=
  if b then stepA r k i else stepC r k hr hk i

/-- Extended transition `i · w`. -/
def evalWord (r k : ℕ) (hr : 2 ≤ r) (hk : 1 ≤ k) (i : Fin (k * r + 1)) (w : List Bool) :
    Fin (k * r + 1) :=
  w.foldl (step r k hr hk) i

lemma evalWord_nil {r k : ℕ} (hr : 2 ≤ r) (hk : 1 ≤ k) (i : Fin (k * r + 1)) :
    evalWord r k hr hk i [] = i := rfl

lemma evalWord_cons {r k : ℕ} (hr : 2 ≤ r) (hk : 1 ≤ k) (i : Fin (k * r + 1))
    (b : Bool) (w : List Bool) :
    evalWord r k hr hk i (b :: w) = evalWord r k hr hk (step r k hr hk i b) w := rfl

lemma evalWord_append {r k : ℕ} (hr : 2 ≤ r) (hk : 1 ≤ k) (i : Fin (k * r + 1)) (u v : List Bool) :
    evalWord r k hr hk i (u ++ v) = evalWord r k hr hk (evalWord r k hr hk i u) v :=
  List.foldl_append

/-- Action of `a^t` on `i`: `(i + t) mod n`. -/
lemma evalWord_a_rep {r k : ℕ} (hr : 2 ≤ r) (hk : 1 ≤ k) (t : ℕ) (i : Fin (k * r + 1)) :
    evalWord r k hr hk i (List.replicate t true) =
      ⟨(i.val + t) % (k * r + 1), Nat.mod_lt _ (Nat.succ_pos _)⟩ := by
  induction t generalizing i with
  | zero => exact Fin.ext (by simp [evalWord, Nat.mod_eq_of_lt i.isLt])
  | succ t ih =>
    rw [List.replicate_succ, evalWord_cons]
    simp only [step, ↓reduceIte, stepA]
    rw [ih]
    apply Fin.ext; dsimp
    rw [Nat.mod_add_mod]
    congr 1; omega

/-- `stepA` is bijective on `Fin (k * r + 1)`. -/
lemma stepA_bijective (r k : ℕ) : Function.Bijective (stepA r k) := by
  have hinj : Function.Injective (stepA r k) := by
    intro x y hEq
    have hmod : (x.val + 1) % (k * r + 1) = (y.val + 1) % (k * r + 1) := congrArg Fin.val hEq
    have hx := x.isLt; have hy := y.isLt
    by_cases h1 : x.val + 1 < k * r + 1 <;> by_cases h2 : y.val + 1 < k * r + 1
    · rw [Nat.mod_eq_of_lt h1, Nat.mod_eq_of_lt h2] at hmod; exact Fin.ext (by omega)
    · have : y.val + 1 = k * r + 1 := by omega
      rw [Nat.mod_eq_of_lt h1, this, Nat.mod_self] at hmod; omega
    · have : x.val + 1 = k * r + 1 := by omega
      rw [this, Nat.mod_self, Nat.mod_eq_of_lt h2] at hmod; omega
    · exact Fin.ext (by omega)
  exact ⟨hinj, Finite.injective_iff_surjective.mp hinj⟩

/-- Strong connectivity via the `n`-cycle `a`. -/
theorem Ark_strongly_connected {r k : ℕ} (hr : 2 ≤ r) (hk : 1 ≤ k)
    (i j : Fin (k * r + 1)) :
    ∃ w : List Bool, evalWord r k hr hk i w = j := by
  let t := (j.val + (k * r + 1) - i.val) % (k * r + 1)
  refine ⟨List.replicate t true, ?_⟩
  rw [evalWord_a_rep]
  apply Fin.ext; dsimp [t]
  rw [Nat.add_mod_mod, show i.val + (j.val + (k * r + 1) - i.val) = j.val + (k * r + 1) by
        have := i.isLt; omega,
      Nat.add_mod_right, Nat.mod_eq_of_lt j.isLt]

/-- Image of `c` is `{x : Fin n | x.val < r}` and has exact cardinality `r`. -/
lemma stepC_image {r k : ℕ} (hr : 2 ≤ r) (hk : 1 ≤ k) :
    Finset.univ.image (stepC r k hr hk) =
      Finset.univ.filter (fun x : Fin (k * r + 1) => x.val < r) := by
  have hrn : r ≤ k * r := Nat.le_mul_of_pos_left r (by omega)
  ext x
  simp only [Finset.mem_image, Finset.mem_univ, true_and, Finset.mem_filter]
  constructor
  · rintro ⟨i, rfl⟩; exact Nat.mod_lt _ (by omega)
  · intro hx
    refine ⟨x, Fin.ext (by dsimp [stepC]; exact Nat.mod_eq_of_lt hx)⟩

lemma stepC_image_card {r k : ℕ} (hr : 2 ≤ r) (hk : 1 ≤ k) :
    (Finset.univ.image (stepC r k hr hk)).card = r := by
  rw [stepC_image hr hk]
  have hrn : r ≤ k * r := Nat.le_mul_of_pos_left r (by omega)
  let emb : Fin r → Fin (k * r + 1) := fun x => ⟨x.val, by have := x.isLt; omega⟩
  have hemb_inj : Function.Injective emb := fun a b h => Fin.ext (by simpa [emb] using congrArg Fin.val h)
  have hset : Finset.univ.filter (fun x : Fin (k * r + 1) => x.val < r) = Finset.univ.image emb := by
    ext x
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_image, emb]
    exact ⟨fun hx => ⟨⟨x.val, hx⟩, Fin.ext rfl⟩, fun ⟨y, hy⟩ => hy ▸ y.isLt⟩
  rw [hset, Finset.card_image_of_injective _ hemb_inj, Finset.card_univ, Fintype.card_fin]

/-! ## Section 2: Upper Bound — Explicit Reset Word `w* = c (a^{n - 1} c)^{r - 1}` -/

def repeatBlock (r k : ℕ) : ℕ → List Bool
  | 0 => []
  | j + 1 => repeatBlock r k j ++ List.replicate (k * r) true ++ [false]

def resetWord (r k : ℕ) : List Bool :=
  false :: repeatBlock r k (r - 1)

lemma repeatBlock_length (r k j : ℕ) : (repeatBlock r k j).length = j * (k * r + 1) := by
  induction j with
  | zero => simp [repeatBlock]
  | succ j ih =>
    simp only [repeatBlock, List.length_append, List.length_replicate, List.length_singleton, ih]
    ring

lemma resetWord_length (r k : ℕ) :
    (resetWord r k).length = (r - 1) * (k * r + 1) + 1 := by
  simp only [resetWord, List.length_cons, repeatBlock_length]

lemma resetWord_stage {r k : ℕ} (hr : 2 ≤ r) (hk : 1 ≤ k) (j : ℕ) (hj : j ≤ r - 1)
    (i : Fin (k * r + 1)) :
    (evalWord r k hr hk i (false :: repeatBlock r k j)).val ≤ r - 1 - j := by
  have hrn : r ≤ k * r := Nat.le_mul_of_pos_left r (by omega)
  induction j with
  | zero =>
    simp only [repeatBlock, evalWord, List.foldl_cons, List.foldl_nil, step, Bool.false_eq_true,
               ↓reduceIte, stepC, Nat.sub_zero]
    have := Nat.mod_lt i.val (by omega : 0 < r)
    omega
  | succ j ih =>
    have hprev := ih (by omega)
    have hsplit : false :: repeatBlock r k (j + 1) =
        (false :: repeatBlock r k j) ++ List.replicate (k * r) true ++ [false] := by
      simp [repeatBlock, List.append_assoc]
    rw [hsplit, evalWord_append, evalWord_append, evalWord_a_rep]
    set x := evalWord r k hr hk i (false :: repeatBlock r k j)
    simp only [evalWord, List.foldl_cons, List.foldl_nil, step, Bool.false_eq_true,
               ↓reduceIte, stepC]
    by_cases hx0 : x.val = 0
    · rw [hx0, zero_add, Nat.mod_eq_of_lt (by omega : k * r < k * r + 1), Nat.mul_mod_left]
      omega
    · have hmod : (x.val + k * r) % (k * r + 1) = x.val - 1 := by
        rw [show x.val + k * r = (x.val - 1) + (k * r + 1) by omega,
            Nat.add_mod_right, Nat.mod_eq_of_lt (by omega)]
      rw [hmod, Nat.mod_eq_of_lt (by omega)]
      omega

/-- **Theorem 1 (Upper Bound):** `resetWord r k` resets every state to `0`. -/
theorem resetWord_resets {r k : ℕ} (hr : 2 ≤ r) (hk : 1 ≤ k) (i : Fin (k * r + 1)) :
    evalWord r k hr hk i (resetWord r k) = ⟨0, Nat.succ_pos _⟩ := by
  have h := resetWord_stage hr hk (r - 1) le_rfl i
  exact Fin.ext (by dsimp [resetWord] at *; omega)

/-! ## Section 3: Lower Bound via the Cyclic-Arc Potential `Φ` on Subsets of `Fin r` -/

/-- Embed `Fin r` into `Fin (k * r + 1)`. -/
def embR {r k : ℕ} (_hr : 2 ≤ r) (hk : 1 ≤ k) (x : Fin r) : Fin (k * r + 1) :=
  ⟨x.val, by have := x.isLt; have : r ≤ k * r := Nat.le_mul_of_pos_left r (by omega); omega⟩

/-- Induced action of `a^t c` on `Fin r`: `x ↦ ((x + t) mod n) mod r`. -/
def blockStep (r k t : ℕ) (hr : 2 ≤ r) (x : Fin r) : Fin r :=
  ⟨((x.val + t) % (k * r + 1)) % r, Nat.mod_lt _ (by omega)⟩

lemma embR_blockStep {r k t : ℕ} (hr : 2 ≤ r) (hk : 1 ≤ k) (x : Fin r) :
    evalWord r k hr hk (embR hr hk x) (List.replicate t true ++ [false]) =
      embR hr hk (blockStep r k t hr x) := by
  rw [evalWord_append, evalWord_a_rep]
  simp [evalWord, step, stepC, embR, blockStep]

/-- Cyclic arc membership `x ∈ [p, q]_{ℤ_r}` (for `p ≠ q`). -/
def inArc {r : ℕ} (p q x : Fin r) : Prop :=
  if p.val < q.val then p.val ≤ x.val ∧ x.val ≤ q.val
  else p.val ≤ x.val ∨ x.val ≤ q.val

instance {r : ℕ} (p q x : Fin r) : Decidable (inArc p q x) := by
  unfold inArc; infer_instance

/-- Cyclic arc length `ℓ(p, q) = (q - p) mod r ∈ {1, ..., r - 1}` for `p ≠ q`. -/
def arcLen (r : ℕ) (p q : Fin r) : ℕ :=
  if p.val < q.val then q.val - p.val else r + q.val - p.val

/-- Offset term `off(p, q) = -p` if `p < q`, `r - p + 1` if `p > q`. -/
def arcOff (r : ℕ) (p q : Fin r) : ℤ :=
  if p.val < q.val then -(p.val : ℤ) else (r : ℤ) - (p.val : ℤ) + 1

/-- Arc cost `f(p, q) = ℓ(p, q) * n + off(p, q)`. -/
def arcCost (r n : ℕ) (p q : Fin r) : ℤ :=
  (arcLen r p q : ℤ) * (n : ℤ) + arcOff r p q

lemma arcCost_pos {r n : ℕ} (_hr : 2 ≤ r) (hn : r + 1 ≤ n) {p q : Fin r} (hne : p ≠ q) :
    0 < arcCost r n p q := by
  unfold arcCost arcLen arcOff
  have hp := p.isLt; have hq := q.isLt
  have hvalne : p.val ≠ q.val := fun h => hne (Fin.ext h)
  split_ifs with h
  · have hlen : (1 : ℤ) ≤ ((q.val - p.val : ℕ) : ℤ) := by omega
    nlinarith
  · have hlen : (1 : ℤ) ≤ ((r + q.val - p.val : ℕ) : ℤ) := by omega
    nlinarith

/-- Set of valid covering arc pairs `(p, q)` with `p ≠ q` and `S ⊆ [p, q]`. -/
def coverPairs {r : ℕ} (S : Finset (Fin r)) : Finset (Fin r × Fin r) :=
  Finset.univ.filter (fun pq => pq.1 ≠ pq.2 ∧ ∀ x ∈ S, inArc pq.1 pq.2 x)

lemma coverPairs_nonempty {r : ℕ} (hr : 2 ≤ r) (S : Finset (Fin r)) :
    (coverPairs S).Nonempty := by
  refine ⟨(⟨0, by omega⟩, ⟨r - 1, by omega⟩), ?_⟩
  simp only [coverPairs, Finset.mem_filter, Finset.mem_univ, true_and]
  refine ⟨by intro h; have := congrArg Fin.val h; dsimp at this; omega, fun x _ => ?_⟩
  simp only [inArc, show 0 < r - 1 by omega, ↓reduceIte]
  exact ⟨Nat.zero_le _, by have := x.isLt; omega⟩

/-- Potential `Φ(S) ∈ ℤ`: `0` if `|S| ≤ 1`, else `min_{(p,q) ∈ coverPairs S} arcCost r n p q`. -/
def phi (r n : ℕ) (hr : 2 ≤ r) (S : Finset (Fin r)) : ℤ :=
  if S.card ≤ 1 then 0
  else ((coverPairs S).image (fun pq => arcCost r n pq.1 pq.2)).min' ((coverPairs_nonempty hr S).image _)

lemma phi_nonneg {r n : ℕ} (hr : 2 ≤ r) (hn : r + 1 ≤ n) (S : Finset (Fin r)) :
    0 ≤ phi r n hr S := by
  unfold phi
  split_ifs
  · exact le_rfl
  · refine Finset.le_min' _ _ _ fun v hv => ?_
    rcases Finset.mem_image.mp hv with ⟨⟨p, q⟩, hpq, rfl⟩
    exact le_of_lt (arcCost_pos hr hn (Finset.mem_filter.mp hpq).2.1)

lemma phi_le_arcCost {r n : ℕ} (hr : 2 ≤ r) (hn : r + 1 ≤ n) {S : Finset (Fin r)}
    {p q : Fin r} (hne : p ≠ q) (hcov : ∀ x ∈ S, inArc p q x) :
    phi r n hr S ≤ arcCost r n p q := by
  unfold phi
  split_ifs
  · exact le_of_lt (arcCost_pos hr hn hne)
  · exact Finset.min'_le _ _ (Finset.mem_image.mpr
      ⟨(p, q), Finset.mem_filter.mpr ⟨Finset.mem_univ _, hne, hcov⟩, rfl⟩)

/-- **Claim 1 (`PROOF.md`):** `Φ(Finset.univ) = (r - 1) * n`. -/
lemma claim1_phi_univ {r n : ℕ} (hr : 2 ≤ r) (hn : r + 1 ≤ n) :
    phi r n hr Finset.univ = ((r - 1 : ℕ) : ℤ) * (n : ℤ) := by
  have hcard : ¬ (Finset.univ : Finset (Fin r)).card ≤ 1 := by
    rw [Finset.card_univ, Fintype.card_fin]; omega
  apply le_antisymm
  · have hcov : ∀ x ∈ (Finset.univ : Finset (Fin r)),
        inArc ⟨0, by omega⟩ ⟨r - 1, by omega⟩ x := by
      intro x _
      simp only [inArc, show 0 < r - 1 by omega, ↓reduceIte]
      exact ⟨Nat.zero_le _, by have := x.isLt; omega⟩
    have hne : (⟨0, by omega⟩ : Fin r) ≠ ⟨r - 1, by omega⟩ := by
      intro h; have := congrArg Fin.val h; dsimp at this; omega
    have hle := phi_le_arcCost hr hn (S := Finset.univ) hne hcov
    have hval : arcCost r n ⟨0, by omega⟩ ⟨r - 1, by omega⟩ = ((r - 1 : ℕ) : ℤ) * (n : ℤ) := by
      simp [arcCost, arcLen, arcOff, show 0 < r - 1 by omega]
    linarith
  · simp only [phi, hcard, ↓reduceIte]
    refine Finset.le_min' _ _ _ fun v hv => ?_
    rcases Finset.mem_image.mp hv with ⟨⟨p, q⟩, hpq, rfl⟩
    rcases (Finset.mem_filter.mp hpq).2 with ⟨hne, hcov⟩
    have hp := p.isLt; have hq := q.isLt
    have hvalne : p.val ≠ q.val := fun h => hne (Fin.ext h)
    by_cases hlt : p.val < q.val
    · have hp0 : p.val = 0 := by
        have h0 := hcov ⟨0, by omega⟩ (Finset.mem_univ _)
        simp only [inArc, hlt, ↓reduceIte] at h0; omega
      have hqr : q.val = r - 1 := by
        have hr1 := hcov ⟨r - 1, by omega⟩ (Finset.mem_univ _)
        simp only [inArc, hlt, ↓reduceIte] at hr1; omega
      have hcost : arcCost r n p q = ((r - 1 : ℕ) : ℤ) * (n : ℤ) := by
        unfold arcCost arcLen arcOff
        simp [hp0, hqr, show 1 < r by omega]
      exact hcost.ge
    · have hqp : q.val + 1 = p.val := by
        by_contra hneq
        have hmid : q.val + 1 < p.val := by omega
        have hm := hcov ⟨q.val + 1, by omega⟩ (Finset.mem_univ _)
        simp only [inArc, hlt, ↓reduceIte] at hm; omega
      simp only [arcCost, arcLen, arcOff, hlt, ↓reduceIte]
      have hlen : r + q.val - p.val = r - 1 := by omega
      rw [hlen]
      have : (0 : ℤ) ≤ (r : ℤ) - (p.val : ℤ) + 1 := by omega
      linarith

/-- **Claim 2 (`PROOF.md`):** For every `S : Finset (Fin r)` with `|S| ≥ 2` and every
    `1 ≤ t ≤ k * r`, letting `S' = S.image (blockStep r k t hr)`,
    `Φ(S) - Φ(S') ≤ t + 1`. -/
lemma claim2_step_bound {r k t : ℕ} (hr : 2 ≤ r) (hk : 1 ≤ k)
    (ht1 : 1 ≤ t) (ht2 : t ≤ k * r) (S : Finset (Fin r)) (hS2 : 2 ≤ S.card) :
    phi r (k * r + 1) hr S - phi r (k * r + 1) hr (S.image (blockStep r k t hr)) ≤ (t : ℤ) + 1 := by
  set n := k * r + 1
  set S' := S.image (blockStep r k t hr)
  have hn_ge : r + 1 ≤ n := by
    have : r ≤ k * r := Nat.le_mul_of_pos_left r (by omega); omega
  have hsub_mod : ∀ a : ℕ, r ≤ a → a < 2 * r → a % r = a - r := fun a hge hlt => by
    rw [Nat.mod_eq_sub_mod hge, Nat.mod_eq_of_lt (by omega)]
  by_cases hcase1 : t ≤ n - r
  · have hstep_mod : ∀ x : Fin r, (blockStep r k t hr x).val = (x.val + t) % r := by
      intro x
      dsimp [blockStep]
      have hxlt : x.val + t < k * r + 1 := by have := x.isLt; dsimp [n] at hcase1; omega
      rw [Nat.mod_eq_of_lt hxlt]
    have hinj : Function.Injective (blockStep r k t hr) := by
      intro x y hEq
      have h1 := congrArg Fin.val hEq
      rw [hstep_mod, hstep_mod] at h1
      have hx := x.isLt; have hy := y.isLt
      have hmod_x : (x.val + t) % r = (x.val + t % r) % r := by rw [Nat.add_mod_mod]
      have hmod_y : (y.val + t) % r = (y.val + t % r) % r := by rw [Nat.add_mod_mod]
      rw [hmod_x, hmod_y] at h1
      have htr : t % r < r := Nat.mod_lt _ (by omega)
      by_cases ha : x.val + t % r < r <;> by_cases hb : y.val + t % r < r
      · rw [Nat.mod_eq_of_lt ha, Nat.mod_eq_of_lt hb] at h1; exact Fin.ext (by omega)
      · rw [Nat.mod_eq_of_lt ha, hsub_mod (y.val + t % r) (by omega) (by omega)] at h1; omega
      · rw [hsub_mod (x.val + t % r) (by omega) (by omega), Nat.mod_eq_of_lt hb] at h1; omega
      · rw [hsub_mod (x.val + t % r) (by omega) (by omega),
            hsub_mod (y.val + t % r) (by omega) (by omega)] at h1
        exact Fin.ext (by omega)
    have hS'2 : 2 ≤ S'.card := by rw [Finset.card_image_of_injective _ hinj]; exact hS2
    have hS'_not1 : ¬ S'.card ≤ 1 := by omega
    have hmin_mem := Finset.min'_mem ((coverPairs S').image (fun pq => arcCost r n pq.1 pq.2))
      ((coverPairs_nonempty hr S').image _)
    rcases Finset.mem_image.mp hmin_mem with ⟨⟨p', q'⟩, hp'q', hmin_eq⟩
    have hphiS' : phi r n hr S' = arcCost r n p' q' := by
      simp only [phi, hS'_not1, ↓reduceIte]; exact hmin_eq.symm
    rcases (Finset.mem_filter.mp hp'q').2 with ⟨hne', hcov'⟩
    set u := t % r
    have hu_lt : u < r := Nat.mod_lt _ (by omega)
    have hu_le_t : u ≤ t := Nat.mod_le t r
    let p : Fin r := ⟨(p'.val + r - u) % r, Nat.mod_lt _ (by omega)⟩
    let q : Fin r := ⟨(q'.val + r - u) % r, Nat.mod_lt _ (by omega)⟩
    have hval_p : p.val = if u ≤ p'.val then p'.val - u else r + p'.val - u := by
      have hp' := p'.isLt
      dsimp [p]; split_ifs with h
      · rw [show p'.val + r - u = (p'.val - u) + r by omega, Nat.add_mod_right,
            Nat.mod_eq_of_lt (by omega)]
      · rw [Nat.mod_eq_of_lt (by omega)]; omega
    have hval_q : q.val = if u ≤ q'.val then q'.val - u else r + q'.val - u := by
      have hq' := q'.isLt
      dsimp [q]; split_ifs with h
      · rw [show q'.val + r - u = (q'.val - u) + r by omega, Nat.add_mod_right,
            Nat.mod_eq_of_lt (by omega)]
      · rw [Nat.mod_eq_of_lt (by omega)]; omega
    have hne : p ≠ q := by
      intro hEq
      have h1 := congrArg Fin.val hEq
      rw [hval_p, hval_q] at h1
      have hp' := p'.isLt; have hq' := q'.isLt
      split_ifs at h1 <;> exact hne' (Fin.ext (by dsimp only; omega))
    have hcov : ∀ x ∈ S, inArc p q x := by
      intro x hxS
      have hx' := hcov' (blockStep r k t hr x) (Finset.mem_image_of_mem _ hxS)
      have hxv : (blockStep r k t hr x).val = (x.val + u) % r := by
        rw [hstep_mod]; exact (Nat.add_mod_mod x.val t r).symm
      have hxlt := x.isLt; have hp' := p'.isLt; have hq' := q'.isLt
      have hval_p : p.val = if u ≤ p'.val then p'.val - u else r + p'.val - u := by
        dsimp [p]; split_ifs with h
        · rw [show p'.val + r - u = (p'.val - u) + r by omega, Nat.add_mod_right,
              Nat.mod_eq_of_lt (by omega)]
        · rw [Nat.mod_eq_of_lt (by omega)]; omega
      have hval_q : q.val = if u ≤ q'.val then q'.val - u else r + q'.val - u := by
        dsimp [q]; split_ifs with h
        · rw [show q'.val + r - u = (q'.val - u) + r by omega, Nat.add_mod_right,
              Nat.mod_eq_of_lt (by omega)]
        · rw [Nat.mod_eq_of_lt (by omega)]; omega
      have hval_x' : (blockStep r k t hr x).val = if x.val + u < r then x.val + u else x.val + u - r := by
        rw [hxv]; split_ifs with h
        · exact Nat.mod_eq_of_lt h
        · exact hsub_mod _ (by omega) (by omega)
      simp only [inArc] at hx' ⊢
      rw [hval_x'] at hx'
      rw [hval_p, hval_q]
      split_ifs at hx' ⊢ <;> omega
    have hle := phi_le_arcCost hr hn_ge hne hcov
    rw [hphiS']
    have hval_p : p.val = if u ≤ p'.val then p'.val - u else r + p'.val - u := by
      have hp' := p'.isLt
      dsimp [p]; split_ifs with h
      · rw [show p'.val + r - u = (p'.val - u) + r by omega, Nat.add_mod_right,
            Nat.mod_eq_of_lt (by omega)]
      · rw [Nat.mod_eq_of_lt (by omega)]; omega
    have hval_q : q.val = if u ≤ q'.val then q'.val - u else r + q'.val - u := by
      have hq' := q'.isLt
      dsimp [q]; split_ifs with h
      · rw [show q'.val + r - u = (q'.val - u) + r by omega, Nat.add_mod_right,
            Nat.mod_eq_of_lt (by omega)]
      · rw [Nat.mod_eq_of_lt (by omega)]; omega
    have hdiff : arcCost r n p q - arcCost r n p' q' ≤ (t : ℤ) + 1 := by
      have hp' := p'.isLt; have hq' := q'.isLt
      have hvalne' : p'.val ≠ q'.val := fun h => hne' (Fin.ext h)
      have hlen_eq : arcLen r p q = arcLen r p' q' := by
        unfold arcLen; rw [hval_p, hval_q]; split_ifs <;> omega
      unfold arcCost; rw [hlen_eq]; unfold arcOff
      simp only [hval_p, hval_q]; split_ifs <;> omega
    linarith
  · set d := n - t
    have hd1 : 1 ≤ d := by omega
    have hdr : d ≤ r - 1 := by omega
    have ht_eq : (t : ℤ) + 1 = (n : ℤ) - (d : ℤ) + 1 := by omega
    have hshift : ∀ x : Fin r,
        ((blockStep r k t hr x).val + d) % r = if x.val < d then x.val + 1 else x.val := by
      intro x
      have hx := x.isLt
      dsimp [blockStep]
      by_cases hxd : x.val < d
      · have hlt_n : x.val + t < n := by omega
        rw [Nat.mod_eq_of_lt hlt_n, Nat.mod_add_mod,
            show x.val + t + d = x.val + 1 + k * r by omega,
            Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt (by omega)]
        simp [hxd]
      · have hge_n : n ≤ x.val + t := by omega
        have hmod_n : (x.val + t) % n = x.val - d := by
          rw [show x.val + t = (x.val - d) + n by omega,
              Nat.add_mod_right, Nat.mod_eq_of_lt (by omega)]
        rw [hmod_n, Nat.mod_eq_of_lt (by omega : x.val - d < r),
            show x.val - d + d = x.val by omega, Nat.mod_eq_of_lt hx]
        simp [hxd]
    by_cases hS'1 : S'.card ≤ 1
    · have hphiS' : phi r n hr S' = 0 := by simp only [phi, hS'1, ↓reduceIte]
      have hconst : ∀ x ∈ S, ∀ y ∈ S,
          (if x.val < d then x.val + 1 else x.val) = (if y.val < d then y.val + 1 else y.val) := by
        intro x hx y hy
        rw [← hshift x, ← hshift y]
        have heq : blockStep r k t hr x = blockStep r k t hr y :=
          Finset.card_le_one.mp hS'1 _ (Finset.mem_image_of_mem (blockStep r k t hr) hx)
            _ (Finset.mem_image_of_mem (blockStep r k t hr) hy)
        rw [heq]
      have hcov : ∀ x ∈ S, inArc ⟨d - 1, by omega⟩ ⟨d, by omega⟩ x := by
        intro x hx
        rcases Finset.one_lt_card.mp (by omega : 1 < S.card) with ⟨y1, hy1, y2, hy2, hne12⟩
        have ⟨y, hy, hyx⟩ : ∃ y ∈ S, y ≠ x :=
          if h : y1 = x then ⟨y2, hy2, fun h2 => hne12 (h.trans h2.symm)⟩ else ⟨y1, hy1, h⟩
        have hxy := hconst x hx y hy
        have hne_val : x.val ≠ y.val := fun h => hyx (Fin.ext h.symm)
        simp only [inArc, show d - 1 < d by omega, ↓reduceIte]
        split_ifs at hxy <;> omega
      have hne : (⟨d - 1, by omega⟩ : Fin r) ≠ ⟨d, by omega⟩ := by
        intro h; have := congrArg Fin.val h; dsimp at this; omega
      have hle := phi_le_arcCost hr hn_ge hne hcov
      have hcost : arcCost r n ⟨d - 1, by omega⟩ ⟨d, by omega⟩ = (n : ℤ) - (d : ℤ) + 1 := by
        simp only [arcCost, arcLen, arcOff, show d - 1 < d by omega, ↓reduceIte]
        have : d - (d - 1) = 1 := by omega
        rw [this]; push_cast; omega
      linarith
    · have hmin_mem := Finset.min'_mem ((coverPairs S').image (fun pq => arcCost r n pq.1 pq.2))
        ((coverPairs_nonempty hr S').image _)
      rcases Finset.mem_image.mp hmin_mem with ⟨⟨p', q'⟩, hp'q', hmin_eq⟩
      have hphiS' : phi r n hr S' = arcCost r n p' q' := by
        simp only [phi, hS'1, ↓reduceIte]; exact hmin_eq.symm
      rcases (Finset.mem_filter.mp hp'q').2 with ⟨hne', hcov'⟩
      let pt : Fin r := ⟨(p'.val + d) % r, Nat.mod_lt _ (by omega)⟩
      let qt : Fin r := ⟨(q'.val + d) % r, Nat.mod_lt _ (by omega)⟩
      have hpt_val : pt.val = if p'.val + d < r then p'.val + d else p'.val + d - r := by
        have := p'.isLt; dsimp [pt]; split_ifs with h
        · exact Nat.mod_eq_of_lt h
        · rw [Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt (by omega)]
      have hqt_val : qt.val = if q'.val + d < r then q'.val + d else q'.val + d - r := by
        have := q'.isLt; dsimp [qt]; split_ifs with h
        · exact Nat.mod_eq_of_lt h
        · rw [Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt (by omega)]
      have hne_t : pt ≠ qt := by
        intro hEq
        have h1 := congrArg Fin.val hEq
        rw [hpt_val, hqt_val] at h1
        have hp' := p'.isLt; have hq' := q'.isLt
        split_ifs at h1 <;> exact hne' (Fin.ext (by dsimp only; omega))
      -- Every `x ∈ S` has its shifted image `y := (if x < d then x + 1 else x) ∈ [pt, qt]`!
      have hT'_cov : ∀ x ∈ S,
          inArc pt qt ⟨if x.val < d then x.val + 1 else x.val, by have := x.isLt; split_ifs <;> omega⟩ := by
        intro x hxS
        have hx' := hcov' (blockStep r k t hr x) (Finset.mem_image_of_mem _ hxS)
        set z := blockStep r k t hr x
        have hz_lt := z.isLt; have hp' := p'.isLt; have hq' := q'.isLt
        have hzd : (z.val + d) % r = if x.val < d then x.val + 1 else x.val := hshift x
        have hz_val : (if x.val < d then x.val + 1 else x.val) =
            if z.val + d < r then z.val + d else z.val + d - r := by
          rw [← hzd]; split_ifs with h
          · exact Nat.mod_eq_of_lt h
          · rw [Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt (by omega)]
        simp only [inArc] at hx' ⊢
        rw [hz_val, hpt_val, hqt_val]
        split_ifs at hx' ⊢ <;> omega
      -- Now check the 5 cases of `PROOF.md` Subcase 2.1!
      have hp'_lt := p'.isLt; have hq'_lt := q'.isLt
      have hpt_lt := pt.isLt; have hqt_lt := qt.isLt
      have hne'_val : p'.val ≠ q'.val := fun h => hne' (Fin.ext h)
      have hne_t_val : pt.val ≠ qt.val := fun h => hne_t (Fin.ext h)
      by_cases hpt_lt_qt : pt.val < qt.val
      · by_cases hpd_lt : p'.val + d < r
        · -- **Item 1:** `pt < qt` and `p' + d < r` (so `pt = p' + d ≥ d ≥ 1`)
          have hpt_eq : pt.val = p'.val + d := by simp [hpt_val, hpd_lt]
          let p : Fin r := ⟨pt.val - 1, by omega⟩
          have hne : p ≠ qt := by intro h; have := congrArg Fin.val h; dsimp [p] at this; omega
          have hcov : ∀ x ∈ S, inArc p qt x := by
            intro x hx
            have htx := hT'_cov x hx
            simp only [inArc, hpt_lt_qt, ↓reduceIte, show p.val < qt.val by dsimp [p]; omega] at htx ⊢
            dsimp [p]; split_ifs at htx <;> omega
          have hle := phi_le_arcCost hr hn_ge hne hcov
          rw [hphiS']
          have hdiff : arcCost r n p qt - arcCost r n p' q' ≤ (n : ℤ) - (d : ℤ) + 1 := by
            have hqd_lt : q'.val + d < r := by
              by_contra hge
              have : qt.val = q'.val + d - r := by simp [hqt_val, hge]
              omega
            have hqt_eq : qt.val = q'.val + d := by simp [hqt_val, hqd_lt]
            have hpq' : p'.val < q'.val := by omega
            unfold arcCost arcLen arcOff
            simp only [show p.val < qt.val by dsimp [p]; omega, hpq', ↓reduceIte]
            dsimp [p]
            have hlen : qt.val - (pt.val - 1) = (q'.val - p'.val) + 1 := by omega
            rw [hlen]; push_cast; ring_nf; omega
          linarith
        · -- **Item 2:** `pt < qt` and `p' + d ≥ r` (`pt = p' + d - r`)
          have hpt_eq : pt.val = p'.val + d - r := by simp [hpt_val, hpd_lt]
          by_cases hpq' : p'.val < q'.val
          · have hqt_eq : qt.val = q'.val + d - r := by
              have hqge : ¬ q'.val + d < r := by omega
              simp [hqt_val, hqge]
            by_cases hpt0 : pt.val = 0
            · -- `pt = 0`, `qt < d`, `L + 1 ⊆ [1, qt]`, `|S| ≥ 2` ⇒ `qt ≥ 2`, pick `(0, qt - 1)`!
              have hqt2 : 2 ≤ qt.val := by
                have hsub : S ⊆ Finset.univ.filter (fun x : Fin r => x.val < qt.val) := by
                  intro x hx
                  have htx := hT'_cov x hx
                  simp only [inArc, hpt_lt_qt, ↓reduceIte] at htx
                  refine Finset.mem_filter.mpr ⟨Finset.mem_univ _, ?_⟩
                  split_ifs at htx <;> omega
                have hcard_le := Finset.card_le_card hsub
                have hfilt_le : (Finset.univ.filter (fun x : Fin r => x.val < qt.val)).card ≤ qt.val := by
                  let emb : Fin qt.val → Fin r := fun y => ⟨y.val, by have := y.isLt; omega⟩
                  have hsub2 : Finset.univ.filter (fun x : Fin r => x.val < qt.val) ⊆ Finset.univ.image emb := by
                    intro x hx; exact Finset.mem_image.mpr ⟨⟨x.val, (Finset.mem_filter.mp hx).2⟩, Finset.mem_univ _, Fin.ext rfl⟩
                  calc _ ≤ (Finset.univ.image emb).card := Finset.card_le_card hsub2
                    _ ≤ (Finset.univ : Finset (Fin qt.val)).card := Finset.card_image_le
                    _ = qt.val := by rw [Finset.card_univ, Fintype.card_fin]
                omega
              let p : Fin r := ⟨0, by omega⟩
              let q : Fin r := ⟨qt.val - 1, by omega⟩
              have hne : p ≠ q := by intro h; have := congrArg Fin.val h; dsimp [p, q] at this; omega
              have hcov : ∀ x ∈ S, inArc p q x := by
                intro x hx
                have htx := hT'_cov x hx
                simp only [inArc, hpt_lt_qt, ↓reduceIte, show p.val < q.val by dsimp [p, q]; omega] at htx ⊢
                dsimp [p, q]; split_ifs at htx <;> omega
              have hle := phi_le_arcCost hr hn_ge hne hcov
              rw [hphiS']
              have hdiff : arcCost r n p q - arcCost r n p' q' ≤ (n : ℤ) - (d : ℤ) + 1 := by
                unfold arcCost arcLen arcOff
                simp only [show p.val < q.val by dsimp [p, q]; omega, hpq', ↓reduceIte]
                dsimp [p, q]
                have hlen : qt.val - 1 + 1 = q'.val - p'.val := by omega
                have hlenz : ((qt.val - 1 : ℕ) : ℤ) + 1 = ((q'.val - p'.val : ℕ) : ℤ) := by omega
                have hmul : ((qt.val - 1 : ℕ) : ℤ) * (n : ℤ) + (n : ℤ) =
                    ((q'.val - p'.val : ℕ) : ℤ) * (n : ℤ) := by
                  linear_combination (n : ℤ) * hlenz
                omega
              linarith
            · -- `pt ≥ 1`: pick `(pt - 1, qt - 1)`
              let p : Fin r := ⟨pt.val - 1, by omega⟩
              let q : Fin r := ⟨qt.val - 1, by omega⟩
              have hne : p ≠ q := by intro h; have := congrArg Fin.val h; dsimp [p, q] at this; omega
              have hcov : ∀ x ∈ S, inArc p q x := by
                intro x hx
                have htx := hT'_cov x hx
                simp only [inArc, hpt_lt_qt, ↓reduceIte, show p.val < q.val by dsimp [p, q]; omega] at htx ⊢
                dsimp [p, q]; split_ifs at htx <;> omega
              have hle := phi_le_arcCost hr hn_ge hne hcov
              rw [hphiS']
              have hdiff : arcCost r n p q - arcCost r n p' q' ≤ (n : ℤ) - (d : ℤ) + 1 := by
                unfold arcCost arcLen arcOff
                simp only [show p.val < q.val by dsimp [p, q]; omega, hpq', ↓reduceIte]
                dsimp [p, q]
                have hlen : qt.val - 1 - (pt.val - 1) = q'.val - p'.val := by omega
                rw [hlen]; omega
              linarith
          · -- `p' > q'`:
            by_cases hpt0 : pt.val = 0
            · -- `pt = 0`: pick `(0, qt)`
              let p : Fin r := ⟨0, by omega⟩
              have hne : p ≠ qt := by intro h; have := congrArg Fin.val h; dsimp [p] at this; omega
              have hcov : ∀ x ∈ S, inArc p qt x := by
                intro x hx
                have htx := hT'_cov x hx
                simp only [inArc, hpt_lt_qt, ↓reduceIte, show p.val < qt.val by dsimp [p]; omega] at htx ⊢
                dsimp [p]; split_ifs at htx <;> omega
              have hle := phi_le_arcCost hr hn_ge hne hcov
              rw [hphiS']
              have hdiff : arcCost r n p qt - arcCost r n p' q' ≤ (n : ℤ) - (d : ℤ) + 1 := by
                unfold arcCost arcLen arcOff
                simp only [show p.val < qt.val by dsimp [p]; omega, hpq', ↓reduceIte]
                dsimp [p]
                have hlen : qt.val = r + q'.val - p'.val := by
                  rw [hqt_val] at hpt_lt_qt ⊢; split_ifs at hpt_lt_qt ⊢ <;> omega
                rw [hlen]; omega
              linarith
            · -- `pt ≥ 1`: pick `(pt - 1, qt)`
              let p : Fin r := ⟨pt.val - 1, by omega⟩
              have hne : p ≠ qt := by intro h; have := congrArg Fin.val h; dsimp [p] at this; omega
              have hcov : ∀ x ∈ S, inArc p qt x := by
                intro x hx
                have htx := hT'_cov x hx
                simp only [inArc, hpt_lt_qt, ↓reduceIte, show p.val < qt.val by dsimp [p]; omega] at htx ⊢
                dsimp [p]; split_ifs at htx <;> omega
              have hle := phi_le_arcCost hr hn_ge hne hcov
              rw [hphiS']
              have hdiff : arcCost r n p qt - arcCost r n p' q' ≤ (n : ℤ) - (d : ℤ) + 1 := by
                unfold arcCost arcLen arcOff
                simp only [show p.val < qt.val by dsimp [p]; omega, hpq', ↓reduceIte]
                dsimp [p]
                have hlen : qt.val - (pt.val - 1) = (r + q'.val - p'.val) + 1 := by
                  rw [hqt_val] at hpt_lt_qt ⊢; split_ifs at hpt_lt_qt ⊢ <;> omega
                rw [hlen]; push_cast; ring_nf; omega
              linarith
      · -- `pt > qt` (Items 3, 4, 5)
        by_cases h34 : d < pt.val ∨ d ≤ qt.val
        · -- **Items 3 & 4:** pick `(pt, qt)`
          have hcov : ∀ x ∈ S, inArc pt qt x := by
            intro x hx
            have htx := hT'_cov x hx
            simp only [inArc, hpt_lt_qt, ↓reduceIte] at htx ⊢
            split_ifs at htx <;> omega
          have hle := phi_le_arcCost hr hn_ge hne_t hcov
          rw [hphiS']
          have hdiff : arcCost r n pt qt - arcCost r n p' q' ≤ (n : ℤ) - (d : ℤ) + 1 := by
            have hlen_eq : arcLen r pt qt = arcLen r p' q' := by
              unfold arcLen; rw [hpt_val, hqt_val]; split_ifs <;> omega
            unfold arcCost; rw [hlen_eq]; unfold arcOff
            simp only [hpt_lt_qt, ↓reduceIte]
            rw [hpt_val] at hpt_lt_qt h34 ⊢
            rw [hqt_val] at hpt_lt_qt h34
            split_ifs at hpt_lt_qt h34 ⊢ <;> omega
          linarith
        · -- **Item 5:** `qt < pt ≤ d`! Pick `p := pt - 1`, `q := (qt - 1) mod r`.
          have hpt_le_d : pt.val ≤ d := by omega
          have hqt_lt_d : qt.val < d := by omega
          let p : Fin r := ⟨pt.val - 1, by omega⟩
          let q : Fin r := ⟨if qt.val = 0 then r - 1 else qt.val - 1, by split_ifs <;> omega⟩
          have hne : p ≠ q := by
            intro h; have h1 := congrArg Fin.val h; dsimp [p, q] at h1; split_ifs at h1 <;> omega
          have hcov : ∀ x ∈ S, inArc p q x := by
            intro x hx
            have htx := hT'_cov x hx
            simp only [inArc, hpt_lt_qt, ↓reduceIte] at htx
            simp only [inArc]
            dsimp [p, q]
            have hxlt := x.isLt
            split_ifs at htx ⊢ <;> omega
          have hle := phi_le_arcCost hr hn_ge hne hcov
          rw [hphiS']
          have hdiff : arcCost r n p q - arcCost r n p' q' ≤ (n : ℤ) - (d : ℤ) + 1 := by
            have hqge : ¬ q'.val + d < r := by
              intro h
              have hq1 : qt.val = q'.val + d := by simp [hqt_val, h]
              omega
            have hqt_eq : qt.val = q'.val + d - r := by simp [hqt_val, hqge]
            have hpt_cases : (p'.val = 0 ∧ pt.val = d) ∨ (r ≤ p'.val + d ∧ pt.val = p'.val + d - r) := by
              by_cases hpd : p'.val + d < r
              · have hp1 : pt.val = p'.val + d := by simp [hpt_val, hpd]
                left; omega
              · have hp1 : pt.val = p'.val + d - r := by simp [hpt_val, hpd]
                right; omega
            have hpq_eq : (arcLen r p q = arcLen r p' q' ∧
                arcOff r p q - arcOff r p' q' ≤ (n : ℤ) - (d : ℤ) + 1) := by
              clear hT'_cov hcov hcov' hmin_mem hmin_eq hshift hsub_mod hle hphiS'
              unfold arcLen arcOff; dsimp only [p, q]
              rcases hpt_cases with ⟨hp0, hptd⟩ | ⟨hpge, hpt_eq⟩
              · by_cases hqt0 : qt.val = 0
                · have h1 : pt.val - 1 < r - 1 := by omega
                  have h2 : p'.val < q'.val := by omega
                  simp only [hqt0, ↓reduceIte, h1, h2]
                  constructor <;> omega
                · have h1 : ¬ pt.val - 1 < qt.val - 1 := by omega
                  have h2 : p'.val < q'.val := by omega
                  simp only [hqt0, ↓reduceIte, h1, h2]
                  constructor <;> omega
              · by_cases hqt0 : qt.val = 0
                · have h1 : pt.val - 1 < r - 1 := by omega
                  have h2 : ¬ p'.val < q'.val := by omega
                  simp only [hqt0, ↓reduceIte, h1, h2]
                  constructor <;> omega
                · have h1 : ¬ pt.val - 1 < qt.val - 1 := by omega
                  have h2 : ¬ p'.val < q'.val := by omega
                  simp only [hqt0, ↓reduceIte, h1, h2]
                  constructor <;> omega
            unfold arcCost; rw [hpq_eq.1]; linarith
          linarith

/-- Induction over words starting from any subset `S ⊆ Fin r`:
    if `w` synchronizes `embR '' S` (image size `≤ 1`), then `Φ(S) ≤ w.length`. -/
lemma phi_le_word_length {r k : ℕ} (hr : 2 ≤ r) (hk : 1 ≤ k) :
    ∀ (m : ℕ) (w : List Bool) (_ : w.length = m) (S : Finset (Fin r)),
      (S.image (fun x => evalWord r k hr hk (embR hr hk x) w)).card ≤ 1 →
      phi r (k * r + 1) hr S ≤ (w.length : ℤ) := by
  set n := k * r + 1
  have hn_ge : r + 1 ≤ n := by have := Nat.le_mul_of_pos_left r (by omega : 0 < k); omega
  intro m
  induction m using Nat.strong_induction_on with
  | ind m ih =>
    intro w hlen S hsync
    by_cases hS1 : S.card ≤ 1
    · have hphi0 : phi r (k * r + 1) hr S = 0 := by simp only [phi, hS1, ↓reduceIte]
      omega
    · have hS2 : 2 ≤ S.card := by omega
      have hc_in : false ∈ w := by
        by_contra hno
        have hw_rep : w = List.replicate w.length true := by
          apply List.eq_replicate_iff.mpr
          refine ⟨rfl, fun b hb => ?_⟩
          cases b
          · exact absurd hb hno
          · rfl
        have hinj : Function.Injective (fun x : Fin r => evalWord r k hr hk (embR hr hk x) w) := by
          intro x y hEq
          dsimp only at hEq
          rw [hw_rep, evalWord_a_rep, evalWord_a_rep] at hEq
          have h1 : (x.val + w.length) % n = (y.val + w.length) % n := congrArg Fin.val hEq
          have h2 : (x.val + w.length % n) % n = (y.val + w.length % n) % n := by
            rw [Nat.add_mod_mod, Nat.add_mod_mod]; exact h1
          have hxlt : x.val < n := (embR hr hk x).isLt
          have hylt : y.val < n := (embR hr hk y).isLt
          have hwn : w.length % n < n := Nat.mod_lt _ (Nat.succ_pos _)
          have hsub_n : ∀ a : ℕ, n ≤ a → a < 2 * n → a % n = a - n := fun a hge hlt => by
            rw [Nat.mod_eq_sub_mod hge, Nat.mod_eq_of_lt (by omega)]
          by_cases ha : x.val + w.length % n < n <;> by_cases hb : y.val + w.length % n < n
          · rw [Nat.mod_eq_of_lt ha, Nat.mod_eq_of_lt hb] at h2; exact Fin.ext (by omega)
          · rw [Nat.mod_eq_of_lt ha, hsub_n (y.val + w.length % n) (by omega) (by omega)] at h2; omega
          · rw [hsub_n (x.val + w.length % n) (by omega) (by omega), Nat.mod_eq_of_lt hb] at h2; omega
          · rw [hsub_n (x.val + w.length % n) (by omega) (by omega),
                hsub_n (y.val + w.length % n) (by omega) (by omega)] at h2
            exact Fin.ext (by omega)
        rw [Finset.card_image_of_injective _ hinj] at hsync
        omega
      have hsplit : ∃ (t : ℕ) (tail : List Bool), w = List.replicate t true ++ false :: tail := by
        clear hlen ih hsync
        induction w with
        | nil => simp at hc_in
        | cons b rest ihw =>
          cases b
          · exact ⟨0, rest, rfl⟩
          · rcases ihw (by simpa using hc_in) with ⟨t, tail, hEq⟩
            exact ⟨t + 1, tail, by simp [List.replicate_succ, hEq]⟩
      rcases hsplit with ⟨t, tail, hwEq⟩
      have hlen_eq : w.length = t + 1 + tail.length := by
        rw [hwEq]; simp [List.length_append, List.length_replicate]; omega
      by_cases ht0 : t = 0
      · subst ht0
        have htail_sync : (S.image (fun x => evalWord r k hr hk (embR hr hk x) tail)).card ≤ 1 := by
          have heq_img : S.image (fun x => evalWord r k hr hk (embR hr hk x) w) =
              S.image (fun x => evalWord r k hr hk (embR hr hk x) tail) := by
            refine Finset.image_congr fun x _ => ?_
            rw [hwEq, List.replicate_zero, List.nil_append, evalWord_cons]
            have hc_fix : step r k hr hk (embR hr hk x) false = embR hr hk x := by
              simp [step, stepC, embR, Nat.mod_eq_of_lt x.isLt]
            rw [hc_fix]
          rw [← heq_img]; exact hsync
        have hih := ih tail.length (by omega) tail rfl S htail_sync
        omega
      · by_cases htn : n ≤ t
        · let w' := List.replicate (t - n) true ++ false :: tail
          have hw'_sync : (S.image (fun x => evalWord r k hr hk (embR hr hk x) w')).card ≤ 1 := by
            have heq_img : S.image (fun x => evalWord r k hr hk (embR hr hk x) w) =
                S.image (fun x => evalWord r k hr hk (embR hr hk x) w') := by
              refine Finset.image_congr fun x _ => ?_
              rw [hwEq, evalWord_append, evalWord_a_rep]
              dsimp [w']
              rw [evalWord_append, evalWord_a_rep]
              congr 1; apply Fin.ext; dsimp [n]
              rw [show (embR hr hk x).val + t = ((embR hr hk x).val + (t - n)) + n by omega,
                  Nat.add_mod_right]
            rw [← heq_img]; exact hsync
          have hw'_len : w'.length = t - n + 1 + tail.length := by
            dsimp [w']; simp [List.length_append, List.length_replicate]; omega
          have hih := ih w'.length (by omega) w' rfl S hw'_sync
          omega
        · set S' := S.image (blockStep r k t hr)
          have htail_sync : (S'.image (fun y => evalWord r k hr hk (embR hr hk y) tail)).card ≤ 1 := by
            have heq_img : S.image (fun x => evalWord r k hr hk (embR hr hk x) w) =
                S'.image (fun y => evalWord r k hr hk (embR hr hk y) tail) := by
              rw [Finset.image_image]
              refine Finset.image_congr fun x _ => ?_
              have hw_assoc : w = (List.replicate t true ++ [false]) ++ tail := by
                rw [hwEq]; simp [List.append_assoc]
              rw [hw_assoc, evalWord_append, embR_blockStep]
              rfl
            rw [← heq_img]; exact hsync
          have hih := ih tail.length (by omega) tail rfl S' htail_sync
          have hstep := claim2_step_bound (r := r) (k := k) (t := t) hr hk (by omega) (by dsimp [n] at htn; omega) S hS2
          dsimp [S'] at hih
          omega

/-- **Theorem 1 (Lower Bound):** Every synchronizing word of `A_{r, k}` has length `≥ (r - 1) * n + 1`. -/
theorem Ark_reset_length_ge {r k : ℕ} (hr : 2 ≤ r) (hk : 1 ≤ k) :
    ∀ (m : ℕ) (w : List Bool) (_ : w.length = m) (q₀ : Fin (k * r + 1)),
      (∀ i : Fin (k * r + 1), evalWord r k hr hk i w = q₀) →
      (r - 1) * (k * r + 1) + 1 ≤ w.length := by
  set n := k * r + 1
  have hn_ge : r + 1 ≤ n := by have := Nat.le_mul_of_pos_left r (by omega : 0 < k); omega
  intro m
  induction m using Nat.strong_induction_on with
  | ind m ih =>
    intro w hlen q₀ hsync
    cases w with
    | nil =>
      exfalso
      have h0 := hsync ⟨0, by omega⟩
      have h1 := hsync ⟨1, by omega⟩
      simp only [evalWord_nil] at h0 h1
      have := congrArg Fin.val (h0.trans h1.symm); dsimp at this; omega
    | cons b rest =>
      cases b
      · have hsync_rest : ((Finset.univ : Finset (Fin r)).image
            (fun x => evalWord r k hr hk (embR hr hk x) rest)).card ≤ 1 := by
          refine Finset.card_le_one.mpr ?_
          intro a ha b hb
          rcases Finset.mem_image.mp ha with ⟨x, _, rfl⟩
          rcases Finset.mem_image.mp hb with ⟨y, _, rfl⟩
          have hx := hsync (embR hr hk x)
          have hy := hsync (embR hr hk y)
          rw [evalWord_cons] at hx hy
          have hcx : step r k hr hk (embR hr hk x) false = embR hr hk x := by
            simp [step, stepC, embR, Nat.mod_eq_of_lt x.isLt]
          have hcy : step r k hr hk (embR hr hk y) false = embR hr hk y := by
            simp [step, stepC, embR, Nat.mod_eq_of_lt y.isLt]
          rw [hcx] at hx; rw [hcy] at hy
          exact hx.trans hy.symm
        have hphi := phi_le_word_length hr hk rest.length rest rfl Finset.univ hsync_rest
        rw [claim1_phi_univ hr (by dsimp [n] at hn_ge; exact hn_ge)] at hphi
        simp only [List.length_cons]
        have hphi_nat : (r - 1) * (k * r + 1) ≤ rest.length := by exact_mod_cast hphi
        omega
      · have hsync_rest : ∀ j : Fin n, evalWord r k hr hk j rest = q₀ := by
          intro j
          rcases (stepA_bijective r k).2 j with ⟨i, rfl⟩
          have hi := hsync i
          simpa [evalWord_cons, step] using hi
        have hih := ih rest.length (by simp at hlen; omega) rest rfl q₀ hsync_rest
        simp only [List.length_cons]; omega

/-- **Main Theorem 1 (`targets/volkov-2508.15655-a7-small-rank`):**
    For all `r ≥ 2` and `k ≥ 1` (`n = k * r + 1`), `A_{r, k}` is circular, strongly connected,
    has letter `c` of exact rank `r`, and has **exact** reset threshold `(r - 1) * n + 1`. -/
theorem theorem1_Ark_exact {r k : ℕ} (hr : 2 ≤ r) (hk : 1 ≤ k) :
    (Finset.univ.image (stepC r k hr hk)).card = r ∧
    (∀ i j : Fin (k * r + 1), ∃ w : List Bool, evalWord r k hr hk i w = j) ∧
    (∃ w : List Bool, w.length = (r - 1) * (k * r + 1) + 1 ∧
      ∀ i : Fin (k * r + 1), evalWord r k hr hk i w = ⟨0, Nat.succ_pos _⟩) ∧
    (∀ (w : List Bool) (q₀ : Fin (k * r + 1)),
      (∀ i : Fin (k * r + 1), evalWord r k hr hk i w = q₀) →
      (r - 1) * (k * r + 1) + 1 ≤ w.length) :=
  ⟨stepC_image_card hr hk,
   fun i j => Ark_strongly_connected hr hk i j,
   ⟨resetWord r k, resetWord_length r k, fun i => resetWord_resets hr hk i⟩,
   fun w q₀ hsync => Ark_reset_length_ge hr hk w.length w rfl q₀ hsync⟩

/-! ## Section 4: Corollaries 1, 2, 3 (Class A7 for All `n ≥ 6` & Pin's `1 + log₂ n` Class) -/

/-- **Corollary 1 (Class A7, Strongly Connected & Circular):**
    Whenever `r^3 ≤ 6 * (k * r)` (`r ≥ 2, k ≥ 1`), `A_{r, k}` satisfies the Class A7 bound
    `r^3 ≤ 6 * n - 6` (`|Q · c| ≤ ∛(6n - 6)`) with exact `rt = (r - 1) * n + 1`. -/
theorem corollary1_class_A7_circular {r k : ℕ} (hr : 2 ≤ r) (hk : 1 ≤ k)
    (hA7 : r ^ 3 ≤ 6 * (k * r)) :
    let n := k * r + 1
    r ^ 3 ≤ 6 * n - 6 ∧
    (Finset.univ.image (stepC r k hr hk)).card = r ∧
    (∀ i j : Fin n, ∃ w : List Bool, evalWord r k hr hk i w = j) ∧
    (∃ w : List Bool, w.length = (r - 1) * n + 1 ∧
      ∀ i : Fin n, evalWord r k hr hk i w = ⟨0, Nat.succ_pos _⟩) ∧
    (∀ (w : List Bool) (q₀ : Fin n),
      (∀ i : Fin n, evalWord r k hr hk i w = q₀) → (r - 1) * n + 1 ≤ w.length) :=
  ⟨by omega, theorem1_Ark_exact hr hk⟩

/-- Padded binary DFA `B_{r, k, n}` on `Fin n` (`m = k * r + 1 ≤ n`): agrees with `A_{r, k}` on
    `{0, ..., m - 1}` and sends all `j ∈ {m, ..., n - 1}` to `0` under both `a` and `c`. -/
def stepB (r k n : ℕ) (hr : 2 ≤ r) (hk : 1 ≤ k) (hmn : k * r + 1 ≤ n)
    (j : Fin n) (b : Bool) : Fin n :=
  if h : j.val < k * r + 1 then
    ⟨(step r k hr hk ⟨j.val, h⟩ b).val, by have := (step r k hr hk ⟨j.val, h⟩ b).isLt; omega⟩
  else ⟨0, by omega⟩

def evalB (r k n : ℕ) (hr : 2 ≤ r) (hk : 1 ≤ k) (hmn : k * r + 1 ≤ n)
    (j : Fin n) (w : List Bool) : Fin n :=
  w.foldl (stepB r k n hr hk hmn) j

lemma evalB_lt {r k n : ℕ} (hr : 2 ≤ r) (hk : 1 ≤ k) (hmn : k * r + 1 ≤ n)
    (i : Fin (k * r + 1)) (w : List Bool) :
    evalB r k n hr hk hmn ⟨i.val, by have := i.isLt; omega⟩ w =
      ⟨(evalWord r k hr hk i w).val, by have := (evalWord r k hr hk i w).isLt; omega⟩ := by
  induction w generalizing i with
  | nil => rfl
  | cons b rest ih =>
    simp only [evalB, List.foldl_cons, stepB, i.isLt, ↓reduceDIte]
    exact ih (step r k hr hk i b)

lemma stepB_c_image_card {r k n : ℕ} (hr : 2 ≤ r) (hk : 1 ≤ k) (hmn : k * r + 1 ≤ n) :
    (Finset.univ.image (fun j : Fin n => stepB r k n hr hk hmn j false)).card = r := by
  have hrn : r ≤ k * r := Nat.le_mul_of_pos_left r (by omega)
  let emb : Fin r → Fin n := fun x => ⟨x.val, by have := x.isLt; omega⟩
  have hemb_inj : Function.Injective emb := fun a b h => Fin.ext (by simpa [emb] using congrArg Fin.val h)
  have hset : Finset.univ.image (fun j : Fin n => stepB r k n hr hk hmn j false) =
      Finset.univ.image emb := by
    ext x
    simp only [Finset.mem_image, Finset.mem_univ, true_and, emb]
    constructor
    · rintro ⟨j, rfl⟩
      simp only [stepB]
      split_ifs with hj
      · refine ⟨⟨j.val % r, Nat.mod_lt _ (by omega)⟩, by simp [step, stepC]⟩
      · exact ⟨⟨0, by omega⟩, rfl⟩
    · rintro ⟨y, rfl⟩
      refine ⟨⟨y.val, by have := y.isLt; omega⟩, ?_⟩
      simp only [stepB, show y.val < k * r + 1 by have := y.isLt; omega, ↓reduceDIte,
                 step, Bool.false_eq_true, ↓reduceIte, stepC]
      exact Fin.ext (by dsimp; exact Nat.mod_eq_of_lt y.isLt)
  rw [hset, Finset.card_image_of_injective _ hemb_inj, Finset.card_univ, Fintype.card_fin]

lemma evalB_resetWord {r k n : ℕ} (hr : 2 ≤ r) (hk : 1 ≤ k) (hmn : k * r + 1 ≤ n) (j : Fin n) :
    evalB r k n hr hk hmn j (resetWord r k) = ⟨0, by omega⟩ := by
  unfold resetWord
  simp only [evalB, List.foldl_cons]
  have h0 : (stepB r k n hr hk hmn j false).val < k * r + 1 := by
    simp only [stepB]; split_ifs with h
    · exact (step r k hr hk ⟨j.val, h⟩ false).isLt
    · dsimp; omega
  let i0 : Fin (k * r + 1) := ⟨(stepB r k n hr hk hmn j false).val, h0⟩
  have hstep_eq : stepB r k n hr hk hmn j false = ⟨i0.val, by have := i0.isLt; omega⟩ := rfl
  rw [hstep_eq]
  change evalB r k n hr hk hmn ⟨i0.val, _⟩ (repeatBlock r k (r - 1)) = ⟨0, by omega⟩
  rw [evalB_lt]
  have hi0_lt : i0.val < r := by
    dsimp [i0, stepB]; split_ifs with h
    · simp only [step, Bool.false_eq_true, ↓reduceIte, stepC]; exact Nat.mod_lt _ (by omega)
    · dsimp; omega
  have hc_fix : evalWord r k hr hk i0 (false :: repeatBlock r k (r - 1)) =
      evalWord r k hr hk i0 (repeatBlock r k (r - 1)) := by
    rw [evalWord_cons]
    have : step r k hr hk i0 false = i0 := by simp [step, stepC, Nat.mod_eq_of_lt hi0_lt]
    rw [this]
  have hres := resetWord_resets hr hk i0
  unfold resetWord at hres
  rw [hc_fix] at hres
  exact Fin.ext (by simpa using congrArg Fin.val hres)

lemma evalB_reset_length_ge {r k n : ℕ} (hr : 2 ≤ r) (hk : 1 ≤ k) (hmn : k * r + 1 ≤ n)
    (w : List Bool) (q₀ : Fin n) (hsync : ∀ j : Fin n, evalB r k n hr hk hmn j w = q₀) :
    (r - 1) * (k * r + 1) + 1 ≤ w.length := by
  have h0 := hsync ⟨0, by omega⟩
  rw [evalB_lt hr hk hmn ⟨0, Nat.succ_pos _⟩ w] at h0
  let q' : Fin (k * r + 1) := evalWord r k hr hk ⟨0, Nat.succ_pos _⟩ w
  apply Ark_reset_length_ge hr hk w.length w rfl q'
  intro i
  have hi := hsync ⟨i.val, by have := i.isLt; omega⟩
  rw [evalB_lt hr hk hmn i w] at hi
  exact Fin.ext (by simpa [q'] using congrArg Fin.val (hi.trans h0.symm))

/-- **Corollary 2 (Class A7, All Integers `n ≥ 6`):**
    For every `n ≥ 6`, there exists `r ≥ 2` maximal with `r^3 ≤ 6 * n - 6` (`(r + 1)^3 > 6 * n - 6`),
    `k = (n - 1) / r ≥ 1`, `m = k * r + 1 ∈ [n - r + 1, n]`, and a binary DFA `B_{r,k,n}` on `Fin n`
    with `|Q · c| = r` (`r^3 ≤ 6n - 6`) and **exact** reset threshold
    `rt = (r - 1) * m + 1 ≥ (r - 1) * (n - r + 1) + 1`. -/
theorem corollary2_class_A7_all_n (n : ℕ) (hn : 6 ≤ n) :
    ∃ (r k : ℕ) (hr : 2 ≤ r) (hk : 1 ≤ k) (hmn : k * r + 1 ≤ n),
      r ^ 3 ≤ 6 * n - 6 ∧
      6 * n - 6 < (r + 1) ^ 3 ∧
      n - r + 1 ≤ k * r + 1 ∧
      (Finset.univ.image (fun j : Fin n => stepB r k n hr hk hmn j false)).card = r ∧
      (∃ w : List Bool, w.length = (r - 1) * (k * r + 1) + 1 ∧
        ∀ j : Fin n, evalB r k n hr hk hmn j w = ⟨0, by omega⟩) ∧
      (∀ (w : List Bool) (q₀ : Fin n),
        (∀ j : Fin n, evalB r k n hr hk hmn j w = q₀) →
        (r - 1) * (k * r + 1) + 1 ≤ w.length) ∧
      (r - 1) * (n - r + 1) + 1 ≤ (r - 1) * (k * r + 1) + 1 := by
  let S : Finset ℕ := (Finset.range (6 * n - 5)).filter (fun r => r ^ 3 ≤ 6 * n - 6)
  have h2mem : 2 ∈ S := by
    refine Finset.mem_filter.mpr ⟨Finset.mem_range.mpr (by omega), by omega⟩
  let r := S.max' ⟨2, h2mem⟩
  have hr_mem : r ∈ S := Finset.max'_mem S ⟨2, h2mem⟩
  have hr2 : 2 ≤ r := Finset.le_max' S 2 h2mem
  have hr_cube : r ^ 3 ≤ 6 * n - 6 := (Finset.mem_filter.mp hr_mem).2
  have hr_max : 6 * n - 6 < (r + 1) ^ 3 := by
    by_contra hle
    push Not at hle
    have hlt_range : r + 1 < 6 * n - 5 := by
      have h1 : r + 1 ≤ (r + 1) ^ 3 :=
        calc r + 1 = (r + 1) ^ 1 := (pow_one _).symm
          _ ≤ (r + 1) ^ 3 := Nat.pow_le_pow_right (by omega) (by omega)
      omega
    have hmem : r + 1 ∈ S := Finset.mem_filter.mpr ⟨Finset.mem_range.mpr hlt_range, hle⟩
    have := Finset.le_max' S (r + 1) hmem
    omega
  have hr_le_n1 : r ≤ n - 1 := by
    by_contra hgt
    push Not at hgt
    have h1 : n ^ 3 ≤ r ^ 3 := Nat.pow_le_pow_left (by omega) 3
    have h2 : n ^ 3 = n * n * n := by ring
    have h3 : 6 * n < n * n * n := by
      have : 36 ≤ n * n := by nlinarith
      nlinarith
    omega
  let k := (n - 1) / r
  have hk1 : 1 ≤ k := Nat.div_pos hr_le_n1 (by omega)
  have hmn : k * r + 1 ≤ n := by
    have : k * r ≤ n - 1 := by simpa [mul_comm] using Nat.mul_div_le (n - 1) r
    omega
  have hge : n - r + 1 ≤ k * r + 1 := by
    have hdm : r * k + (n - 1) % r = n - 1 := Nat.div_add_mod (n - 1) r
    have hmod : (n - 1) % r < r := Nat.mod_lt _ (by omega)
    have hcomm : r * k = k * r := mul_comm r k
    omega
  exact ⟨r, k, hr2, hk1, hmn, hr_cube, hr_max, hge,
    stepB_c_image_card hr2 hk1 hmn,
    ⟨resetWord r k, resetWord_length r k, fun j => evalB_resetWord hr2 hk1 hmn j⟩,
    fun w q₀ hsync => evalB_reset_length_ge hr2 hk1 hmn w q₀ hsync,
    Nat.add_le_add_right (Nat.mul_le_mul_left (r - 1) hge) 1⟩

/-- **Corollary 3 (Pin 1978b Class, `|Q · c| ≤ 1 + ⌊log₂ n⌋`, All `n ≥ 4`):**
    For every `n ≥ 4` with `r := 1 + Nat.log 2 n`, `B_{r, k, n}` has `|Q · c| = r` (`2^(r-1) ≤ n`)
    and exact reset threshold `(r - 1) * (k * r + 1) + 1`. -/
theorem corollary3_pin_log_class (n : ℕ) (hn : 4 ≤ n) :
    let r := 1 + Nat.log 2 n
    ∃ (k : ℕ) (hr : 2 ≤ r) (hk : 1 ≤ k) (hmn : k * r + 1 ≤ n),
      2 ^ (r - 1) ≤ n ∧
      n < 2 ^ r ∧
      (Finset.univ.image (fun j : Fin n => stepB r k n hr hk hmn j false)).card = r ∧
      (∃ w : List Bool, w.length = (r - 1) * (k * r + 1) + 1 ∧
        ∀ j : Fin n, evalB r k n hr hk hmn j w = ⟨0, by omega⟩) ∧
      (∀ (w : List Bool) (q₀ : Fin n),
        (∀ j : Fin n, evalB r k n hr hk hmn j w = q₀) →
        (r - 1) * (k * r + 1) + 1 ≤ w.length) := by
  intro r
  have hlog_ge : 1 ≤ Nat.log 2 n := by
    have h1 : Nat.log 2 2 ≤ Nat.log 2 n := Nat.log_mono_right (by omega)
    have h2 : Nat.log 2 2 = 1 := by decide
    omega
  have hr2 : 2 ≤ r := by dsimp [r]; omega
  have hpow : 2 ^ (r - 1) ≤ n := by
    have hsub : r - 1 = Nat.log 2 n := by dsimp [r]; omega
    rw [hsub]
    exact Nat.pow_log_le_self 2 (by omega)
  have hpow_lt : n < 2 ^ r := by
    have hadd : r = Nat.log 2 n + 1 := by dsimp [r]; omega
    rw [hadd]
    exact Nat.lt_pow_succ_log_self (by omega) n
  have hr_le_n1 : r ≤ n - 1 := by
    have h2 : ∀ a : ℕ, 2 ≤ a → a + 2 ≤ 2 ^ a := by
      intro a ha
      induction a with
      | zero => omega
      | succ a ih =>
        by_cases ha1 : a = 1
        · subst ha1; norm_num
        · have := ih (by omega)
          rw [Nat.pow_succ]; omega
    by_cases hl : 2 ≤ Nat.log 2 n
    · have := h2 (Nat.log 2 n) hl
      have : 2 ^ Nat.log 2 n ≤ n := Nat.pow_log_le_self 2 (by omega)
      dsimp [r]; omega
    · dsimp [r]; omega
  let k := (n - 1) / r
  have hk1 : 1 ≤ k := Nat.div_pos hr_le_n1 (by omega)
  have hmn : k * r + 1 ≤ n := by
    have : k * r ≤ n - 1 := by simpa [mul_comm] using Nat.mul_div_le (n - 1) r
    omega
  exact ⟨k, hr2, hk1, hmn, hpow, hpow_lt,
    stepB_c_image_card hr2 hk1 hmn,
    ⟨resetWord r k, resetWord_length r k, fun j => evalB_resetWord hr2 hk1 hmn j⟩,
    fun w q₀ hsync => evalB_reset_length_ge hr2 hk1 hmn w q₀ hsync⟩

/-- Circularity witness: `stepA` acts as a single `n`-cycle (transitive of exact period `n`). -/
lemma stepA_single_cycle {r k : ℕ} (hr : 2 ≤ r) (hk : 1 ≤ k) (i : Fin (k * r + 1)) :
    (∀ j : Fin (k * r + 1), ∃ t < k * r + 1, evalWord r k hr hk i (List.replicate t true) = j) ∧
    (∀ t : ℕ, 0 < t → t < k * r + 1 → evalWord r k hr hk i (List.replicate t true) ≠ i) := by
  constructor
  · intro j
    let t := (j.val + (k * r + 1) - i.val) % (k * r + 1)
    refine ⟨t, Nat.mod_lt _ (Nat.succ_pos _), ?_⟩
    rw [evalWord_a_rep]
    apply Fin.ext; dsimp [t]
    rw [Nat.add_mod_mod, show i.val + (j.val + (k * r + 1) - i.val) = j.val + (k * r + 1) by
          have := i.isLt; omega,
        Nat.add_mod_right, Nat.mod_eq_of_lt j.isLt]
  · intro t ht0 htn heq
    rw [evalWord_a_rep] at heq
    have hval := congrArg Fin.val heq
    dsimp at hval
    have hi := i.isLt
    by_cases hsum : i.val + t < k * r + 1
    · rw [Nat.mod_eq_of_lt hsum] at hval; omega
    · have hsub : (i.val + t) % (k * r + 1) = i.val + t - (k * r + 1) := by
        rw [Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt (by omega)]
      omega

end OpenMath.Volkov250815655A7SmallRank
