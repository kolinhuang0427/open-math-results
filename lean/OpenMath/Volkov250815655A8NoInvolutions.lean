import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic

/-!
# Quadratic Reset-Threshold Lower Bound `(n^2 + 2n - 7) / 4` for Binary Synchronizing Automata without Involutions (`arXiv:2508.15655v4` Item A8)

Formalization of `targets/volkov-2508.15655-a8-no-involutions/PROOF.md`, shattering the 16-year-old
linear lower bound `n + ⌊n / 2⌋ - 2` (Ananichev 2010) recorded in M. V. Volkov,
*List of Results on the Černý Conjecture and Reset Thresholds for Synchronizing Automata*
(`arXiv:2508.15655v4`, §2 Item A8, lines 437–448).

## Main Theorems

1. `theorem_Im_exact`: For every odd integer `m ≥ 3` (`n = 2m + 1`), the explicit binary complete
   DFA `I_m` on `State m` (`Fintype.card (State m) = 2 * m + 1`) satisfies:
   - **Involution-free (`Im_no_involutions`):** for every state `q` and word `w : List Bool`,
     `evalWord m q (w ++ w) = q → evalWord m q w = q`.
   - **Exact upper bound (`resetWord_resets`, `resetWord_length`):** the explicit word
     `W = b^m (a b^{m+1})^{m-1} a` has length `m^2 + 2m - 1` (`4 * |W| = n^2 + 2n - 7`)
     and resets every state to `State.sink`.
   - **Exact lower bound (`Im_reset_length_ge`):** every synchronizing word `w` of `I_m` has
     length `≥ m^2 + 2m - 1`, proved via the `1`-Lipschitz potential `potential m` on all subsets.
2. `corollary_all_n_ge_7`: For **every** integer `n ≥ 7`, there exists an explicit binary complete
   DFA on `n` states (`PaddedState m r` with `2 * m + 1 + r = n`, `m ≥ 3` odd, `r ≤ 3`) that is
   involution-free and synchronizing, with every synchronizing word having length
   `L ≥ m^2 + 2m - 1`, satisfying `4 * L + 4 * n + 4 ≥ n^2` (`L ≥ n^2 / 4 - n - 1`) and strictly
   beating Ananichev (2010): `L > n + n / 2 - 2`.
-/

namespace OpenMath.Volkov250815655A8NoInvolutions

/-! ## Section 1: The Binary Automaton `I_m` (Shifted Coordinates `k = j + m ∈ Fin (2*m)`) -/

/-- States of `I_m`: `sink` is the zero state `s`, and `node k` (`k : Fin (2*m)`) represents
    `j = k - m ∈ {-m, ..., m - 1}`, so `k < m` is `T = {-m, ..., -1}` and `m ≤ k` is
    `C = {0, ..., m - 1}`. -/
inductive State (m : ℕ) where
  | sink : State m
  | node (k : Fin (2 * m)) : State m
  deriving DecidableEq

def stateEquiv (m : ℕ) : State m ≃ Unit ⊕ Fin (2 * m) where
  toFun
    | State.sink => Sum.inl ()
    | State.node k => Sum.inr k
  invFun
    | Sum.inl () => State.sink
    | Sum.inr k => State.node k
  left_inv := by rintro (_ | k) <;> rfl
  right_inv := by rintro (⟨⟩ | k) <;> rfl

instance (m : ℕ) : Fintype (State m) :=
  Fintype.ofEquiv _ (stateEquiv m).symm

lemma card_State (m : ℕ) : Fintype.card (State m) = 2 * m + 1 := by
  rw [Fintype.card_congr (stateEquiv m)]
  simp only [Fintype.card_sum, Fintype.card_unit, Fintype.card_fin]
  omega

/-- Letter `a` (`false`): fixes `sink` and `T` (`k < m`), maps `C \ {m - 1}` (`m ≤ k < 2m - 1`)
    to `k - m`, and sends `2m - 1` (`j = m - 1`) to `sink`. -/
def stepA (m : ℕ) : State m → State m
  | State.sink => State.sink
  | State.node k =>
    if h1 : k.val < m then State.node k
    else if h2 : k.val < 2 * m - 1 then State.node ⟨k.val - m, by have := k.isLt; omega⟩
    else State.sink

/-- Letter `b` (`true`): fixes `sink`, increments `k < 2m - 1` by `+1`, and wraps `2m - 1`
    back to `m` (`j = 0`). -/
def stepB (m : ℕ) (hm : 1 ≤ m) : State m → State m
  | State.sink => State.sink
  | State.node k =>
    if h : k.val < 2 * m - 1 then State.node ⟨k.val + 1, by omega⟩
    else State.node ⟨m, by omega⟩

/-- Single-letter transition (`false = a`, `true = b`). -/
def step (m : ℕ) (hm : 1 ≤ m) (q : State m) (c : Bool) : State m :=
  if c then stepB m hm q else stepA m q

/-- Extended transition `q · w`. -/
def evalWord (m : ℕ) (hm : 1 ≤ m) (q : State m) (w : List Bool) : State m :=
  w.foldl (step m hm) q

lemma evalWord_nil {m : ℕ} (hm : 1 ≤ m) (q : State m) : evalWord m hm q [] = q := rfl

lemma evalWord_cons {m : ℕ} (hm : 1 ≤ m) (q : State m) (c : Bool) (w : List Bool) :
    evalWord m hm q (c :: w) = evalWord m hm (step m hm q c) w := rfl

lemma evalWord_append {m : ℕ} (hm : 1 ≤ m) (q : State m) (u v : List Bool) :
    evalWord m hm q (u ++ v) = evalWord m hm (evalWord m hm q u) v :=
  List.foldl_append

lemma evalWord_sink {m : ℕ} (hm : 1 ≤ m) (w : List Bool) :
    evalWord m hm State.sink w = State.sink := by
  induction w with
  | nil => rfl
  | cons c rest ih =>
    rw [evalWord_cons]
    have hstep : step m hm State.sink c = State.sink := by cases c <;> rfl
    rw [hstep, ih]

/-- Count of occurrences of letter `b` (`true`) in a word `w`. -/
def countB (w : List Bool) : ℕ := (w.filter (fun c => c)).length

lemma countB_nil : countB [] = 0 := rfl

lemma countB_cons (c : Bool) (w : List Bool) :
    countB (c :: w) = (if c then 1 else 0) + countB w := by
  cases c <;> simp [countB]
  omega

lemma countB_append (u v : List Bool) : countB (u ++ v) = countB u + countB v := by
  simp [countB, List.filter_append]

/-! ## Section 2: Proof that `I_m` Is Without Involutions (All Odd `m ≥ 3`) -/

/-- Modular projection invariant: whenever `q · w = node k'`, `q = node k` and
    `k' % m = (k + countB w) % m`. -/
lemma evalWord_mod_invariant {m : ℕ} (hm : 1 ≤ m) (w : List Bool) (q : State m) (k' : Fin (2 * m))
    (heq : evalWord m hm q w = State.node k') :
    ∃ k : Fin (2 * m), q = State.node k ∧ k'.val % m = (k.val + countB w) % m := by
  induction w generalizing q with
  | nil =>
    cases q with
    | sink => simp [evalWord] at heq
    | node k =>
      simp only [evalWord, List.foldl_nil, State.node.injEq] at heq
      subst heq
      exact ⟨k, rfl, by simp [countB]⟩
  | cons c rest ih =>
    rw [evalWord_cons] at heq
    rcases ih (step m hm q c) heq with ⟨k1, hstep, hmod⟩
    cases q with
    | sink =>
      have : step m hm State.sink c = State.sink := by cases c <;> rfl
      rw [this] at hstep; cases hstep
    | node k =>
      refine ⟨k, rfl, ?_⟩
      rw [countB_cons]
      cases c
      · -- letter `a` (`false`)
        simp only [step, Bool.false_eq_true, ↓reduceIte, zero_add, stepA] at hstep ⊢
        by_cases h1 : k.val < m
        · simp only [h1, ↓reduceDIte, State.node.injEq] at hstep
          rw [← hstep] at hmod
          exact hmod
        · by_cases h2 : k.val < 2 * m - 1
          · simp only [h1, h2, ↓reduceDIte, State.node.injEq] at hstep
            have hk1 : k1.val = k.val - m := congrArg Fin.val hstep.symm
            rw [hmod, hk1]
            have hadd : k.val - m + countB rest + m = k.val + countB rest := by omega
            rw [← hadd, Nat.add_mod_right]
          · simp only [h1, h2, ↓reduceDIte] at hstep; cases hstep
      · -- letter `b` (`true`)
        simp only [step, ↓reduceIte, stepB] at hstep ⊢
        by_cases h1 : k.val < 2 * m - 1
        · simp only [h1, ↓reduceDIte, State.node.injEq] at hstep
          have hk1 : k1.val = k.val + 1 := congrArg Fin.val hstep.symm
          rw [hmod, hk1]
          congr 1; omega
        · simp only [h1, ↓reduceDIte, State.node.injEq] at hstep
          have hk1 : k1.val = m := congrArg Fin.val hstep.symm
          have hk_eq : k.val = 2 * m - 1 := by have := k.isLt; omega
          rw [hmod, hk1]
          have hadd : m + countB rest + m = k.val + (1 + countB rest) := by omega
          rw [← hadd, Nat.add_mod_right]

/-- Action of `b^d` on `node k`:
    - stays inside `C` (`m ≤ k'`) whenever `m ≤ k`;
    - maps `[0, m)` (`T`) into the consecutive `m`-window `[min d m, min d m + m)`. -/
lemma evalWord_b_replicate_C {m : ℕ} (hm : 1 ≤ m) (d : ℕ) (k : Fin (2 * m)) (hk : m ≤ k.val) :
    ∃ k' : Fin (2 * m), evalWord m hm (State.node k) (List.replicate d true) = State.node k' ∧
      m ≤ k'.val := by
  induction d generalizing k with
  | zero => exact ⟨k, rfl, hk⟩
  | succ d ih =>
    rw [List.replicate_succ, evalWord_cons]
    simp only [step, ↓reduceIte, stepB]
    by_cases h : k.val < 2 * m - 1
    · simp only [h, ↓reduceDIte]
      exact ih ⟨k.val + 1, by omega⟩ (by dsimp; omega)
    · simp only [h, ↓reduceDIte]
      exact ih ⟨m, by omega⟩ le_rfl

lemma evalWord_b_replicate_pos {m : ℕ} (hm : 1 ≤ m) (d : ℕ) (hd : 1 ≤ d) (k : Fin (2 * m))
    (hk : k.val < m) :
    ∃ k' : Fin (2 * m), evalWord m hm (State.node k) (List.replicate d true) = State.node k' ∧
      k.val < k'.val := by
  cases d with
  | zero => omega
  | succ d' =>
    rw [List.replicate_succ, evalWord_cons]
    have hlt : k.val < 2 * m - 1 := by omega
    simp only [step, ↓reduceIte, stepB, hlt, ↓reduceDIte]
    clear hd
    have hmono : ∀ (t : ℕ) (x : Fin (2 * m)), k.val < x.val →
        ∃ y : Fin (2 * m), evalWord m hm (State.node x) (List.replicate t true) = State.node y ∧
          k.val < y.val := by
      intro t
      induction t with
      | zero => intro x hx; exact ⟨x, rfl, hx⟩
      | succ t' iht =>
        intro x hx
        rw [List.replicate_succ, evalWord_cons]
        simp only [step, ↓reduceIte, stepB]
        by_cases hxlt : x.val < 2 * m - 1
        · simp only [hxlt, ↓reduceDIte]
          exact iht ⟨x.val + 1, by omega⟩ (by dsimp; omega)
        · simp only [hxlt, ↓reduceDIte]
          exact iht ⟨m, by omega⟩ (by dsimp; omega)
    exact hmono d' ⟨k.val + 1, by omega⟩ (by dsimp; omega)

/-- Window lemma: applying `b^d` to any state in `T` (`k < m`) lands in `[min d m, min d m + m)`. -/
lemma evalWord_b_window {m : ℕ} (hm : 1 ≤ m) (d : ℕ) (k : Fin (2 * m)) (hk : k.val < m) :
    ∃ k' : Fin (2 * m), evalWord m hm (State.node k) (List.replicate d true) = State.node k' ∧
      min d m ≤ k'.val ∧ k'.val < min d m + m := by
  induction d generalizing k with
  | zero => exact ⟨k, rfl, by simp, by simp [hk]⟩
  | succ d ih =>
    have hstep : ∀ (t : ℕ) (x : Fin (2 * m)),
        min t m ≤ x.val → x.val < min t m + m →
        ∃ y : Fin (2 * m), evalWord m hm (State.node x) [true] = State.node y ∧
          min (t + 1) m ≤ y.val ∧ y.val < min (t + 1) m + m := by
      intro t x hlo hhi
      simp only [evalWord, List.foldl_cons, List.foldl_nil, step, ↓reduceIte, stepB]
      by_cases ht : t < m
      · have hxlt : x.val < 2 * m - 1 := by omega
        simp only [hxlt, ↓reduceDIte]
        exact ⟨⟨x.val + 1, by omega⟩, rfl, by dsimp; omega, by dsimp; omega⟩
      · by_cases hxlt : x.val < 2 * m - 1
        · simp only [hxlt, ↓reduceDIte]
          exact ⟨⟨x.val + 1, by omega⟩, rfl, by dsimp; omega, by dsimp; omega⟩
        · simp only [hxlt, ↓reduceDIte]
          exact ⟨⟨m, by omega⟩, rfl, by dsimp; omega, by dsimp; omega⟩
    rcases ih k hk with ⟨x, hx, hlo, hhi⟩
    rw [List.replicate_succ', evalWord_append, hx]
    exact hstep d x hlo hhi

/-- Every word containing `false` (`a`) decomposes as `u ++ [false] ++ List.replicate d true`. -/
lemma word_split_last_a (w : List Bool) (ha : false ∈ w) :
    ∃ (u : List Bool) (d : ℕ), w = u ++ false :: List.replicate d true := by
  induction w with
  | nil => simp at ha
  | cons c rest ih =>
    by_cases hrest : false ∈ rest
    · rcases ih hrest with ⟨u, d, hEq⟩
      exact ⟨c :: u, d, by simp [hEq]⟩
    · have hc : c = false := by
        rcases List.mem_cons.mp ha with rfl | hmem
        · rfl
        · exact absurd hmem hrest
      subst hc
      have hrep : rest = List.replicate rest.length true := by
        apply List.eq_replicate_iff.mpr
        refine ⟨rfl, fun x hx => ?_⟩
        cases x
        · exact absurd hx hrest
        · rfl
      exact ⟨[], rest.length, by rw [List.nil_append]; exact congrArg (false :: ·) hrep⟩

/-- Two naturals in the same length-`m` window `[L, L + m)` with equal remainders mod `m` are equal. -/
lemma eq_of_mod_eq_in_window {m L a b : ℕ} (_hm : 1 ≤ m)
    (ha1 : L ≤ a) (ha2 : a < L + m) (hb1 : L ≤ b) (hb2 : b < L + m)
    (hmod : a % m = b % m) : a = b := by
  have hda := Nat.div_add_mod a m
  have hdb := Nat.div_add_mod b m
  have hq : a / m = b / m := by
    by_contra hne
    rcases lt_or_gt_of_ne hne with hlt | hgt
    · have : m * (a / m) + m ≤ m * (b / m) := by
        calc m * (a / m) + m = m * (a / m + 1) := by ring
          _ ≤ m * (b / m) := Nat.mul_le_mul_left m hlt
      omega
    · have : m * (b / m) + m ≤ m * (a / m) := by
        calc m * (b / m) + m = m * (b / m + 1) := by ring
          _ ≤ m * (a / m) := Nat.mul_le_mul_left m hgt
      omega
  rw [← hda, ← hdb, hq, hmod]

/-- **Theorem (Part 1): `I_m` is without involutions for every odd `m ≥ 3`.** -/
theorem Im_no_involutions {m : ℕ} (hm : 3 ≤ m) (hodd : m % 2 = 1)
    (q : State m) (w : List Bool) (hw2 : evalWord m (by omega) q (w ++ w) = q) :
    evalWord m (by omega) q w = q := by
  have hm1 : 1 ≤ m := by omega
  cases q with
  | sink => exact evalWord_sink hm1 w
  | node k =>
    -- `q · w` cannot be `sink`
    have hqw_ne_sink : evalWord m hm1 (State.node k) w ≠ State.sink := by
      intro hs
      rw [evalWord_append, hs, evalWord_sink] at hw2
      cases hw2
    cases hqw : evalWord m hm1 (State.node k) w with
    | sink => exact absurd hqw hqw_ne_sink
    | node k1 =>
      -- Deduce `k1 % m = k % m` from `2 * countB w ≡ 0 (mod m)` and `m` odd
      have hmod1 : k1.val % m = (k.val + countB w) % m := by
        rcases evalWord_mod_invariant hm1 w (State.node k) k1 hqw with ⟨k0, hEq, hm0⟩
        cases hEq; exact hm0
      have hmod2 : k.val % m = (k.val + 2 * countB w) % m := by
        rcases evalWord_mod_invariant hm1 (w ++ w) (State.node k) k hw2 with ⟨k0, hEq, hm0⟩
        cases hEq
        rw [countB_append] at hm0
        simpa [two_mul] using hm0
      have hdvd2 : m ∣ 2 * countB w := by
        have h1 : (k.val + 2 * countB w) % m = (k.val % m + (2 * countB w) % m) % m :=
          Nat.add_mod _ _ _
        have h2 : (2 * countB w) % m = 0 := by
          have hklt : k.val % m < m := Nat.mod_lt _ (by omega)
          have hblt : (2 * countB w) % m < m := Nat.mod_lt _ (by omega)
          by_contra hne
          by_cases hsum : k.val % m + (2 * countB w) % m < m
          · rw [Nat.mod_eq_of_lt hsum] at h1; omega
          · have hsub : (k.val % m + (2 * countB w) % m) % m =
                k.val % m + (2 * countB w) % m - m := by
              rw [Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt (by omega)]
            rw [hsub] at h1; omega
        exact Nat.dvd_of_mod_eq_zero h2
      have hcop : Nat.Coprime m 2 := by
        rw [Nat.coprime_comm]
        exact (Nat.coprime_two_left).mpr (Nat.odd_iff.mpr hodd)
      have hdvd : m ∣ countB w := hcop.dvd_of_dvd_mul_left hdvd2
      have hk1_mod : k1.val % m = k.val % m := by
        rcases hdvd with ⟨t, ht⟩
        rw [hmod1, ht, Nat.add_mul_mod_self_left]
      -- Split on whether `w` contains letter `a` (`false`)
      by_cases ha : false ∈ w
      · -- `w = u ++ [a] ++ b^d`: image of `w` lies in the length-`m` window `[min d m, min d m + m)`!
        rcases word_split_last_a w ha with ⟨u, d, hwEq⟩
        have hin_win : ∀ x : State m, ∀ y : Fin (2 * m),
            evalWord m hm1 x w = State.node y →
            min d m ≤ y.val ∧ y.val < min d m + m := by
          intro x y hxy
          rw [hwEq, evalWord_append, evalWord_cons] at hxy
          have hT : ∀ z : State m, stepA m z = State.sink ∨
              ∃ t : Fin (2 * m), stepA m z = State.node t ∧ t.val < m := by
            intro z
            cases z with
            | sink => exact Or.inl rfl
            | node r =>
              simp only [stepA]
              by_cases h1 : r.val < m
              · exact Or.inr ⟨r, by simp [h1], h1⟩
              · by_cases h2 : r.val < 2 * m - 1
                · exact Or.inr ⟨⟨r.val - m, by have := r.isLt; omega⟩, by simp [h1, h2],
                    by have := r.isLt; dsimp; omega⟩
                · exact Or.inl (by simp [h1, h2])
          have hstep_a : step m hm1 (evalWord m hm1 x u) false = stepA m (evalWord m hm1 x u) := rfl
          rw [hstep_a] at hxy
          rcases hT (evalWord m hm1 x u) with hs | ⟨t, ht, htlt⟩
          · rw [hs, evalWord_sink] at hxy; cases hxy
          · rw [ht] at hxy
            rcases evalWord_b_window hm1 d t htlt with ⟨y', hy', hlo, hhi⟩
            rw [hy'] at hxy; cases hxy
            exact ⟨hlo, hhi⟩
        have hw_k1 : evalWord m hm1 (State.node k1) w = State.node k := by
          rw [← hqw, ← evalWord_append]; exact hw2
        have ⟨hlo1, hhi1⟩ := hin_win (State.node k) k1 hqw
        have ⟨hlo2, hhi2⟩ := hin_win (State.node k1) k hw_k1
        have hEq : k1.val = k.val := eq_of_mod_eq_in_window hm1 hlo1 hhi1 hlo2 hhi2 hk1_mod
        exact congrArg State.node (Fin.ext hEq)
      · -- `w` consists solely of `b` (`w = List.replicate w.length true`)
        have hw_rep : w = List.replicate w.length true := by
          apply List.eq_replicate_iff.mpr
          refine ⟨rfl, fun c hc => ?_⟩
          cases c
          · exact absurd hc ha
          · rfl
        by_cases hlen : w.length = 0
        · have : w = [] := List.eq_nil_of_length_eq_zero hlen
          subst this; simp [evalWord] at hqw; exact congrArg State.node hqw.symm
        · -- `w.length ≥ 1`, so `k` cannot be in `T` (else `q · w^2 > k`, contradicting `q · w^2 = q`)
          have hkC : m ≤ k.val := by
            by_contra hkT
            push Not at hkT
            have hw2_rep : w ++ w = List.replicate (2 * w.length) true := by
              conv_lhs => rw [hw_rep]
              rw [← List.replicate_add]; congr 1; omega
            rw [hw2_rep] at hw2
            rcases evalWord_b_replicate_pos hm1 (2 * w.length) (by omega) k hkT with ⟨y, hy, hlt⟩
            rw [hy] at hw2; cases hw2; omega
          -- Since `k ∈ C`, `k1 ∈ C` as well, and `C = [m, 2m)` is a length-`m` window!
          rw [hw_rep] at hqw
          rcases evalWord_b_replicate_C hm1 w.length k hkC with ⟨y, hy, hyC⟩
          rw [hy] at hqw; cases hqw
          have hEq : k1.val = k.val :=
            eq_of_mod_eq_in_window hm1 hyC (by have := k1.isLt; omega) hkC
              (by have := k.isLt; omega) hk1_mod
          exact congrArg State.node (Fin.ext hEq)

/-! ## Section 3: Explicit Reset Word `W = b^m (a b^{m+1})^{m-1} a` of Length `m^2 + 2m - 1` -/

/-- One cycle block `a b^{m+1}`. -/
def cycleBlock (m : ℕ) : List Bool :=
  false :: List.replicate (m + 1) true

/-- `t` repetitions of `a b^{m+1}`. -/
def cycleRepeat (m : ℕ) : ℕ → List Bool
  | 0 => []
  | t + 1 => cycleRepeat m t ++ cycleBlock m

/-- The explicit reset word `W = b^m (a b^{m+1})^{m-1} a` of `I_m`. -/
def resetWord (m : ℕ) : List Bool :=
  List.replicate m true ++ cycleRepeat m (m - 1) ++ [false]

lemma cycleRepeat_length (m t : ℕ) : (cycleRepeat m t).length = t * (m + 2) := by
  induction t with
  | zero => simp [cycleRepeat]
  | succ t ih =>
    simp only [cycleRepeat, cycleBlock, List.length_append, List.length_cons,
               List.length_replicate, ih]
    ring

lemma resetWord_length {m : ℕ} (hm : 1 ≤ m) :
    (resetWord m).length = m * m + 2 * m - 1 := by
  simp only [resetWord, List.length_append, List.length_replicate, List.length_singleton,
             cycleRepeat_length]
  zify [hm, show 1 ≤ m * m + 2 * m by nlinarith]
  ring

/-- Applying `b^r` to `node k` with `k + r ≤ 2m - 1` simply adds `r` (no wrap-around). -/
lemma evalWord_b_shift {m : ℕ} (hm : 1 ≤ m) (r : ℕ) (k : Fin (2 * m)) (hle : k.val + r ≤ 2 * m - 1) :
    evalWord m hm (State.node k) (List.replicate r true) = State.node ⟨k.val + r, by omega⟩ := by
  induction r generalizing k with
  | zero => simp [evalWord]
  | succ r ih =>
    rw [List.replicate_succ, evalWord_cons]
    have hklt : k.val < 2 * m - 1 := by omega
    simp only [step, ↓reduceIte, stepB, hklt, ↓reduceDIte]
    rw [ih ⟨k.val + 1, by omega⟩ (by dsimp; omega)]
    congr 1; exact Fin.ext (by dsimp; omega)

/-- Action of `b^m` maps every state into `C ∪ {sink}`. -/
lemma evalWord_bm_in_C {m : ℕ} (hm : 1 ≤ m) (q : State m) :
    evalWord m hm q (List.replicate m true) = State.sink ∨
    ∃ k : Fin (2 * m), evalWord m hm q (List.replicate m true) = State.node k ∧ m ≤ k.val := by
  cases q with
  | sink => exact Or.inl (evalWord_sink hm _)
  | node k =>
    by_cases hk : k.val < m
    · refine Or.inr ⟨⟨k.val + m, by omega⟩, evalWord_b_shift hm m k (by omega), by dsimp; omega⟩
    · rcases evalWord_b_replicate_C hm m k (by omega) with ⟨k', hk', hk'C⟩
      exact Or.inr ⟨k', hk', hk'C⟩

/-- Induction invariant: after `b^m (a b^{m+1})^t` (`0 ≤ t ≤ m - 1`), every state is either
    `sink` or `node k` with `m + t ≤ k.val`. -/
lemma evalWord_cycle_invariant {m : ℕ} (hm : 1 ≤ m) (t : ℕ) (ht : t ≤ m - 1) (q : State m) :
    evalWord m hm q (List.replicate m true ++ cycleRepeat m t) = State.sink ∨
    ∃ k : Fin (2 * m),
      evalWord m hm q (List.replicate m true ++ cycleRepeat m t) = State.node k ∧
      m + t ≤ k.val := by
  induction t with
  | zero =>
    simpa [cycleRepeat] using evalWord_bm_in_C hm q
  | succ t ih =>
    have hprev := ih (by omega)
    rw [cycleRepeat, ← List.append_assoc, evalWord_append]
    rcases hprev with hs | ⟨k, hk, hge⟩
    · rw [hs, evalWord_sink]; exact Or.inl rfl
    · rw [hk, cycleBlock, evalWord_cons]
      have hnotT : ¬ k.val < m := by omega
      simp only [step, Bool.false_eq_true, ↓reduceIte, stepA, hnotT, ↓reduceDIte]
      by_cases hlt : k.val < 2 * m - 1
      · simp only [hlt, ↓reduceDIte]
        have hle : k.val - m + (m + 1) ≤ 2 * m - 1 := by omega
        rw [evalWord_b_shift hm (m + 1) ⟨k.val - m, by omega⟩ hle]
        exact Or.inr ⟨⟨k.val - m + (m + 1), by omega⟩, rfl, by dsimp; omega⟩
      · simp only [hlt, ↓reduceDIte, evalWord_sink]
        exact Or.inl trivial

/-- **Theorem (Part 2): `resetWord m` synchronizes `I_m` to `State.sink`.** -/
theorem resetWord_resets {m : ℕ} (hm : 1 ≤ m) (q : State m) :
    evalWord m hm q (resetWord m) = State.sink := by
  unfold resetWord
  rw [evalWord_append]
  rcases evalWord_cycle_invariant hm (m - 1) le_rfl q with hs | ⟨k, hk, hge⟩
  · rw [hs, evalWord_sink]
  · rw [hk]
    have hkeq : k.val = 2 * m - 1 := by have := k.isLt; omega
    have h1 : ¬ k.val < m := by omega
    have h2 : ¬ k.val < 2 * m - 1 := by omega
    simp [evalWord, step, stepA, h1, h2]

/-! ## Section 4: Matching Lower Bound via the `1`-Lipschitz Potential `Φ` on All Subsets -/

/-- Set of surviving fibers `R(S) = {r : Fin m | node r ∈ S ∨ node (r + m) ∈ S}`. -/
def survFibers (m : ℕ) (S : Finset (State m)) : Finset (Fin m) :=
  Finset.univ.filter (fun r : Fin m =>
    State.node ⟨r.val, by have := r.isLt; omega⟩ ∈ S ∨
    State.node ⟨r.val + m, by have := r.isLt; omega⟩ ∈ S)

/-- Fiber distance `d_S(r)`: `2m - 1 - r` if `r - m ∈ S` (`node r ∈ S`), else `m - 1 - r`. -/
def fiberDist (m : ℕ) (S : Finset (State m)) (r : Fin m) : ℕ :=
  if State.node ⟨r.val, by have := r.isLt; omega⟩ ∈ S then 2 * m - 1 - r.val
  else m - 1 - r.val

/-- The subset potential `Φ(S)`. -/
def potential (m : ℕ) (S : Finset (State m)) : ℕ :=
  if h : (survFibers m S).Nonempty then
    ((survFibers m S).card - 1) * (m + 2) +
      ((survFibers m S).image (fiberDist m S)).min' (h.image _) + 1
  else 0

/-- Image of subset `S` under a single letter `c`. -/
def stepSet (m : ℕ) (hm : 1 ≤ m) (S : Finset (State m)) (c : Bool) : Finset (State m) :=
  S.image (fun q => step m hm q c)

/-- Image of subset `S` under a word `w`. -/
def evalSet (m : ℕ) (hm : 1 ≤ m) (S : Finset (State m)) (w : List Bool) : Finset (State m) :=
  w.foldl (stepSet m hm) S

lemma evalSet_eq_image {m : ℕ} (hm : 1 ≤ m) (S : Finset (State m)) (w : List Bool) :
    evalSet m hm S w = S.image (fun q => evalWord m hm q w) := by
  induction w generalizing S with
  | nil => simp [evalSet, evalWord]
  | cons c rest ih =>
    simp only [evalSet, List.foldl_cons]
    rw [show rest.foldl (stepSet m hm) (stepSet m hm S c) = evalSet m hm (stepSet m hm S c) rest from rfl]
    rw [ih, stepSet, Finset.image_image]
    rfl

lemma potential_univ {m : ℕ} (hm : 1 ≤ m) :
    potential m Finset.univ = m * m + 2 * m - 1 := by
  have hsurv : survFibers m Finset.univ = Finset.univ := by
    ext r; simp [survFibers]
  have hne : (survFibers m Finset.univ).Nonempty := by
    rw [hsurv]; exact ⟨⟨0, by omega⟩, Finset.mem_univ _⟩
  simp only [potential, hne, ↓reduceDIte]
  have hmin : ((survFibers m Finset.univ).image (fiberDist m Finset.univ)).min' (hne.image _) = m := by
    apply le_antisymm
    · refine Finset.min'_le _ _ ?_
      refine Finset.mem_image.mpr ⟨⟨m - 1, by omega⟩, by rw [hsurv]; exact Finset.mem_univ _, ?_⟩
      simp only [fiberDist, Finset.mem_univ, ↓reduceIte]; omega
    · refine Finset.le_min' _ _ _ fun d hd => ?_
      rcases Finset.mem_image.mp hd with ⟨r, _, rfl⟩
      simp only [fiberDist, Finset.mem_univ, ↓reduceIte]
      have := r.isLt; omega
  rw [hmin, hsurv, Finset.card_univ, Fintype.card_fin]
  zify [hm, show 1 ≤ m * m + 2 * m by nlinarith]
  ring

lemma potential_sink (m : ℕ) : potential m {State.sink} = 0 := by
  have hempty : survFibers m {State.sink} = ∅ := by
    ext r; simp [survFibers]
  have hnot : ¬ (survFibers m {State.sink}).Nonempty := by rw [hempty]; simp
  simp only [potential, hnot, ↓reduceDIte]

/-- Cyclic shift `r ↦ (r + 1) mod m` on `Fin m`. -/
def rotFin {m : ℕ} (hm : 1 ≤ m) (r : Fin m) : Fin m :=
  ⟨(r.val + 1) % m, Nat.mod_lt _ (by omega)⟩

lemma rotFin_inj {m : ℕ} (hm : 1 ≤ m) : Function.Injective (rotFin hm) := by
  intro r₁ r₂ hEq
  have hmod : (r₁.val + 1) % m = (r₂.val + 1) % m := congrArg Fin.val hEq
  have h1 := r₁.isLt; have h2 := r₂.isLt
  by_cases ha : r₁.val + 1 < m <;> by_cases hb : r₂.val + 1 < m
  · rw [Nat.mod_eq_of_lt ha, Nat.mod_eq_of_lt hb] at hmod; exact Fin.ext (by omega)
  · have : r₂.val + 1 = m := by omega
    rw [Nat.mod_eq_of_lt ha, this, Nat.mod_self] at hmod; omega
  · have : r₁.val + 1 = m := by omega
    rw [this, Nat.mod_self, Nat.mod_eq_of_lt hb] at hmod; omega
  · exact Fin.ext (by omega)

/-- **`1`-Lipschitzness under letter `b` (`true`).** -/
lemma potential_stepB_lipschitz {m : ℕ} (hm : 2 ≤ m) (S : Finset (State m)) :
    potential m S ≤ potential m (stepSet m (by omega) S true) + 1 := by
  have hm1 : 1 ≤ m := by omega
  by_cases hne : (survFibers m S).Nonempty
  · set S' := stepSet m hm1 S true
    have hsurv' : survFibers m S' = (survFibers m S).image (rotFin hm1) := by
      ext r'
      simp only [survFibers, Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_image,
                 S', stepSet, step, ↓reduceIte]
      constructor
      · rintro (⟨q, hqS, hqb⟩ | ⟨q, hqS, hqb⟩)
        · cases q with
          | sink => simp [stepB] at hqb
          | node k =>
            simp only [stepB] at hqb
            by_cases hklt : k.val < 2 * m - 1
            · simp only [hklt, ↓reduceDIte, State.node.injEq] at hqb
              have hkr : k.val + 1 = r'.val := by simpa using congrArg Fin.val hqb
              have hkle : k.val < m := by have := r'.isLt; omega
              have hkeq : k = ⟨k.val, by omega⟩ := Fin.ext rfl
              refine ⟨⟨k.val, hkle⟩, Or.inl (hkeq ▸ hqS), Fin.ext ?_⟩
              dsimp [rotFin]
              rw [Nat.mod_eq_of_lt (by have := r'.isLt; omega)]
              exact hkr
            · simp only [hklt, ↓reduceDIte, State.node.injEq] at hqb
              have hmv : m = r'.val := by simpa using congrArg Fin.val hqb
              have := r'.isLt; omega
        · cases q with
          | sink => simp [stepB] at hqb
          | node k =>
            simp only [stepB] at hqb
            by_cases hklt : k.val < 2 * m - 1
            · simp only [hklt, ↓reduceDIte, State.node.injEq] at hqb
              have hkr : k.val + 1 = r'.val + m := by simpa using congrArg Fin.val hqb
              by_cases hr0 : r'.val = 0
              · have hkeq : k = ⟨m - 1, by omega⟩ := Fin.ext (by dsimp; omega)
                refine ⟨⟨m - 1, by omega⟩, Or.inl (hkeq ▸ hqS), Fin.ext ?_⟩
                dsimp [rotFin]
                rw [show m - 1 + 1 = m by omega, Nat.mod_self]; omega
              · have hkeq : k = ⟨r'.val - 1 + m, by have := r'.isLt; omega⟩ :=
                  Fin.ext (by dsimp; omega)
                refine ⟨⟨r'.val - 1, by have := r'.isLt; omega⟩, Or.inr (hkeq ▸ hqS), Fin.ext ?_⟩
                dsimp [rotFin]
                rw [show r'.val - 1 + 1 = r'.val by omega, Nat.mod_eq_of_lt r'.isLt]
            · simp only [hklt, ↓reduceDIte, State.node.injEq] at hqb
              have hmv : m = r'.val + m := by simpa using congrArg Fin.val hqb
              have hr0 : r'.val = 0 := by omega
              have hkeq : k = ⟨m - 1 + m, by omega⟩ := Fin.ext (by have := k.isLt; dsimp; omega)
              refine ⟨⟨m - 1, by omega⟩, Or.inr (hkeq ▸ hqS), Fin.ext ?_⟩
              dsimp [rotFin]
              rw [show m - 1 + 1 = m by omega, Nat.mod_self]; omega
      · rintro ⟨r, hr, rfl⟩
        by_cases hlt : r.val < m - 1
        · have hrot : (rotFin hm1 r).val = r.val + 1 := by
            dsimp [rotFin]; exact Nat.mod_eq_of_lt (by omega)
          rcases hr with hT | hC
          · left
            refine ⟨State.node ⟨r.val, by omega⟩, hT, ?_⟩
            simp only [stepB, show r.val < 2 * m - 1 by omega, ↓reduceDIte, State.node.injEq]
            exact Fin.ext (by dsimp; omega)
          · right
            refine ⟨State.node ⟨r.val + m, by omega⟩, hC, ?_⟩
            simp only [stepB, show r.val + m < 2 * m - 1 by omega, ↓reduceDIte, State.node.injEq]
            exact Fin.ext (by dsimp; omega)
        · have hreq : r.val = m - 1 := by have := r.isLt; omega
          have hrot : (rotFin hm1 r).val = 0 := by
            dsimp [rotFin]; rw [show r.val + 1 = m by omega, Nat.mod_self]
          rcases hr with hT | hC
          · right
            refine ⟨State.node ⟨r.val, by omega⟩, hT, ?_⟩
            simp only [stepB, show r.val < 2 * m - 1 by omega, ↓reduceDIte, State.node.injEq]
            exact Fin.ext (by dsimp; omega)
          · right
            refine ⟨State.node ⟨r.val + m, by omega⟩, hC, ?_⟩
            simp only [stepB, show ¬ (r.val + m < 2 * m - 1) by omega, ↓reduceDIte, State.node.injEq]
            exact Fin.ext (by dsimp; omega)
    have hne' : (survFibers m S').Nonempty := by
      rw [hsurv']; exact hne.image _
    have hcard' : (survFibers m S').card = (survFibers m S).card := by
      rw [hsurv', Finset.card_image_of_injective _ (rotFin_inj hm1)]
    have hdist : ∀ r ∈ survFibers m S, fiberDist m S r ≤ fiberDist m S' (rotFin hm1 r) + 1 := by
      intro r _
      unfold fiberDist
      by_cases hlt : r.val < m - 1
      · have hrot : (rotFin hm1 r).val = r.val + 1 := by
          dsimp [rotFin]; exact Nat.mod_eq_of_lt (by omega)
        by_cases hT : State.node ⟨r.val, by have := r.isLt; omega⟩ ∈ S
        · have hT' : State.node ⟨(rotFin hm1 r).val, by have := (rotFin hm1 r).isLt; omega⟩ ∈ S' := by
            refine Finset.mem_image.mpr ⟨State.node ⟨r.val, by omega⟩, hT, ?_⟩
            simp only [step, ↓reduceIte, stepB, show r.val < 2 * m - 1 by omega, ↓reduceDIte,
                       State.node.injEq]
            exact Fin.ext (by dsimp; omega)
          simp only [hT, hT', ↓reduceIte]; omega
        · simp only [hT, ↓reduceIte]; split_ifs <;> omega
      · have hreq : r.val = m - 1 := by have := r.isLt; omega
        have hrot : (rotFin hm1 r).val = 0 := by
          dsimp [rotFin]; rw [show r.val + 1 = m by omega, Nat.mod_self]
        split_ifs <;> omega
    have hmin_le : ((survFibers m S).image (fiberDist m S)).min' (hne.image _) ≤
        ((survFibers m S').image (fiberDist m S')).min' (hne'.image _) + 1 := by
      have hmem := Finset.min'_mem ((survFibers m S').image (fiberDist m S')) (hne'.image _)
      rcases Finset.mem_image.mp hmem with ⟨r', hr', hval⟩
      rw [hsurv'] at hr'
      rcases Finset.mem_image.mp hr' with ⟨r, hr, rfl⟩
      calc ((survFibers m S).image (fiberDist m S)).min' (hne.image _)
          ≤ fiberDist m S r := Finset.min'_le _ _ (Finset.mem_image.mpr ⟨r, hr, rfl⟩)
        _ ≤ fiberDist m S' (rotFin hm1 r) + 1 := hdist r hr
        _ = _ := by rw [hval]
    simp only [potential, hne, hne', ↓reduceDIte, hcard']
    omega
  · simp only [potential, hne, ↓reduceDIte]; omega

/-- **`1`-Lipschitzness under letter `a` (`false`).** -/
lemma potential_stepA_lipschitz {m : ℕ} (hm : 2 ≤ m) (S : Finset (State m)) :
    potential m S ≤ potential m (stepSet m (by omega) S false) + 1 := by
  have hm1 : 1 ≤ m := by omega
  by_cases hne : (survFibers m S).Nonempty
  · set S' := stepSet m hm1 S false
    have hlt_node : ∀ r : Fin m, r.val < m - 1 → r ∈ survFibers m S →
        State.node ⟨r.val, by omega⟩ ∈ S' := by
      intro r hrlt hr
      have hmem := (Finset.mem_filter.mp hr).2
      rcases hmem with hT | hC
      · refine Finset.mem_image.mpr ⟨State.node ⟨r.val, by omega⟩, hT, ?_⟩
        simp [step, stepA, show r.val < m by omega]
      · refine Finset.mem_image.mpr ⟨State.node ⟨r.val + m, by omega⟩, hC, ?_⟩
        simp only [step, Bool.false_eq_true, ↓reduceIte, stepA,
                   show ¬ (r.val + m < m) by omega, show r.val + m < 2 * m - 1 by omega,
                   ↓reduceDIte, State.node.injEq]
        exact Fin.ext (by dsimp; omega)
    have hsurv_sub : survFibers m S' ⊆ survFibers m S := by
      intro r hr'
      refine Finset.mem_filter.mpr ⟨Finset.mem_univ _, ?_⟩
      have hmem := (Finset.mem_filter.mp hr').2
      rcases hmem with hT' | hC'
      · rcases Finset.mem_image.mp hT' with ⟨q, hqS, hqa⟩
        cases q with
        | sink => simp [step, stepA] at hqa
        | node k =>
          simp only [step, Bool.false_eq_true, ↓reduceIte, stepA] at hqa
          by_cases h1 : k.val < m
          · simp only [h1, ↓reduceDIte, State.node.injEq] at hqa
            have : k = ⟨r.val, by omega⟩ := Fin.ext (by simpa using congrArg Fin.val hqa)
            exact Or.inl (this ▸ hqS)
          · by_cases h2 : k.val < 2 * m - 1
            · simp only [h1, h2, ↓reduceDIte, State.node.injEq] at hqa
              have hval : k.val - m = r.val := by simpa using congrArg Fin.val hqa
              have hk : k = ⟨r.val + m, by omega⟩ := Fin.ext (by dsimp; omega)
              exact Or.inr (hk ▸ hqS)
            · simp only [h1, h2, ↓reduceDIte] at hqa; cases hqa
      · rcases Finset.mem_image.mp hC' with ⟨q, hqS, hqa⟩
        cases q with
        | sink => simp [step, stepA] at hqa
        | node k =>
          simp only [step, Bool.false_eq_true, ↓reduceIte, stepA] at hqa
          by_cases h1 : k.val < m
          · simp only [h1, ↓reduceDIte, State.node.injEq] at hqa
            have hval : k.val = r.val + m := by simpa using congrArg Fin.val hqa
            omega
          · by_cases h2 : k.val < 2 * m - 1
            · simp only [h1, h2, ↓reduceDIte, State.node.injEq] at hqa
              have hval : k.val - m = r.val + m := by simpa using congrArg Fin.val hqa
              have := k.isLt; omega
            · simp only [h1, h2, ↓reduceDIte] at hqa; cases hqa
    let rTop : Fin m := ⟨m - 1, by omega⟩
    by_cases hdrop : rTop ∈ survFibers m S ∧ State.node ⟨m - 1, by omega⟩ ∉ S
    · have hmin0 : ((survFibers m S).image (fiberDist m S)).min' (hne.image _) = 0 := by
        apply Nat.eq_zero_of_le_zero
        calc ((survFibers m S).image (fiberDist m S)).min' (hne.image _)
            ≤ fiberDist m S rTop :=
              Finset.min'_le _ _ (Finset.mem_image.mpr ⟨rTop, hdrop.1, rfl⟩)
          _ = 0 := by simp only [fiberDist, rTop, hdrop.2, ↓reduceIte]; omega
      by_cases hK1 : (survFibers m S).card = 1
      · simp only [potential, hne, ↓reduceDIte, hK1, hmin0]
        omega
      · have hKge2 : 2 ≤ (survFibers m S).card := by
          have := Finset.card_pos.mpr hne; omega
        have hrTop_not_S' : rTop ∉ survFibers m S' := by
          intro hrTop'
          have hmem := (Finset.mem_filter.mp hrTop').2
          rcases hmem with hT' | hC'
          · rcases Finset.mem_image.mp hT' with ⟨q, hqS, hqa⟩
            cases q with
            | sink => simp [step, stepA] at hqa
            | node k =>
              simp only [step, Bool.false_eq_true, ↓reduceIte, stepA] at hqa
              by_cases h1 : k.val < m
              · simp only [h1, ↓reduceDIte, State.node.injEq] at hqa
                have hk : k = ⟨m - 1, by omega⟩ := Fin.ext (by simpa [rTop] using congrArg Fin.val hqa)
                exact hdrop.2 (hk ▸ hqS)
              · by_cases h2 : k.val < 2 * m - 1
                · simp only [h1, h2, ↓reduceDIte, State.node.injEq] at hqa
                  have hval : k.val - m = m - 1 := by simpa [rTop] using congrArg Fin.val hqa
                  omega
                · simp only [h1, h2, ↓reduceDIte] at hqa; cases hqa
          · rcases Finset.mem_image.mp hC' with ⟨q, hqS, hqa⟩
            cases q with
            | sink => simp [step, stepA] at hqa
            | node k =>
              simp only [step, Bool.false_eq_true, ↓reduceIte, stepA] at hqa
              by_cases h1 : k.val < m
              · simp only [h1, ↓reduceDIte, State.node.injEq] at hqa
                have hval : k.val = m - 1 + m := by simpa [rTop] using congrArg Fin.val hqa
                omega
              · by_cases h2 : k.val < 2 * m - 1
                · simp only [h1, h2, ↓reduceDIte, State.node.injEq] at hqa
                  have hval : k.val - m = m - 1 + m := by simpa [rTop] using congrArg Fin.val hqa
                  have := k.isLt; omega
                · simp only [h1, h2, ↓reduceDIte] at hqa; cases hqa
        have hsurv' : survFibers m S' = (survFibers m S).erase rTop := by
          ext r
          constructor
          · intro hr'
            exact Finset.mem_erase.mpr ⟨fun h => hrTop_not_S' (h ▸ hr'), hsurv_sub hr'⟩
          · intro hr
            rcases Finset.mem_erase.mp hr with ⟨hrne, hrS⟩
            have hrlt : r.val < m - 1 := by
              have hlt := r.isLt
              have hne : r.val ≠ m - 1 := fun h => hrne (Fin.ext h)
              omega
            exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, Or.inl (hlt_node r hrlt hrS)⟩
        have hcard' : (survFibers m S').card = (survFibers m S).card - 1 := by
          rw [hsurv', Finset.card_erase_of_mem hdrop.1]
        have hne' : (survFibers m S').Nonempty := Finset.card_pos.mp (by omega)
        have hmin' : m + 1 ≤ ((survFibers m S').image (fiberDist m S')).min' (hne'.image _) := by
          refine Finset.le_min' _ _ _ fun d hd => ?_
          rcases Finset.mem_image.mp hd with ⟨r, hr', rfl⟩
          rw [hsurv'] at hr'
          rcases Finset.mem_erase.mp hr' with ⟨hrne, hrS⟩
          have hrlt : r.val < m - 1 := by
            have hlt := r.isLt; have hne : r.val ≠ m - 1 := fun h => hrne (Fin.ext h); omega
          have hnode := hlt_node r hrlt hrS
          simp only [fiberDist, hnode, ↓reduceIte]
          omega
        simp only [potential, hne, hne', ↓reduceDIte, hmin0, hcard']
        have hlin : ((survFibers m S).card - 1) * (m + 2) =
            ((survFibers m S).card - 1 - 1) * (m + 2) + (m + 2) := by
          have : (survFibers m S).card - 1 = ((survFibers m S).card - 1 - 1) + 1 := by omega
          conv_lhs => rw [this]
          ring
        omega
    · have hsurv' : survFibers m S' = survFibers m S := by
        apply Finset.Subset.antisymm hsurv_sub
        intro r hrS
        by_cases hrlt : r.val < m - 1
        · exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, Or.inl (hlt_node r hrlt hrS)⟩
        · have hrEq : r = rTop := Fin.ext (by have := r.isLt; dsimp [rTop]; omega)
          subst hrEq
          have hT : State.node ⟨m - 1, by omega⟩ ∈ S := by
            by_contra hnot; exact hdrop ⟨hrS, hnot⟩
          have hT' : State.node ⟨m - 1, by omega⟩ ∈ S' := by
            refine Finset.mem_image.mpr ⟨State.node ⟨m - 1, by omega⟩, hT, ?_⟩
            simp [step, stepA, show m - 1 < m by omega]
          exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, Or.inl hT'⟩
      have hne' : (survFibers m S').Nonempty := by rw [hsurv']; exact hne
      have hcard' : (survFibers m S').card = (survFibers m S).card := congrArg Finset.card hsurv'
      have hdist : ∀ r ∈ survFibers m S, fiberDist m S r ≤ fiberDist m S' r := by
        intro r hrS
        by_cases hrlt : r.val < m - 1
        · have hnode := hlt_node r hrlt hrS
          simp only [fiberDist, hnode, ↓reduceIte]
          split_ifs <;> omega
        · have hrEq : r = rTop := Fin.ext (by have := r.isLt; dsimp [rTop]; omega)
          subst hrEq
          have hT : State.node ⟨m - 1, by omega⟩ ∈ S := by
            by_contra hnot; exact hdrop ⟨hrS, hnot⟩
          have hT' : State.node ⟨m - 1, by omega⟩ ∈ S' := by
            refine Finset.mem_image.mpr ⟨State.node ⟨m - 1, by omega⟩, hT, ?_⟩
            simp [step, stepA, show m - 1 < m by omega]
          simp only [fiberDist, rTop, hT, hT', ↓reduceIte]; exact le_rfl
      have hmin_le : ((survFibers m S).image (fiberDist m S)).min' (hne.image _) ≤
          ((survFibers m S').image (fiberDist m S')).min' (hne'.image _) := by
        have hmem := Finset.min'_mem ((survFibers m S').image (fiberDist m S')) (hne'.image _)
        rcases Finset.mem_image.mp hmem with ⟨r, hr', hval⟩
        rw [hsurv'] at hr'
        calc ((survFibers m S).image (fiberDist m S)).min' (hne.image _)
            ≤ fiberDist m S r := Finset.min'_le _ _ (Finset.mem_image.mpr ⟨r, hr', rfl⟩)
          _ ≤ fiberDist m S' r := hdist r hr'
          _ = _ := hval
      simp only [potential, hne, hne', ↓reduceDIte, hcard']
      omega
  · simp only [potential, hne, ↓reduceDIte]; omega

/-- Combined `1`-Lipschitzness for any word `w`: `Φ(S) ≤ Φ(S · w) + |w|`. -/
lemma potential_evalSet_lipschitz {m : ℕ} (hm : 2 ≤ m) (S : Finset (State m)) (w : List Bool) :
    potential m S ≤ potential m (evalSet m (by omega) S w) + w.length := by
  induction w generalizing S with
  | nil => simp [evalSet]
  | cons c rest ih =>
    simp only [evalSet, List.foldl_cons, List.length_cons]
    have hstep : potential m S ≤ potential m (stepSet m (by omega) S c) + 1 := by
      cases c
      · exact potential_stepA_lipschitz hm S
      · exact potential_stepB_lipschitz hm S
    have hrest := ih (stepSet m (by omega) S c)
    unfold evalSet at hrest
    omega

/-- **Theorem (Part 3): Every synchronizing word of `I_m` has length `≥ m^2 + 2m - 1`.** -/
theorem Im_reset_length_ge {m : ℕ} (hm : 2 ≤ m) (w : List Bool) (q₀ : State m)
    (hsync : ∀ q : State m, evalWord m (by omega) q w = q₀) :
    m * m + 2 * m - 1 ≤ w.length := by
  have hm1 : 1 ≤ m := by omega
  have hq0 : q₀ = State.sink := by
    have := hsync State.sink
    rw [evalWord_sink] at this
    exact this.symm
  subst hq0
  have himg : evalSet m hm1 Finset.univ w = {State.sink} := by
    rw [evalSet_eq_image]
    ext x
    simp only [Finset.mem_image, Finset.mem_univ, true_and, Finset.mem_singleton]
    constructor
    · rintro ⟨q, rfl⟩; exact hsync q
    · rintro rfl; exact ⟨State.sink, evalWord_sink hm1 w⟩
  have hlip := potential_evalSet_lipschitz hm Finset.univ w
  rw [potential_univ hm1, himg, potential_sink] at hlip
  omega

/-- **Main Theorem (`arXiv:2508.15655v4` §2 Item A8):**
    For every odd `m ≥ 3` (`n = 2m + 1`), `I_m` is a binary complete DFA on `n` states without
    involutions whose exact reset threshold is `m^2 + 2m - 1` (`4 * rt = n^2 + 2n - 7`). -/
theorem theorem_Im_exact {m : ℕ} (hm : 3 ≤ m) (hodd : m % 2 = 1) :
    Fintype.card (State m) = 2 * m + 1 ∧
    (∀ (q : State m) (w : List Bool),
      evalWord m (by omega) q (w ++ w) = q → evalWord m (by omega) q w = q) ∧
    (∃ w : List Bool, w.length = m * m + 2 * m - 1 ∧
      ∀ q : State m, evalWord m (by omega) q w = State.sink) ∧
    (∀ (w : List Bool) (q₀ : State m),
      (∀ q : State m, evalWord m (by omega) q w = q₀) →
      m * m + 2 * m - 1 ≤ w.length) ∧
    4 * (m * m + 2 * m - 1) = (2 * m + 1) * (2 * m + 1) + 2 * (2 * m + 1) - 7 := by
  have hm1 : 1 ≤ m := by omega
  refine ⟨card_State m,
          fun q w hw2 => Im_no_involutions hm hodd q w hw2,
          ⟨resetWord m, resetWord_length hm1, fun q => resetWord_resets hm1 q⟩,
          fun w q₀ hsync => Im_reset_length_ge (by omega) w q₀ hsync, ?_⟩
  zify [show 1 ≤ m * m + 2 * m by nlinarith,
        show 7 ≤ (2 * m + 1) * (2 * m + 1) + 2 * (2 * m + 1) by nlinarith]
  ring

/-! ## Section 5: Corollary — Quadratic Lower Bound for ALL Integers `n ≥ 7` (`I_m^{(r)}`) -/

/-- Padded binary DFA `I_m^{(r)}` on `2m + 1 + r` states: `Sum.inl q` for `q : State m` and
    `Sum.inr i` (`i : Fin r`) for transient source states `q_{i+1}` with
    `q_{i+1} → q_i → ... → q_1 → node 0` (`-m`) under both letters `a` and `b`. -/
abbrev PaddedState (m r : ℕ) := State m ⊕ Fin r

def paddedStep (m r : ℕ) (hm : 1 ≤ m) (q : PaddedState m r) (c : Bool) : PaddedState m r :=
  match q with
  | Sum.inl s => Sum.inl (step m hm s c)
  | Sum.inr i =>
    if h : i.val = 0 then Sum.inl (State.node ⟨0, by omega⟩)
    else Sum.inr ⟨i.val - 1, by have := i.isLt; omega⟩

def paddedEval (m r : ℕ) (hm : 1 ≤ m) (q : PaddedState m r) (w : List Bool) : PaddedState m r :=
  w.foldl (paddedStep m r hm) q

lemma paddedEval_inl {m r : ℕ} (hm : 1 ≤ m) (s : State m) (w : List Bool) :
    paddedEval m r hm (Sum.inl s) w = Sum.inl (evalWord m hm s w) := by
  induction w generalizing s with
  | nil => rfl
  | cons c rest ih => exact ih (step m hm s c)

lemma paddedEval_inr_progress {m r : ℕ} (hm : 1 ≤ m) (i : Fin r) (w : List Bool) :
    (w.length ≤ i.val ∧ paddedEval m r hm (Sum.inr i) w =
      Sum.inr ⟨i.val - w.length, by have := i.isLt; omega⟩) ∨
    (i.val < w.length ∧ ∃ s : State m, paddedEval m r hm (Sum.inr i) w = Sum.inl s) := by
  induction w generalizing i with
  | nil =>
    exact Or.inl ⟨Nat.zero_le _, by simp [paddedEval]⟩
  | cons c rest ih =>
    simp only [paddedEval, List.foldl_cons, List.length_cons, paddedStep]
    by_cases h0 : i.val = 0
    · simp only [h0, ↓reduceDIte]
      right
      refine ⟨by omega, evalWord m hm (State.node ⟨0, by omega⟩) rest, ?_⟩
      exact paddedEval_inl hm _ rest
    · simp only [h0, ↓reduceDIte]
      rcases ih ⟨i.val - 1, by have := i.isLt; omega⟩ with ⟨hle, hEq⟩ | ⟨hlt, s, hs⟩
      · dsimp at hle
        left
        refine ⟨by omega, ?_⟩
        rw [show rest.foldl (paddedStep m r hm) (Sum.inr ⟨i.val - 1, by have := i.isLt; omega⟩) =
            paddedEval m r hm (Sum.inr ⟨i.val - 1, by have := i.isLt; omega⟩) rest from rfl, hEq]
        congr 1; exact Fin.ext (by dsimp; omega)
      · dsimp at hlt
        right
        exact ⟨by omega, s, hs⟩

lemma padded_no_involutions {m r : ℕ} (hm : 3 ≤ m) (hodd : m % 2 = 1)
    (q : PaddedState m r) (w : List Bool)
    (hw2 : paddedEval m r (by omega) q (w ++ w) = q) :
    paddedEval m r (by omega) q w = q := by
  have hm1 : 1 ≤ m := by omega
  cases q with
  | inl s =>
    rw [paddedEval_inl] at hw2 ⊢
    exact congrArg Sum.inl (Im_no_involutions hm hodd s w (Sum.inl.inj hw2))
  | inr i =>
    rcases paddedEval_inr_progress hm1 i (w ++ w) with ⟨hle, hEq⟩ | ⟨_, s, hs⟩
    · rw [hEq] at hw2
      have hval : i.val - (w ++ w).length = i.val := congrArg Fin.val (Sum.inr.inj hw2)
      rw [List.length_append] at hval hle
      have hw0 : w.length = 0 := by omega
      have hwnil : w = [] := List.eq_nil_of_length_eq_zero hw0
      subst hwnil; rfl
    · rw [hs] at hw2; cases hw2

lemma padded_resets {m r : ℕ} (hm : 1 ≤ m) (q : PaddedState m r) :
    paddedEval m r hm q (List.replicate r true ++ resetWord m) = Sum.inl State.sink := by
  have hfold : paddedEval m r hm q (List.replicate r true ++ resetWord m) =
      paddedEval m r hm (paddedEval m r hm q (List.replicate r true)) (resetWord m) :=
    List.foldl_append
  rw [hfold]
  cases q with
  | inl s =>
    rw [paddedEval_inl, paddedEval_inl, resetWord_resets hm]
  | inr i =>
    rcases paddedEval_inr_progress hm i (List.replicate r true) with ⟨hle, _⟩ | ⟨_, s, hs⟩
    · rw [List.length_replicate] at hle; have := i.isLt; omega
    · rw [hs, paddedEval_inl, resetWord_resets hm]

lemma padded_reset_length_ge {m r : ℕ} (hm : 2 ≤ m) (w : List Bool) (q₀ : PaddedState m r)
    (hsync : ∀ q : PaddedState m r, paddedEval m r (by omega) q w = q₀) :
    m * m + 2 * m - 1 ≤ w.length := by
  have hm1 : 1 ≤ m := by omega
  have hsink := hsync (Sum.inl State.sink)
  rw [paddedEval_inl, evalWord_sink] at hsink
  subst hsink
  apply Im_reset_length_ge hm w State.sink
  intro s
  have hs := hsync (Sum.inl s)
  rw [paddedEval_inl] at hs
  exact Sum.inl.inj hs

/-- **Corollary (`arXiv:2508.15655v4` §2 Item A8 — All Integers `n ≥ 7`):**
    For every `n ≥ 7`, there exists an explicit binary complete synchronizing DFA without
    involutions on `n` states (`PaddedState m r` with `m ≥ 3` odd, `r ≤ 3`, `2m + 1 + r = n`)
    whose reset threshold `L` satisfies:
    - `m^2 + 2m - 1 ≤ L` for every synchronizing word,
    - `4 * (m^2 + 2m - 1) + 4 * n + 4 ≥ n^2` (i.e. `L ≥ n^2 / 4 - n - 1`), and
    - `n + n / 2 - 2 < m^2 + 2m - 1` (strictly beating Ananichev 2010's bound for all `n ≥ 7`). -/
theorem corollary_all_n_ge_7 (n : ℕ) (hn : 7 ≤ n) :
    ∃ (m r : ℕ) (hm : 3 ≤ m),
      m % 2 = 1 ∧
      r ≤ 3 ∧
      Fintype.card (PaddedState m r) = n ∧
      (∀ (q : PaddedState m r) (w : List Bool),
        paddedEval m r (by omega) q (w ++ w) = q →
        paddedEval m r (by omega) q w = q) ∧
      (∃ w : List Bool, ∀ q : PaddedState m r,
        paddedEval m r (by omega) q w = Sum.inl State.sink) ∧
      (∀ (w : List Bool) (q₀ : PaddedState m r),
        (∀ q : PaddedState m r, paddedEval m r (by omega) q w = q₀) →
        m * m + 2 * m - 1 ≤ w.length) ∧
      n * n ≤ 4 * (m * m + 2 * m - 1) + 4 * n + 4 ∧
      n + n / 2 - 2 < m * m + 2 * m - 1 := by
  let half := (n - 1) / 2
  let m := if half % 2 = 1 then half else half - 1
  have hm : 3 ≤ m := by dsimp [m, half]; split_ifs <;> omega
  have hodd : m % 2 = 1 := by dsimp [m, half]; split_ifs <;> omega
  have h2m_le : 2 * m + 1 ≤ n := by dsimp [m, half]; split_ifs <;> omega
  let r := n - (2 * m + 1)
  have hr : r ≤ 3 := by dsimp [r, m, half]; split_ifs <;> omega
  have hcard : Fintype.card (PaddedState m r) = n := by
    rw [Fintype.card_sum, card_State, Fintype.card_fin]
    omega
  have hquad : n * n ≤ 4 * (m * m + 2 * m - 1) + 4 * n + 4 := by
    have h2m_ge : n ≤ 2 * m + 4 := by omega
    zify [show 1 ≤ m * m + 2 * m by nlinarith]
    nlinarith
  have hbeat : n + n / 2 - 2 < m * m + 2 * m - 1 := by
    have h2m_ge : n ≤ 2 * m + 4 := by omega
    by_cases h10 : n ≤ 10
    · have hm3 : m = 3 := by dsimp [m, half]; split_ifs <;> omega
      rw [hm3]; omega
    · have hm4 : 4 ≤ m := by omega
      have hdiv : 2 * (n / 2) ≤ n := Nat.mul_div_le n 2
      zify [show 1 ≤ m * m + 2 * m by nlinarith, show 2 ≤ n + n / 2 by omega]
      nlinarith
  exact ⟨m, r, hm, hodd, hr, hcard,
    fun q w hw2 => padded_no_involutions hm hodd q w hw2,
    ⟨List.replicate r true ++ resetWord m, fun q => padded_resets (by omega) q⟩,
    fun w q₀ hsync => padded_reset_length_ge (by omega) w q₀ hsync,
    hquad, hbeat⟩

end OpenMath.Volkov250815655A8NoInvolutions
