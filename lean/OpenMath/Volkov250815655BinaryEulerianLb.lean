import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic

/-!
# Exact Reset Threshold `(n^2 - 5) / 2` for Binary Eulerian Synchronizing Automata (All Odd `n ≥ 5`)

Formalization of `targets/volkov-2508.15655-binary-eulerian-lb/PROOF.md`, resolving the lower-bound
problem of M. Szykuła & V. Vorel (`arXiv:1604.02879v2`, §1 & §5) and M. V. Volkov
(`arXiv:2508.15655v4`, §2 Item A6, line 416) for all odd `n = 2k + 1 ≥ 5`.

## Main Theorem (`theorem_volkov_binary_eulerian_exact`)

For every integer `k ≥ 2` and `n = 2k + 1`, the binary complete DFA `M_n = (Fin n, Bool, δ)`
(`false = a`, `true = b`) defined by
- `δ(i, a) = 0` for `i ∈ {0, 1}`, and `2k + 2 - i` for `2 ≤ i ≤ 2k`,
- `δ(i, b) = 2k - i` for `0 ≤ i ≤ 2k - 2`, and `1` for `i ∈ {2k - 1, 2k}`,
satisfies:
1. **Eulerian (`eulerian_indegree_two`):** every state has out-degree `2` and in-degree `2`.
2. **Strongly connected (`strongly_connected`):** every state reaches every other state.
3. **Exact upper bound (`resetWord_resets`, `resetWord_length`):** the explicit word
   `w_k = (bb(ab)^k)^{k - 1} bb(ab)^{k - 1}` has length `2k^2 + 2k - 2 = (n^2 - 5) / 2` and
   resets every state to `1`.
4. **Exact lower bound (`reset_word_length_ge`):** every synchronizing word `w` of `M_n` has
   length `≥ 2k^2 + 2k - 2 = (n^2 - 5) / 2`, proved via the exact closed complement-dual
   backward-orbit decomposition `O_1 ∪ … ∪ O_n` and `1`-Lipschitz potential `φ`.
-/

namespace OpenMath.Volkov250815655BinaryEulerianLb

/-! ## Section 1: Automaton Definition, Eulerianness, Strong Connectivity, and Preimages -/

/-- Transition of letter `a` (`false`) on `Fin (2*k + 1)`. -/
def dA (k : ℕ) (i : Fin (2 * k + 1)) : Fin (2 * k + 1) :=
  if h : i.val ≤ 1 then ⟨0, by omega⟩
  else ⟨2 * k + 2 - i.val, by have := i.isLt; omega⟩

/-- Transition of letter `b` (`true`) on `Fin (2 * k + 1)`. -/
def dB (k : ℕ) (hk : 2 ≤ k) (i : Fin (2 * k + 1)) : Fin (2 * k + 1) :=
  if h : i.val ≤ 2 * k - 2 then ⟨2 * k - i.val, by omega⟩
  else ⟨1, by omega⟩

/-- Single-letter transition (`false = a`, `true = b`). -/
def step (k : ℕ) (hk : 2 ≤ k) (i : Fin (2 * k + 1)) (c : Bool) : Fin (2 * k + 1) :=
  if c then dB k hk i else dA k i

/-- Extended transition `δ(q, w)`. -/
def evalWord (k : ℕ) (hk : 2 ≤ k) (q : Fin (2 * k + 1)) (w : List Bool) : Fin (2 * k + 1) :=
  w.foldl (step k hk) q

lemma evalWord_nil {k : ℕ} (hk : 2 ≤ k) (q : Fin (2 * k + 1)) :
    evalWord k hk q [] = q := rfl

lemma evalWord_cons {k : ℕ} (hk : 2 ≤ k) (q : Fin (2 * k + 1)) (c : Bool) (w : List Bool) :
    evalWord k hk q (c :: w) = evalWord k hk (step k hk q c) w := rfl

lemma evalWord_append {k : ℕ} (hk : 2 ≤ k) (q : Fin (2 * k + 1)) (u v : List Bool) :
    evalWord k hk q (u ++ v) = evalWord k hk (evalWord k hk q u) v :=
  List.foldl_append

/-- Preimage of a state set `S` under letter `a` (`α(S)`). -/
def α (k : ℕ) (S : Finset (Fin (2 * k + 1))) : Finset (Fin (2 * k + 1)) :=
  Finset.univ.filter (fun i => dA k i ∈ S)

/-- Preimage of a state set `S` under letter `b` (`β(S)`). -/
def β (k : ℕ) (hk : 2 ≤ k) (S : Finset (Fin (2 * k + 1))) : Finset (Fin (2 * k + 1)) :=
  Finset.univ.filter (fun i => dB k hk i ∈ S)

/-- Preimage under a single letter `c` (`false = α`, `true = β`). -/
def pre (k : ℕ) (hk : 2 ≤ k) (c : Bool) (S : Finset (Fin (2 * k + 1))) : Finset (Fin (2 * k + 1)) :=
  if c then β k hk S else α k S

/-- Backward operator word `preList k hk vs S`: applies letters of `vs` from left to right. -/
def preList (k : ℕ) (hk : 2 ≤ k) (vs : List Bool) (S : Finset (Fin (2 * k + 1))) :
    Finset (Fin (2 * k + 1)) :=
  vs.foldl (fun T c => pre k hk c T) S

lemma preList_append {k : ℕ} (hk : 2 ≤ k) (u v : List Bool) (S : Finset (Fin (2 * k + 1))) :
    preList k hk (u ++ v) S = preList k hk v (preList k hk u S) :=
  List.foldl_append

lemma mem_pre {k : ℕ} (hk : 2 ≤ k) (c : Bool) (S : Finset (Fin (2 * k + 1)))
    (i : Fin (2 * k + 1)) : i ∈ pre k hk c S ↔ step k hk i c ∈ S := by
  cases c <;> simp [pre, step, α, β]

lemma mem_preList_reverse {k : ℕ} (hk : 2 ≤ k) (w : List Bool) (S : Finset (Fin (2 * k + 1)))
    (i : Fin (2 * k + 1)) :
    i ∈ preList k hk w.reverse S ↔ evalWord k hk i w ∈ S := by
  induction w generalizing i with
  | nil => simp [preList, evalWord]
  | cons c rest ih =>
    rw [List.reverse_cons, preList_append, evalWord_cons]
    change i ∈ pre k hk c (preList k hk rest.reverse S) ↔ _
    rw [mem_pre, ih]

/-- Identity (1): `α` and `β` commute with set complementation `Finset.univ \ S`. -/
lemma α_sdiff_univ {k : ℕ} (S : Finset (Fin (2 * k + 1))) :
    α k (Finset.univ \ S) = Finset.univ \ α k S := by
  ext i; simp [α]

lemma β_sdiff_univ {k : ℕ} (hk : 2 ≤ k) (S : Finset (Fin (2 * k + 1))) :
    β k hk (Finset.univ \ S) = Finset.univ \ β k hk S := by
  ext i; simp [β]

lemma pre_sdiff_univ {k : ℕ} (hk : 2 ≤ k) (c : Bool) (S : Finset (Fin (2 * k + 1))) :
    pre k hk c (Finset.univ \ S) = Finset.univ \ pre k hk c S := by
  cases c
  · exact α_sdiff_univ S
  · exact β_sdiff_univ hk S

/-- **Eulerianness:** Every state `q` has total in-degree `|a⁻¹(q)| + |b⁻¹(q)| = 2`. -/
theorem eulerian_indegree_two {k : ℕ} (hk : 2 ≤ k) (q : Fin (2 * k + 1)) :
    (Finset.univ.filter (fun i => dA k i = q)).card +
    (Finset.univ.filter (fun i => dB k hk i = q)).card = 2 := by
  have hq := q.isLt
  by_cases hq0 : q.val = 0
  · have hA : Finset.univ.filter (fun i => dA k i = q) = {⟨0, by omega⟩, ⟨1, by omega⟩} := by
      ext i; simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_insert,
        Finset.mem_singleton, Fin.ext_iff, dA]
      have hi := i.isLt; split_ifs <;> dsimp <;> omega
    have hB : Finset.univ.filter (fun i => dB k hk i = q) = ∅ := by
      ext i; simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.notMem_empty,
        iff_false, Fin.ext_iff, dB]
      have hi := i.isLt; split_ifs <;> dsimp <;> omega
    rw [hA, hB, Finset.card_pair (by intro h; have := congrArg Fin.val h; dsimp at this; omega),
        Finset.card_empty]
  · by_cases hq1 : q.val = 1
    · have hA : Finset.univ.filter (fun i => dA k i = q) = ∅ := by
        ext i; simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.notMem_empty,
          iff_false, Fin.ext_iff, dA]
        have hi := i.isLt; split_ifs <;> dsimp <;> omega
      have hB : Finset.univ.filter (fun i => dB k hk i = q) =
          {⟨2 * k - 1, by omega⟩, ⟨2 * k, by omega⟩} := by
        ext i; simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_insert,
          Finset.mem_singleton, Fin.ext_iff, dB]
        have hi := i.isLt; split_ifs <;> dsimp <;> omega
      rw [hA, hB, Finset.card_empty,
          Finset.card_pair (by intro h; have := congrArg Fin.val h; dsimp at this; omega)]
    · have hA : Finset.univ.filter (fun i => dA k i = q) = {⟨2 * k + 2 - q.val, by omega⟩} := by
        ext i; simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_singleton,
          Fin.ext_iff, dA]
        have hi := i.isLt; split_ifs <;> dsimp <;> omega
      have hB : Finset.univ.filter (fun i => dB k hk i = q) = {⟨2 * k - q.val, by omega⟩} := by
        ext i; simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_singleton,
          Fin.ext_iff, dB]
        have hi := i.isLt; split_ifs <;> dsimp <;> omega
      rw [hA, hB, Finset.card_singleton, Finset.card_singleton]

/-- **Strong Connectivity:** Every state `p` reaches every state `q` via some word over `{a, b}`. -/
theorem strongly_connected {k : ℕ} (hk : 2 ≤ k) (p q : Fin (2 * k + 1)) :
    ∃ w : List Bool, evalWord k hk p w = q := by
  have hba : ∀ i : Fin (2 * k + 1),
      evalWord k hk i [true, false] =
        if h : i.val ≤ 2 * k - 2 then ⟨i.val + 2, by omega⟩ else ⟨0, by omega⟩ := by
    intro i
    change dA k (dB k hk i) = _
    by_cases h1 : i.val ≤ 2 * k - 2
    · rw [dif_pos h1]; unfold dB; rw [dif_pos h1]; unfold dA
      rw [dif_neg (by dsimp; omega)]
      apply Fin.ext; dsimp; omega
    · rw [dif_neg h1]; unfold dB; rw [dif_neg h1]; unfold dA
      rw [dif_pos (by dsimp; omega)]
  have hba_rep : ∀ (t : ℕ) (i : Fin (2 * k + 1)) (h : i.val + 2 * t ≤ 2 * k),
      evalWord k hk i (List.replicate t [true, false]).flatten = ⟨i.val + 2 * t, by omega⟩ := by
    intro t
    induction t with
    | zero => intro i _; apply Fin.ext; simp [evalWord]
    | succ t ih =>
      intro i hi
      rw [List.replicate_succ, List.flatten_cons, evalWord_append, hba,
          dif_pos (by omega : i.val ≤ 2 * k - 2), ih ⟨i.val + 2, by omega⟩ (by dsimp; omega)]
      apply Fin.ext; dsimp; omega
  have hto0 : ∀ x : Fin (2 * k + 1), ∃ u : List Bool, evalWord k hk x u = ⟨0, by omega⟩ := by
    intro x
    let t := (2 * k - x.val) / 2
    have hle : x.val + 2 * t ≤ 2 * k := by dsimp [t]; omega
    have hge : 2 * k - 1 ≤ x.val + 2 * t := by dsimp [t]; have := x.isLt; omega
    refine ⟨(List.replicate t [true, false]).flatten ++ [true, false], ?_⟩
    rw [evalWord_append, hba_rep t x hle, hba, dif_neg (by dsimp; omega)]
  have hfrom0 : ∀ y : Fin (2 * k + 1), ∃ v : List Bool, evalWord k hk ⟨0, by omega⟩ v = y := by
    intro y
    by_cases heven : y.val % 2 = 0
    · refine ⟨(List.replicate (y.val / 2) [true, false]).flatten, ?_⟩
      rw [hba_rep (y.val / 2) ⟨0, by omega⟩ (by have := y.isLt; dsimp; omega)]
      apply Fin.ext; dsimp; omega
    · have h01 : evalWord k hk ⟨0, by omega⟩ [true, true] = ⟨1, by omega⟩ := by
        change dB k hk (dB k hk ⟨0, by omega⟩) = ⟨1, by omega⟩
        have hstep1 : dB k hk ⟨0, by omega⟩ = ⟨2 * k, by omega⟩ := by
          unfold dB; rw [dif_pos (by dsimp; omega)]; exact Fin.ext (by dsimp)
        rw [hstep1]; unfold dB; rw [dif_neg (by dsimp; omega)]
      refine ⟨[true, true] ++ (List.replicate ((y.val - 1) / 2) [true, false]).flatten, ?_⟩
      rw [evalWord_append, h01, hba_rep ((y.val - 1) / 2) ⟨1, by omega⟩ (by have := y.isLt; dsimp; omega)]
      apply Fin.ext; dsimp; omega
  rcases hto0 p with ⟨u, hu⟩
  rcases hfrom0 q with ⟨v, hv⟩
  exact ⟨u ++ v, by rw [evalWord_append, hu, hv]⟩

/-! ## Section 2: Contiguous Intervals and Preimage Identities (P1)–(P6) -/

/-- Contiguous interval `[x, y] := { i : Fin (2*k + 1) | x ≤ i.val ∧ i.val ≤ y }`. -/
def ivl (k : ℕ) (x y : ℕ) : Finset (Fin (2 * k + 1)) :=
  Finset.univ.filter (fun i => x ≤ i.val ∧ i.val ≤ y)

lemma mem_ivl {k x y : ℕ} {i : Fin (2 * k + 1)} :
    i ∈ ivl k x y ↔ x ≤ i.val ∧ i.val ≤ y := by
  simp [ivl]

lemma card_ivl {k x y : ℕ} (hxy : x ≤ y) (hy : y ≤ 2 * k) :
    (ivl k x y).card = y + 1 - x := by
  have hbij : (ivl k x y).card = (Finset.range (y + 1 - x)).card := by
    apply Finset.card_bij (fun (i : Fin (2 * k + 1)) _ => i.val - x)
    · intro i hi; rw [mem_ivl] at hi; exact Finset.mem_range.mpr (by omega)
    · intro i₁ h₁ i₂ h₂ hEq; rw [mem_ivl] at h₁ h₂; exact Fin.ext (by omega)
    · intro j hj
      have hjt := Finset.mem_range.mp hj
      exact ⟨⟨x + j, by omega⟩, mem_ivl.mpr ⟨by dsimp; omega, by dsimp; omega⟩, by dsimp; omega⟩
  rw [hbij, Finset.card_range]

lemma ivl_zero_all (k : ℕ) : ivl k 0 (2 * k) = Finset.univ := by
  ext i; simp only [mem_ivl, Finset.mem_univ, iff_true]; have := i.isLt; omega

/-- (P1): For `2 ≤ x ≤ y ≤ 2k`, `α([x, y]) = [2k + 2 - y, 2k + 2 - x]`. -/
lemma p1 {k x y : ℕ} (hx : 2 ≤ x) (hxy : x ≤ y) (hy : y ≤ 2 * k) :
    α k (ivl k x y) = ivl k (2 * k + 2 - y) (2 * k + 2 - x) := by
  ext i; simp only [α, Finset.mem_filter, Finset.mem_univ, true_and, mem_ivl, dA]
  have hi := i.isLt; split_ifs <;> dsimp <;> omega

/-- (P2): For `2 ≤ x ≤ y ≤ 2k - 2`, `β([x, y]) = [2k - y, 2k - x]`. -/
lemma p2 {k x y : ℕ} (hk : 2 ≤ k) (hx : 2 ≤ x) (hxy : x ≤ y) (hy : y ≤ 2 * k - 2) :
    β k hk (ivl k x y) = ivl k (2 * k - y) (2 * k - x) := by
  ext i; simp only [β, Finset.mem_filter, Finset.mem_univ, true_and, mem_ivl, dB]
  have hi := i.isLt; split_ifs <;> dsimp <;> omega

/-- (P3): For `1 ≤ r ≤ 2k - 2`, `β([0, r]) = [2k - r, 2k]`. -/
lemma p3 {k r : ℕ} (hk : 2 ≤ k) (hr1 : 1 ≤ r) (hr2 : r ≤ 2 * k - 2) :
    β k hk (ivl k 0 r) = ivl k (2 * k - r) (2 * k) := by
  ext i; simp only [β, Finset.mem_filter, Finset.mem_univ, true_and, mem_ivl, dB]
  have hi := i.isLt; split_ifs <;> dsimp <;> omega

/-- (P4): For `2 ≤ r ≤ 2k - 1`, `β([2k + 1 - r, 2k]) = [0, r - 1]`. -/
lemma p4 {k r : ℕ} (hk : 2 ≤ k) (hr2 : 2 ≤ r) (hrhi : r ≤ 2 * k - 1) :
    β k hk (ivl k (2 * k + 1 - r) (2 * k)) = ivl k 0 (r - 1) := by
  ext i; simp only [β, Finset.mem_filter, Finset.mem_univ, true_and, mem_ivl, dB]
  have hi := i.isLt; split_ifs <;> dsimp <;> omega

/-- (P5): For `2 ≤ r ≤ 2k - 2`, `β([2k - r, 2k - 1]) = [1, r]`. -/
lemma p5 {k r : ℕ} (hk : 2 ≤ k) (hr2 : 2 ≤ r) (hrhi : r ≤ 2 * k - 2) :
    β k hk (ivl k (2 * k - r) (2 * k - 1)) = ivl k 1 r := by
  ext i; simp only [β, Finset.mem_filter, Finset.mem_univ, true_and, mem_ivl, dB]
  have hi := i.isLt; split_ifs <;> dsimp <;> omega

/-- (P6a): For `2 ≤ r ≤ 2k`, `α([1, r]) = [2k + 2 - r, 2k]`. -/
lemma p6_alpha {k r : ℕ} (hr2 : 2 ≤ r) (hrhi : r ≤ 2 * k) :
    α k (ivl k 1 r) = ivl k (2 * k + 2 - r) (2 * k) := by
  ext i; simp only [α, Finset.mem_filter, Finset.mem_univ, true_and, mem_ivl, dA]
  have hi := i.isLt; split_ifs <;> dsimp <;> omega

/-- (P6b): For `2 ≤ r ≤ 2k - 2`, `β([1, r]) = [2k - r, 2k]`. -/
lemma p6_beta_lt {k r : ℕ} (hk : 2 ≤ k) (hr2 : 2 ≤ r) (hrhi : r ≤ 2 * k - 2) :
    β k hk (ivl k 1 r) = ivl k (2 * k - r) (2 * k) := by
  ext i; simp only [β, Finset.mem_filter, Finset.mem_univ, true_and, mem_ivl, dB]
  have hi := i.isLt; split_ifs <;> dsimp <;> omega

/-- (P6b-top): `β([1, 2k]) = univ`. -/
lemma p6_beta_top {k : ℕ} (hk : 2 ≤ k) :
    β k hk (ivl k 1 (2 * k)) = Finset.univ := by
  ext i; simp only [β, Finset.mem_filter, Finset.mem_univ, true_and, mem_ivl, dB, iff_true]
  have hi := i.isLt; split_ifs <;> dsimp <;> omega

/-- Extra `I_0` identities for `r = 2`, `4 ≤ r ≤ 2k`, and `r = 2k`. -/
lemma alpha_ivl_0_1 (k : ℕ) : α k (ivl k 0 1) = ivl k 0 1 := by
  ext i; simp only [α, Finset.mem_filter, Finset.mem_univ, true_and, mem_ivl, dA]
  have hi := i.isLt; split_ifs <;> dsimp <;> omega

lemma beta_ivl_0_top {k : ℕ} (hk : 2 ≤ k) :
    β k hk (ivl k 0 (2 * k - 1)) = ivl k 1 (2 * k) := by
  ext i; simp only [β, Finset.mem_filter, Finset.mem_univ, true_and, mem_ivl, dB]
  have hi := i.isLt; split_ifs <;> dsimp <;> omega

lemma alpha_ivl_0_compl {k r : ℕ} (hr4 : 4 ≤ r) (hrhi : r ≤ 2 * k) :
    α k (ivl k 0 (r - 1)) = Finset.univ \ ivl k 2 (2 * k + 2 - r) := by
  ext i; simp only [α, Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_sdiff, mem_ivl, dA]
  have hi := i.isLt; split_ifs <;> dsimp <;> omega

/-! ## Section 3: Exact Closed Orbit Decomposition & 1-Lipschitz Potential `φ` -/

/-- Canonical `m`-element interval `U_m` (`2 ≤ m ≤ 2k + 1`). -/
def Uset (k m : ℕ) : Finset (Fin (2 * k + 1)) :=
  if m ≥ 2 * k + 1 then Finset.univ
  else if m % 2 = 0 then ivl k 0 (m - 1)
  else ivl k (2 * k + 1 - m) (2 * k)

/-- Main-arm set `I_t^{(r)}` for even `r ∈ {2, 4, …, 2k}` and `0 ≤ t ≤ 2k + 1 - r`. -/
def Iset (k r t : ℕ) : Finset (Fin (2 * k + 1)) :=
  if t = 0 then ivl k 0 (r - 1)
  else if t % 2 = 1 then ivl k (2 * k + 1 - r - (t - 1)) (2 * k - (t - 1))
  else ivl k t (t + r - 1)

/-- Complement-arm interval `G_t^{(r)}` (`J_t = univ \ G_t`) for even `r ∈ {4, …, 2k}` and
    `0 ≤ t ≤ r / 2 - 1`. -/
def Gset (k r t : ℕ) : Finset (Fin (2 * k + 1)) :=
  if t % 2 = 0 then ivl k (r - t) (2 * k - t)
  else ivl k (t + 1) (2 * k + 1 - r + t)

/-- Dead-end arm set `J_t^{(r)} := univ \ G_t^{(r)}`. -/
def Jset (k r t : ℕ) : Finset (Fin (2 * k + 1)) :=
  Finset.univ \ Gset k r t

lemma Jset_zero {k r : ℕ} (hr1 : 1 ≤ r) (hrhi : r ≤ 2 * k) :
    Jset k r 0 = Iset k r 0 := by
  ext i
  simp only [Jset, Gset, Iset, Finset.mem_sdiff, Finset.mem_univ, true_and, mem_ivl,
             show (0 : ℕ) % 2 = 0 by rfl, ↓reduceIte, Nat.sub_zero]
  have hi := i.isLt; omega

lemma Iset_2_1 {k : ℕ} : Iset k 2 1 = ivl k (2 * k - 1) (2 * k) := by
  unfold Iset
  rw [if_neg (by omega), if_pos (by omega)]
  congr 1 <;> omega

lemma Iset_exit {k r : ℕ} (hr2 : 2 ≤ r) (hrhi : r ≤ 2 * k) (heven : r % 2 = 0) :
    Iset k r (2 * k + 1 - r) = ivl k 1 r := by
  unfold Iset
  rw [if_neg (by omega), if_pos (by omega)]
  congr 1 <;> omega

/-- **Lemma 1 (Main arm & dead-end arm transitions on `P_r`, even `2 ≤ r ≤ 2k`).** -/
lemma lemma1_main_root {k r : ℕ} (hk : 2 ≤ k) (hr2 : 2 ≤ r) (hrhi : r ≤ 2 * k) (heven : r % 2 = 0) :
    β k hk (Iset k r 0) = Iset k r 1 ∧
    (if 4 ≤ r then α k (Iset k r 0) = Jset k r 1 else α k (Iset k r 0) = Iset k r 0) := by
  constructor
  · unfold Iset
    simp only [↓reduceIte, show (1 : ℕ) ≠ 0 by omega, show (1 : ℕ) % 2 = 1 by omega, Nat.sub_self,
               Nat.sub_zero]
    by_cases htop : r = 2 * k
    · subst htop; rw [beta_ivl_0_top hk]; congr 1; omega
    · rw [p3 hk (by omega) (by omega)]; congr 1; omega
  · split_ifs with hr4
    · unfold Iset Jset Gset
      simp only [↓reduceIte, show (1 : ℕ) % 2 ≠ 0 by omega]
      rw [alpha_ivl_0_compl hr4 hrhi]
      congr 1; congr 1 <;> omega
    · have hr_eq2 : r = 2 := by omega
      subst hr_eq2
      simpa [Iset] using alpha_ivl_0_1 k

lemma lemma1_main_interior {k r t : ℕ} (hk : 2 ≤ k) (hr2 : 2 ≤ r) (hrhi : r ≤ 2 * k) (heven : r % 2 = 0)
    (ht1 : 1 ≤ t) (hthi : t ≤ 2 * k - r) :
    (t % 2 = 1 → β k hk (Iset k r t) = Iset k r (t - 1) ∧ α k (Iset k r t) = Iset k r (t + 1)) ∧
    (t % 2 = 0 → α k (Iset k r t) = Iset k r (t - 1) ∧ β k hk (Iset k r t) = Iset k r (t + 1)) := by
  constructor
  · intro hodd
    have hI : Iset k r t = ivl k (2 * k + 1 - r - (t - 1)) (2 * k - (t - 1)) := by
      unfold Iset; rw [if_neg (by omega), if_pos hodd]
    rw [hI]
    constructor
    · by_cases ht_eq1 : t = 1
      · subst ht_eq1
        simp only [Nat.sub_self, Nat.sub_zero, Iset, ↓reduceIte]
        exact p4 hk hr2 (by omega)
      · rw [p2 hk (by omega) (by omega) (by omega)]
        unfold Iset; rw [if_neg (by omega), if_neg (by omega)]
        congr 1 <;> omega
    · rw [p1 (by omega) (by omega) (by omega)]
      unfold Iset; rw [if_neg (by omega), if_neg (by omega)]
      congr 1 <;> omega
  · intro hev
    have hI : Iset k r t = ivl k t (t + r - 1) := by
      unfold Iset; rw [if_neg (by omega), if_neg (by omega)]
    rw [hI]
    constructor
    · rw [p1 (by omega) (by omega) (by omega)]
      unfold Iset; rw [if_neg (by omega), if_pos (by omega)]
      congr 1 <;> omega
    · by_cases hlast : t = 2 * k - r
      · subst hlast
        have hEq : ivl k (2 * k - r) (2 * k - r + r - 1) = ivl k (2 * k - r) (2 * k - 1) := by
          congr 1; omega
        rw [hEq, p5 hk hr2 (by omega)]
        rw [show 2 * k - r + 1 = 2 * k + 1 - r by omega, Iset_exit hr2 hrhi heven]
      · rw [p2 hk (by omega) (by omega) (by omega)]
        unfold Iset; rw [if_neg (by omega), if_pos (by omega)]
        congr 1 <;> omega

lemma lemma1_deadend {k r t : ℕ} (hk : 2 ≤ k) (hr4 : 4 ≤ r) (hrhi : r ≤ 2 * k) (heven : r % 2 = 0)
    (ht1 : 1 ≤ t) (hthi : t ≤ r / 2 - 1) :
    (t % 2 = 1 →
      α k (Jset k r t) = Jset k r (t - 1) ∧
      β k hk (Jset k r t) = if t < r / 2 - 1 then Jset k r (t + 1) else Jset k r t) ∧
    (t % 2 = 0 →
      β k hk (Jset k r t) = Jset k r (t - 1) ∧
      α k (Jset k r t) = if t < r / 2 - 1 then Jset k r (t + 1) else Jset k r t) := by
  constructor
  · intro hodd
    have hG : Gset k r t = ivl k (t + 1) (2 * k + 1 - r + t) := by
      unfold Gset; rw [if_neg (by omega)]
    constructor
    · unfold Jset; rw [α_sdiff_univ, hG, p1 (by omega) (by omega) (by omega)]
      congr 1; unfold Gset; rw [if_pos (by omega)]; congr 1 <;> omega
    · unfold Jset; rw [β_sdiff_univ hk, hG, p2 hk (by omega) (by omega) (by omega)]
      split_ifs with hlt
      · congr 1; unfold Gset; rw [if_pos (by omega)]; congr 1 <;> omega
      · congr 1; congr 1 <;> omega
  · intro hev
    have hG : Gset k r t = ivl k (r - t) (2 * k - t) := by
      unfold Gset; rw [if_pos hev]
    constructor
    · unfold Jset; rw [β_sdiff_univ hk, hG, p2 hk (by omega) (by omega) (by omega)]
      congr 1; unfold Gset; rw [if_neg (by omega)]; congr 1 <;> omega
    · unfold Jset; rw [α_sdiff_univ, hG, p1 (by omega) (by omega) (by omega)]
      split_ifs with hlt
      · congr 1; unfold Gset; rw [if_neg (by omega)]; congr 1 <;> omega
      · congr 1; congr 1 <;> omega

lemma lemma1_exit {k r : ℕ} (hk : 2 ≤ k) (hr2 : 2 ≤ r) (hrhi : r ≤ 2 * k) (heven : r % 2 = 0) :
    β k hk (Iset k r (2 * k + 1 - r)) = Uset k (r + 1) ∧
    α k (Iset k r (2 * k + 1 - r)) =
      if 4 ≤ r then Uset k (r - 1) else {⟨2 * k, by omega⟩} := by
  rw [Iset_exit hr2 hrhi heven]
  constructor
  · by_cases htop : r = 2 * k
    · subst htop
      rw [p6_beta_top hk]; unfold Uset; simp
    · rw [p6_beta_lt hk hr2 (by omega)]
      unfold Uset; rw [if_neg (by omega), if_neg (by omega)]; congr 1; omega
  · rw [p6_alpha hr2 hrhi]
    split_ifs with hr4
    · unfold Uset; rw [if_neg (by omega), if_neg (by omega)]; congr 1; omega
    · have hr_eq2 : r = 2 := by omega
      subst hr_eq2
      ext i; simp only [mem_ivl, Finset.mem_singleton, Fin.ext_iff]; have := i.isLt; omega

/-- Step lengths `Δ_m` and base potentials `D_m` (`PROOF.md` §2). -/
def deltaLen (k m : ℕ) : ℕ :=
  if m % 2 = 0 then 2 * k + 2 - m else m + 1

def baseD (k : ℕ) : ℕ → ℕ
  | 0 => 0
  | 1 => 0
  | 2 => 1
  | 3 => 2 * k
  | m + 1 => baseD k m + deltaLen k m

/-- Exact closed form for `baseD k m` yielding `baseD k (2k + 1) = 2k^2 + 2k - 2`. -/
lemma baseD_succ {k m : ℕ} (hm : 3 ≤ m) :
    baseD k (m + 1) = baseD k m + deltaLen k m := by
  match m with
  | 0 => omega
  | 1 => omega
  | 2 => omega
  | m + 3 => rfl

lemma baseD_pair {k j : ℕ} (hj : 2 ≤ j) (hjk : j ≤ k) :
    baseD k (2 * j + 1) = baseD k (2 * j - 1) + (2 * k + 2) := by
  have h1 : baseD k (2 * j) = baseD k (2 * j - 1) + deltaLen k (2 * j - 1) := by
    have hEq : 2 * j = (2 * j - 1) + 1 := by omega
    conv_lhs => rw [hEq]
    exact baseD_succ (by omega)
  have h2 : baseD k (2 * j + 1) = baseD k (2 * j) + deltaLen k (2 * j) :=
    baseD_succ (by omega)
  rw [h2, h1]
  unfold deltaLen
  rw [if_neg (by omega), if_pos (by omega)]
  omega

lemma baseD_top {k : ℕ} (hk : 2 ≤ k) :
    baseD k (2 * k + 1) = 2 * k ^ 2 + 2 * k - 2 := by
  suffices h : ∀ j : ℕ, 1 ≤ j → j ≤ k →
      baseD k (2 * j + 1) = 2 * k + (j - 1) * (2 * k + 2) by
    have htop := h k (by omega) le_rfl
    have hk1 : 1 ≤ k := by omega
    have hcalc : 2 * k + (k - 1) * (2 * k + 2) = 2 * k ^ 2 + 2 * k - 2 := by
      zify [hk1, show 2 ≤ 2 * k ^ 2 + 2 * k by nlinarith]
      ring
    exact htop.trans hcalc
  intro j hj1 hjk
  induction j with
  | zero => omega
  | succ j ih =>
    by_cases hj0 : j = 0
    · subst hj0; simp [baseD]
    · rw [baseD_pair (by omega) hjk, show 2 * (j + 1) - 1 = 2 * j + 1 by omega,
          ih (by omega) (by omega)]
      have hmul : j * (2 * k + 2) = (j - 1) * (2 * k + 2) + (2 * k + 2) := by
        cases j with | zero => omega | succ j' => simp only [Nat.add_sub_cancel]; ring
      rw [show j + 1 - 1 = j by omega, hmul]
      omega

lemma baseD_mono {k m₁ m₂ : ℕ} (h1 : 2 ≤ m₁) (h12 : m₁ ≤ m₂) (h2 : m₂ ≤ 2 * k + 1) (hk : 2 ≤ k) :
    baseD k m₁ ≤ baseD k m₂ := by
  obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le h12
  induction d with
  | zero => exact le_rfl
  | succ d ih =>
    rw [← Nat.add_assoc]
    have hih : baseD k m₁ ≤ baseD k (m₁ + d) := ih (by omega) (by omega)
    by_cases h2eq : m₁ + d = 2
    · rw [h2eq] at hih ⊢
      have h3 : baseD k (2 + 1) = 2 * k := rfl
      have h2' : baseD k 2 = 1 := rfl
      omega
    · rw [baseD_succ (by omega)]; omega

/-- Tagged states of the closed backward orbit universe `U = O_1 ∪ … ∪ O_n` (`PROOF.md` §3). -/
inductive OrbitTag (k : ℕ) where
  | single (q : Fin (2 * k + 1)) : OrbitTag k
  | evenMain (r : ℕ) (hr2 : 2 ≤ r) (hrhi : r ≤ 2 * k) (heven : r % 2 = 0)
      (t : ℕ) (ht : t ≤ 2 * k + 1 - r) : OrbitTag k
  | evenDead (r : ℕ) (hr4 : 4 ≤ r) (hrhi : r ≤ 2 * k) (heven : r % 2 = 0)
      (t : ℕ) (ht1 : 1 ≤ t) (hthi : t ≤ r / 2 - 1) : OrbitTag k
  | oddMain (m : ℕ) (hm3 : 3 ≤ m) (hmhi : m ≤ 2 * k - 1) (hodd : m % 2 = 1)
      (t : ℕ) (ht : t ≤ m) : OrbitTag k
  | oddDead (m : ℕ) (hm3 : 3 ≤ m) (hmhi : m ≤ 2 * k - 3) (hodd : m % 2 = 1)
      (t : ℕ) (ht1 : 1 ≤ t) (hthi : t ≤ (2 * k + 1 - m) / 2 - 1) : OrbitTag k
  | all : OrbitTag k

def OrbitTag.toSet {k : ℕ} : OrbitTag k → Finset (Fin (2 * k + 1))
  | single q => {q}
  | evenMain r _ _ _ t _ => Iset k r t
  | evenDead r _ _ _ t _ _ => Jset k r t
  | oddMain m _ _ _ t _ => Finset.univ \ Iset k (2 * k + 1 - m) t
  | oddDead m _ _ _ t _ _ => Finset.univ \ Jset k (2 * k + 1 - m) t
  | all => Finset.univ

def OrbitTag.phi {k : ℕ} : OrbitTag k → ℕ
  | single _ => 0
  | evenMain r _ _ _ t _ => if r = 2 then (if t = 0 then 1 else t) else baseD k r + t
  | evenDead r _ _ _ _ _ _ => baseD k r
  | oddMain m _ _ _ t _ => baseD k m + t
  | oddDead m _ _ _ _ _ _ => baseD k m
  | all => baseD k (2 * k + 1)

lemma card_Iset {k r t : ℕ} (hr2 : 2 ≤ r) (hrhi : r ≤ 2 * k) (heven : r % 2 = 0)
    (ht : t ≤ 2 * k + 1 - r) : (Iset k r t).card = r := by
  unfold Iset
  split_ifs with h0 hodd
  · rw [card_ivl (by omega) (by omega)]; omega
  · rw [card_ivl (by omega) (by omega)]; omega
  · rw [card_ivl (by omega) (by omega)]; omega

lemma card_Jset {k r t : ℕ} (hr4 : 4 ≤ r) (hrhi : r ≤ 2 * k) (heven : r % 2 = 0)
    (ht1 : 1 ≤ t) (hthi : t ≤ r / 2 - 1) : (Jset k r t).card = r := by
  unfold Jset Gset
  rw [Finset.card_sdiff, Finset.inter_univ, Finset.card_univ, Fintype.card_fin]
  split_ifs with hev
  · rw [card_ivl (by omega) (by omega)]; omega
  · rw [card_ivl (by omega) (by omega)]; omega

/-- Exact cardinality of `OrbitTag.toSet`: only `OrbitTag.all` has cardinality `2k + 1`! -/
lemma orbitTag_eq_all_of_toSet_eq_univ {k : ℕ} (hk : 2 ≤ k) (tag : OrbitTag k)
    (huniv : tag.toSet = Finset.univ) : tag = OrbitTag.all := by
  have hcard : tag.toSet.card = 2 * k + 1 := by rw [huniv, Finset.card_univ, Fintype.card_fin]
  cases tag with
  | all => rfl
  | single q => simp [OrbitTag.toSet] at hcard; omega
  | evenMain r hr2 hrhi heven t ht =>
    rw [OrbitTag.toSet, card_Iset hr2 hrhi heven ht] at hcard; omega
  | evenDead r hr4 hrhi heven t ht1 hthi =>
    rw [OrbitTag.toSet, card_Jset hr4 hrhi heven ht1 hthi] at hcard; omega
  | oddMain m hm3 hmhi hodd t ht =>
    rw [OrbitTag.toSet, Finset.card_sdiff, Finset.inter_univ, Finset.card_univ,
        Fintype.card_fin, card_Iset (by omega) (by omega) (by omega) (by omega)] at hcard
    omega
  | oddDead m hm3 hmhi hodd t ht1 hthi =>
    rw [OrbitTag.toSet, Finset.card_sdiff, Finset.inter_univ, Finset.card_univ,
        Fintype.card_fin, card_Jset (by omega) (by omega) (by omega) ht1 (by omega)] at hcard
    omega

/-- Helper: tag representing `Uset k m` (`2 ≤ m ≤ 2k + 1`) with `phi = baseD k m`. -/
def tagOfU {k : ℕ} (hk : 2 ≤ k) (m : ℕ) (hm2 : 2 ≤ m) (hmhi : m ≤ 2 * k + 1) : OrbitTag k :=
  if htop : m = 2 * k + 1 then OrbitTag.all
  else if hev : m % 2 = 0 then OrbitTag.evenMain m hm2 (by omega) hev 0 (by omega)
  else OrbitTag.oddMain m (by omega) (by omega) (by omega) 0 (by omega)

lemma tagOfU_toSet {k : ℕ} (hk : 2 ≤ k) {m : ℕ} (hm2 : 2 ≤ m) (hmhi : m ≤ 2 * k + 1) :
    (tagOfU hk m hm2 hmhi).toSet = Uset k m := by
  unfold tagOfU Uset
  by_cases htop : m = 2 * k + 1
  · rw [dif_pos htop, if_pos (by omega)]; rfl
  · rw [dif_neg htop, if_neg (by omega)]
    by_cases hev : m % 2 = 0
    · rw [dif_pos hev, if_pos hev]; rfl
    · rw [dif_neg hev, if_neg hev]
      ext i; simp only [OrbitTag.toSet, Iset, Finset.mem_sdiff, Finset.mem_univ, true_and, mem_ivl,
        ↓reduceIte]
      have hi := i.isLt; omega

lemma tagOfU_phi {k : ℕ} (hk : 2 ≤ k) {m : ℕ} (hm2 : 2 ≤ m) (hmhi : m ≤ 2 * k + 1) :
    (tagOfU hk m hm2 hmhi).phi = baseD k m := by
  unfold tagOfU
  by_cases htop : m = 2 * k + 1
  · rw [dif_pos htop, htop]; rfl
  · rw [dif_neg htop]
    by_cases hev : m % 2 = 0
    · rw [dif_pos hev]
      by_cases hm2' : m = 2
      · subst hm2'; rfl
      · simp [OrbitTag.phi, hm2']
    · rw [dif_neg hev]; simp [OrbitTag.phi]

/-- **Lemma 2 (Closure and `1`-Lipschitz Potential on `U`):**
    For every `tag : OrbitTag k` and letter `c : Bool`, either `pre c tag.toSet = ∅` or
    there exists `tag' : OrbitTag k` with `pre c tag.toSet = tag'.toSet` and
    `tag'.phi ≤ tag.phi + 1`. -/
theorem lemma2_orbit_step {k : ℕ} (hk : 2 ≤ k) (tag : OrbitTag k) (c : Bool) :
    pre k hk c tag.toSet = ∅ ∨
    ∃ tag' : OrbitTag k, pre k hk c tag.toSet = tag'.toSet ∧ tag'.phi ≤ tag.phi + 1 := by
  cases tag with
  | all =>
    right
    refine ⟨OrbitTag.all, ?_, by simp [OrbitTag.phi]⟩
    ext i; simp [OrbitTag.toSet, mem_pre]
  | single q =>
    have hq := q.isLt
    cases c
    · by_cases hq0 : q.val = 0
      · right
        refine ⟨OrbitTag.evenMain 2 le_rfl (by omega) rfl 0 (by omega), ?_, by simp [OrbitTag.phi]⟩
        ext i; simp only [OrbitTag.toSet, pre, Bool.false_eq_true, ↓reduceIte, α, Finset.mem_filter,
          Finset.mem_univ, true_and, Finset.mem_singleton, Fin.ext_iff, dA, Iset, mem_ivl]
        have hi := i.isLt; split_ifs <;> dsimp <;> omega
      · by_cases hq1 : q.val = 1
        · left
          ext i; simp only [OrbitTag.toSet, pre, Bool.false_eq_true, ↓reduceIte, α,
            Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_singleton,
            Finset.notMem_empty, iff_false, Fin.ext_iff, dA]
          have hi := i.isLt; split_ifs <;> dsimp <;> omega
        · right
          refine ⟨OrbitTag.single ⟨2 * k + 2 - q.val, by omega⟩, ?_, by simp [OrbitTag.phi]⟩
          ext i; simp only [OrbitTag.toSet, pre, Bool.false_eq_true, ↓reduceIte, α,
            Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_singleton, Fin.ext_iff, dA]
          have hi := i.isLt; split_ifs <;> dsimp <;> omega
    · by_cases hq0 : q.val = 0
      · left
        ext i; simp only [OrbitTag.toSet, pre, ↓reduceIte, β, Finset.mem_filter, Finset.mem_univ,
          true_and, Finset.mem_singleton, Finset.notMem_empty, iff_false, Fin.ext_iff, dB]
        have hi := i.isLt; split_ifs <;> dsimp <;> omega
      · by_cases hq1 : q.val = 1
        · right
          refine ⟨OrbitTag.evenMain 2 le_rfl (by omega) rfl 1 (by omega), ?_, by simp [OrbitTag.phi]⟩
          change β k hk {q} = Iset k 2 1
          rw [Iset_2_1]
          ext i; simp only [β, Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_singleton,
            Fin.ext_iff, dB, mem_ivl]
          have hi := i.isLt; split_ifs <;> dsimp <;> omega
        · right
          refine ⟨OrbitTag.single ⟨2 * k - q.val, by omega⟩, ?_, by simp [OrbitTag.phi]⟩
          ext i; simp only [OrbitTag.toSet, pre, ↓reduceIte, β, Finset.mem_filter, Finset.mem_univ,
            true_and, Finset.mem_singleton, Fin.ext_iff, dB]
          have hi := i.isLt; split_ifs <;> dsimp <;> omega
  | evenMain r hr2 hrhi heven t ht =>
    right
    by_cases ht0 : t = 0
    · subst ht0
      have ⟨hβ, hα⟩ := lemma1_main_root hk hr2 hrhi heven
      cases c
      · by_cases hr4 : 4 ≤ r
        · rw [if_pos hr4] at hα
          refine ⟨OrbitTag.evenDead r hr4 hrhi heven 1 le_rfl (by omega), hα, ?_⟩
          simp [OrbitTag.phi, show r ≠ 2 by omega]
        · rw [if_neg hr4] at hα
          refine ⟨OrbitTag.evenMain r hr2 hrhi heven 0 ht, hα, by omega⟩
      · refine ⟨OrbitTag.evenMain r hr2 hrhi heven 1 (by omega), hβ, ?_⟩
        simp only [OrbitTag.phi]; split_ifs <;> omega
    · by_cases htop : t = 2 * k + 1 - r
      · subst htop
        have ⟨hβ, hα⟩ := lemma1_exit hk hr2 hrhi heven
        cases c
        · by_cases hr4 : 4 ≤ r
          · rw [if_pos hr4] at hα
            refine ⟨tagOfU hk (r - 1) (by omega) (by omega),
              hα.trans (tagOfU_toSet hk (by omega) (by omega)).symm, ?_⟩
            rw [tagOfU_phi hk (by omega) (by omega)]
            have hmono := baseD_mono (m₁ := r - 1) (m₂ := r) (by omega) (by omega) (by omega) hk
            simp only [OrbitTag.phi, show r ≠ 2 by omega, ↓reduceIte]; omega
          · rw [if_neg hr4] at hα
            refine ⟨OrbitTag.single ⟨2 * k, by omega⟩, hα, by simp [OrbitTag.phi]⟩
        · refine ⟨tagOfU hk (r + 1) (by omega) (by omega),
            hβ.trans (tagOfU_toSet hk (by omega) (by omega)).symm, ?_⟩
          rw [tagOfU_phi hk (by omega) (by omega)]
          simp only [OrbitTag.phi]
          by_cases hr_eq2 : r = 2
          · subst hr_eq2
            simp only [↓reduceIte, show 2 * k + 1 - 2 ≠ 0 by omega]
            have h3 : baseD k (2 + 1) = 2 * k := rfl
            rw [h3]; omega
          · simp only [hr_eq2, ↓reduceIte]
            rw [baseD_succ (by omega)]
            unfold deltaLen; rw [if_pos heven]; omega
      · have ⟨hodd, hev⟩ := lemma1_main_interior (t := t) hk hr2 hrhi heven (by omega) (by omega)
        by_cases htodd : t % 2 = 1
        · cases c
          · refine ⟨OrbitTag.evenMain r hr2 hrhi heven (t + 1) (by omega), (hodd htodd).2, ?_⟩
            simp only [OrbitTag.phi]; split_ifs <;> omega
          · refine ⟨OrbitTag.evenMain r hr2 hrhi heven (t - 1) (by omega), (hodd htodd).1, ?_⟩
            simp only [OrbitTag.phi]; split_ifs <;> omega
        · have htev : t % 2 = 0 := by omega
          cases c
          · refine ⟨OrbitTag.evenMain r hr2 hrhi heven (t - 1) (by omega), (hev htev).1, ?_⟩
            simp only [OrbitTag.phi]; split_ifs <;> omega
          · refine ⟨OrbitTag.evenMain r hr2 hrhi heven (t + 1) (by omega), (hev htev).2, ?_⟩
            simp only [OrbitTag.phi]; split_ifs <;> omega
  | evenDead r hr4 hrhi heven t ht1 hthi =>
    right
    have ⟨hodd, hev⟩ := lemma1_deadend hk hr4 hrhi heven ht1 hthi
    by_cases htodd : t % 2 = 1
    · cases c
      · have hα := (hodd htodd).1
        by_cases ht_eq1 : t = 1
        · subst ht_eq1
          rw [Nat.sub_self, Jset_zero (by omega) hrhi] at hα
          refine ⟨OrbitTag.evenMain r (by omega) hrhi heven 0 (by omega), hα, ?_⟩
          simp [OrbitTag.phi, show r ≠ 2 by omega]
        · refine ⟨OrbitTag.evenDead r hr4 hrhi heven (t - 1) (by omega) (by omega), hα, by simp [OrbitTag.phi]⟩
      · have hβ := (hodd htodd).2
        by_cases hlt : t < r / 2 - 1
        · rw [if_pos hlt] at hβ
          refine ⟨OrbitTag.evenDead r hr4 hrhi heven (t + 1) (by omega) (by omega), hβ, by simp [OrbitTag.phi]⟩
        · rw [if_neg hlt] at hβ
          refine ⟨OrbitTag.evenDead r hr4 hrhi heven t ht1 hthi, hβ, by simp [OrbitTag.phi]⟩
    · have htev : t % 2 = 0 := by omega
      cases c
      · have hα := (hev htev).2
        by_cases hlt : t < r / 2 - 1
        · rw [if_pos hlt] at hα
          refine ⟨OrbitTag.evenDead r hr4 hrhi heven (t + 1) (by omega) (by omega), hα, by simp [OrbitTag.phi]⟩
        · rw [if_neg hlt] at hα
          refine ⟨OrbitTag.evenDead r hr4 hrhi heven t ht1 hthi, hα, by simp [OrbitTag.phi]⟩
      · have hβ := (hev htev).1
        refine ⟨OrbitTag.evenDead r hr4 hrhi heven (t - 1) (by omega) (by omega), hβ, by simp [OrbitTag.phi]⟩
  | oddMain m hm3 hmhi hodd t ht =>
    right
    let r := 2 * k + 1 - m
    have hr2 : 2 ≤ r := by omega
    have hrhi : r ≤ 2 * k - 2 := by omega
    have hrev : r % 2 = 0 := by omega
    by_cases ht0 : t = 0
    · subst ht0
      have ⟨hβ, hα⟩ := lemma1_main_root hk hr2 (by omega) hrev
      cases c
      · simp only [OrbitTag.toSet, pre, Bool.false_eq_true, ↓reduceIte, α_sdiff_univ]
        by_cases hr4 : 4 ≤ r
        · rw [if_pos hr4] at hα
          refine ⟨OrbitTag.oddDead m hm3 (by omega) hodd 1 le_rfl (by omega), by rw [hα], by simp [OrbitTag.phi]⟩
        · rw [if_neg hr4] at hα
          refine ⟨OrbitTag.oddMain m hm3 hmhi hodd 0 ht, by rw [hα], by simp [OrbitTag.phi]⟩
      · simp only [OrbitTag.toSet, pre, ↓reduceIte, β_sdiff_univ hk]
        refine ⟨OrbitTag.oddMain m hm3 hmhi hodd 1 (by omega), by rw [hβ], by simp [OrbitTag.phi]⟩
    · by_cases htop : t = m
      · subst t
        have ⟨hβ, hα⟩ := lemma1_exit hk hr2 (by omega) hrev
        have hm_eq : 2 * k + 1 - r = m := by omega
        rw [hm_eq] at hα hβ
        cases c
        · simp only [OrbitTag.toSet, pre, Bool.false_eq_true, ↓reduceIte, α_sdiff_univ]
          change ∃ tag' : OrbitTag k, Finset.univ \ α k (Iset k r m) = tag'.toSet ∧ _
          rw [hα]
          have hEq : Finset.univ \ (if 4 ≤ r then Uset k (r - 1) else {⟨2 * k, by omega⟩}) =
              Uset k (m + 1) := by
            ext i
            split_ifs with hr4
            · simp only [Uset, Finset.mem_sdiff, Finset.mem_univ, true_and,
                show ¬ (r - 1 ≥ 2 * k + 1) by omega, show (r - 1) % 2 ≠ 0 by omega,
                show ¬ (m + 1 ≥ 2 * k + 1) by omega, show (m + 1) % 2 = 0 by omega,
                ↓reduceIte, mem_ivl]
              have hi := i.isLt; omega
            · simp only [Uset, Finset.mem_sdiff, Finset.mem_univ, true_and, Finset.mem_singleton,
                Fin.ext_iff, show ¬ (m + 1 ≥ 2 * k + 1) by omega, show (m + 1) % 2 = 0 by omega,
                ↓reduceIte, mem_ivl]
              have hi := i.isLt; dsimp; omega
          refine ⟨tagOfU hk (m + 1) (by omega) (by omega),
            hEq.trans (tagOfU_toSet hk (by omega) (by omega)).symm, ?_⟩
          rw [tagOfU_phi hk (by omega) (by omega), baseD_succ hm3]
          simp only [OrbitTag.phi, deltaLen, show m % 2 ≠ 0 by omega, ↓reduceIte]; omega
        · simp only [OrbitTag.toSet, pre, ↓reduceIte, β_sdiff_univ hk]
          change ∃ tag' : OrbitTag k, Finset.univ \ β k hk (Iset k r m) = tag'.toSet ∧ _
          rw [hβ]
          have hEq : Finset.univ \ Uset k (r + 1) = Uset k (m - 1) := by
            ext i
            simp only [Uset, Finset.mem_sdiff, Finset.mem_univ, true_and,
              show ¬ (r + 1 ≥ 2 * k + 1) by omega, show (r + 1) % 2 ≠ 0 by omega,
              show ¬ (m - 1 ≥ 2 * k + 1) by omega, show (m - 1) % 2 = 0 by omega,
              ↓reduceIte, mem_ivl]
            have hi := i.isLt; omega
          refine ⟨tagOfU hk (m - 1) (by omega) (by omega),
            hEq.trans (tagOfU_toSet hk (by omega) (by omega)).symm, ?_⟩
          rw [tagOfU_phi hk (by omega) (by omega)]
          have hmono := baseD_mono (m₁ := m - 1) (m₂ := m) (by omega) (by omega) (by omega) hk
          simp only [OrbitTag.phi]; omega
      · have ⟨hodd_t, hev_t⟩ := lemma1_main_interior (r := r) (t := t) hk hr2 (by omega) hrev (by omega) (by omega)
        by_cases htodd : t % 2 = 1
        · cases c
          · simp only [OrbitTag.toSet, pre, Bool.false_eq_true, ↓reduceIte, α_sdiff_univ]
            refine ⟨OrbitTag.oddMain m hm3 hmhi hodd (t + 1) (by omega), by rw [(hodd_t htodd).2],
              by simp [OrbitTag.phi]; omega⟩
          · simp only [OrbitTag.toSet, pre, ↓reduceIte, β_sdiff_univ hk]
            refine ⟨OrbitTag.oddMain m hm3 hmhi hodd (t - 1) (by omega), by rw [(hodd_t htodd).1],
              by simp [OrbitTag.phi]; omega⟩
        · have htev : t % 2 = 0 := by omega
          cases c
          · simp only [OrbitTag.toSet, pre, Bool.false_eq_true, ↓reduceIte, α_sdiff_univ]
            refine ⟨OrbitTag.oddMain m hm3 hmhi hodd (t - 1) (by omega), by rw [(hev_t htev).1],
              by simp [OrbitTag.phi]; omega⟩
          · simp only [OrbitTag.toSet, pre, ↓reduceIte, β_sdiff_univ hk]
            refine ⟨OrbitTag.oddMain m hm3 hmhi hodd (t + 1) (by omega), by rw [(hev_t htev).2],
              by simp [OrbitTag.phi]; omega⟩
  | oddDead m hm3 hmhi hodd t ht1 hthi =>
    right
    let r := 2 * k + 1 - m
    have hr4 : 4 ≤ r := by omega
    have hrev : r % 2 = 0 := by omega
    have ⟨hodd_t, hev_t⟩ := lemma1_deadend hk hr4 (by omega) hrev ht1 hthi
    by_cases htodd : t % 2 = 1
    · cases c
      · simp only [OrbitTag.toSet, pre, Bool.false_eq_true, ↓reduceIte, α_sdiff_univ]
        have hα := (hodd_t htodd).1
        by_cases ht_eq1 : t = 1
        · subst ht_eq1
          rw [Nat.sub_self, Jset_zero (by omega) (by omega)] at hα
          refine ⟨OrbitTag.oddMain m hm3 (by omega) hodd 0 (by omega), by rw [hα], by simp [OrbitTag.phi]⟩
        · refine ⟨OrbitTag.oddDead m hm3 hmhi hodd (t - 1) (by omega) (by omega), by rw [hα],
            by simp [OrbitTag.phi]⟩
      · simp only [OrbitTag.toSet, pre, ↓reduceIte, β_sdiff_univ hk]
        have hβ := (hodd_t htodd).2
        by_cases hlt : t < r / 2 - 1
        · rw [if_pos hlt] at hβ
          refine ⟨OrbitTag.oddDead m hm3 hmhi hodd (t + 1) (by omega) (by omega), by rw [hβ],
            by simp [OrbitTag.phi]⟩
        · rw [if_neg hlt] at hβ
          refine ⟨OrbitTag.oddDead m hm3 hmhi hodd t ht1 hthi, by rw [hβ], by simp [OrbitTag.phi]⟩
    · have htev : t % 2 = 0 := by omega
      cases c
      · simp only [OrbitTag.toSet, pre, Bool.false_eq_true, ↓reduceIte, α_sdiff_univ]
        have hα := (hev_t htev).2
        by_cases hlt : t < r / 2 - 1
        · rw [if_pos hlt] at hα
          refine ⟨OrbitTag.oddDead m hm3 hmhi hodd (t + 1) (by omega) (by omega), by rw [hα],
            by simp [OrbitTag.phi]⟩
        · rw [if_neg hlt] at hα
          refine ⟨OrbitTag.oddDead m hm3 hmhi hodd t ht1 hthi, by rw [hα], by simp [OrbitTag.phi]⟩
      · simp only [OrbitTag.toSet, pre, ↓reduceIte, β_sdiff_univ hk]
        have hβ := (hev_t htev).1
        refine ⟨OrbitTag.oddDead m hm3 hmhi hodd (t - 1) (by omega) (by omega), by rw [hβ],
          by simp [OrbitTag.phi]⟩

/-- **Exact Lower Bound (`PROOF.md` §3):** Every synchronizing word `w` of `M_{2k+1}` has
    length `≥ 2k^2 + 2k - 2 = ((2k+1)^2 - 5) / 2`. -/
theorem reset_word_length_ge {k : ℕ} (hk : 2 ≤ k) (w : List Bool) (q : Fin (2 * k + 1))
    (hreset : ∀ p : Fin (2 * k + 1), evalWord k hk p w = q) :
    2 * k ^ 2 + 2 * k - 2 ≤ w.length := by
  have hpre_univ : preList k hk w.reverse {q} = Finset.univ := by
    ext i
    simp only [Finset.mem_univ, iff_true, mem_preList_reverse, Finset.mem_singleton]
    exact hreset i
  suffices htrack : ∀ (vs : List Bool) (tag : OrbitTag k),
      (preList k hk vs tag.toSet).Nonempty →
      ∃ tag' : OrbitTag k, preList k hk vs tag.toSet = tag'.toSet ∧
        tag'.phi ≤ tag.phi + vs.length by
    have hne : (preList k hk w.reverse (OrbitTag.single q).toSet).Nonempty := by
      change (preList k hk w.reverse {q}).Nonempty
      rw [hpre_univ]; exact ⟨⟨0, by omega⟩, Finset.mem_univ _⟩
    rcases htrack w.reverse (OrbitTag.single q) hne with ⟨tagEnd, hEq, hphi⟩
    have huniv : tagEnd.toSet = Finset.univ := hEq.symm.trans hpre_univ
    have hall : tagEnd = OrbitTag.all := orbitTag_eq_all_of_toSet_eq_univ hk tagEnd huniv
    rw [hall] at hphi
    simp only [OrbitTag.phi, List.length_reverse, zero_add] at hphi
    rw [baseD_top hk] at hphi
    exact hphi
  intro vs
  induction vs with
  | nil =>
    intro tag _; exact ⟨tag, rfl, by simp⟩
  | cons c rest ih =>
    intro tag hne
    simp only [preList, List.foldl_cons] at hne ⊢
    rcases lemma2_orbit_step hk tag c with hemp | ⟨tag1, hEq1, hphi1⟩
    · exfalso
      rw [hemp] at hne
      have hempty_pre : ∀ (l : List Bool), preList k hk l ∅ = ∅ := by
        intro l; induction l with
        | nil => rfl
        | cons x xs ihx =>
          simp only [preList, List.foldl_cons]
          have h0 : pre k hk x ∅ = ∅ := by ext i; simp [mem_pre]
          rw [h0]; exact ihx
      change (preList k hk rest ∅).Nonempty at hne
      rw [hempty_pre rest] at hne
      exact Finset.not_nonempty_empty hne
    · rw [hEq1] at hne ⊢
      rcases ih tag1 hne with ⟨tag2, hEq2, hphi2⟩
      exact ⟨tag2, hEq2, by simp only [List.length_cons]; omega⟩

/-! ## Section 4: Explicit Reset Word `w_k` & Exact Upper Bound -/

/-- Backward operator block `(βα)^t = [true, false, ..., true, false]` (`2t` letters). -/
def baPow (t : ℕ) : List Bool :=
  (List.replicate t [true, false]).flatten

/-- Backward operator word `V_k = ((βα)^{k-1} ββ) ((βα)^k ββ)^{k-1}`. -/
def backWord (k : ℕ) : List Bool :=
  (baPow (k - 1) ++ [true, true]) ++
  (List.replicate (k - 1) (baPow k ++ [true, true])).flatten

/-- Forward synchronizing word `w_k = V_k^R = (bb(ab)^k)^{k - 1} bb(ab)^{k - 1}`. -/
def resetWord (k : ℕ) : List Bool :=
  (backWord k).reverse

lemma baPow_length (t : ℕ) : (baPow t).length = 2 * t := by
  induction t with
  | zero => rfl
  | succ t _ => simp [baPow, List.replicate_succ]; omega

lemma resetWord_length {k : ℕ} (hk : 2 ≤ k) :
    (resetWord k).length = 2 * k ^ 2 + 2 * k - 2 := by
  have hflat : ∀ (m : ℕ) (l : List Bool), (List.replicate m l).flatten.length = m * l.length := by
    intro m l; induction m with
    | zero => simp
    | succ m ih => simp [List.replicate_succ, ih, Nat.succ_mul, add_comm]
  unfold resetWord backWord
  rw [List.length_reverse, List.length_append, List.length_append, hflat, List.length_append,
      baPow_length, baPow_length]
  simp only [List.length_cons, List.length_nil]
  have hk1 : 1 ≤ k := by omega
  zify [hk1, show 2 ≤ 2 * k ^ 2 + 2 * k by nlinarith]
  ring

/-- Tracing `(βα)^s` along the main arm of `P_r` from `I_0` to `I_{2s}` (for `2s ≤ 2k - r`). -/
lemma trace_baPow_even {k r s : ℕ} (hk : 2 ≤ k) (hr2 : 2 ≤ r) (hrhi : r ≤ 2 * k) (heven : r % 2 = 0)
    (hs : 2 * s ≤ 2 * k - r) :
    preList k hk (baPow s) (Iset k r 0) = Iset k r (2 * s) := by
  induction s with
  | zero => rfl
  | succ s ih =>
    have hrep : baPow (s + 1) = baPow s ++ [true, false] := by
      simp [baPow, List.replicate_succ']
    rw [hrep, preList_append, ih (by omega)]
    simp only [preList, List.foldl_cons, List.foldl_nil, pre, ↓reduceIte, Bool.false_eq_true]
    by_cases hs0 : s = 0
    · subst hs0
      rw [(lemma1_main_root hk hr2 hrhi heven).1]
      exact ((lemma1_main_interior (t := 1) hk hr2 hrhi heven le_rfl (by omega)).1 rfl).2
    · have h1 := ((lemma1_main_interior (t := 2 * s) hk hr2 hrhi heven (by omega) (by omega)).2 (by omega)).2
      have h2 := ((lemma1_main_interior (t := 2 * s + 1) hk hr2 hrhi heven (by omega) (by omega)).1 (by omega)).2
      rw [h1, h2]; congr 1

/-- Tracing `v_2 = (βα)^{k - 1} ββ` from `{1}` to `U_3`. -/
lemma stage_v2 {k : ℕ} (hk : 2 ≤ k) :
    preList k hk (baPow (k - 1) ++ [true, true]) {⟨1, by omega⟩} = Uset k 3 := by
  have hshift : ∀ t : ℕ, baPow t ++ [true] = true :: (List.replicate t [false, true]).flatten := by
    intro t
    induction t with
    | zero => rfl
    | succ t ih =>
      simp only [baPow, List.replicate_succ, List.flatten_cons, List.cons_append, List.nil_append]
      congr 1
      simpa [baPow] using ih
  have hword : baPow (k - 1) ++ [true, true] =
      [true] ++ (List.replicate (k - 1) [false, true]).flatten ++ [true] := by
    rw [show [true, true] = [true] ++ [true] by rfl, ← List.append_assoc, hshift (k - 1)]
    rfl
  rw [hword, preList_append, preList_append]
  have hstep1 : preList k hk [true] {⟨1, by omega⟩} = Iset k 2 1 := by
    rw [Iset_2_1]
    ext i; simp only [preList, List.foldl_cons, List.foldl_nil, pre, ↓reduceIte, β,
      Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_singleton, Fin.ext_iff, dB, mem_ivl]
    have hi := i.isLt; split_ifs <;> dsimp <;> omega
  rw [hstep1]
  have hloop : ∀ s : ℕ, s ≤ k - 1 →
      preList k hk (List.replicate s [false, true]).flatten (Iset k 2 1) = Iset k 2 (2 * s + 1) := by
    intro s hs
    induction s with
    | zero => rfl
    | succ s ih =>
      rw [List.replicate_succ', List.flatten_append, List.flatten_singleton, preList_append,
          ih (by omega)]
      simp only [preList, List.foldl_cons, List.foldl_nil, pre, Bool.false_eq_true, ↓reduceIte]
      have h1 := ((lemma1_main_interior (t := 2 * s + 1) hk le_rfl (by omega) rfl (by omega) (by omega)).1 (by omega)).2
      have h2 := ((lemma1_main_interior (t := 2 * s + 2) hk le_rfl (by omega) rfl (by omega) (by omega)).2 (by omega)).2
      rw [h1, h2]
      congr 1
  rw [hloop (k - 1) le_rfl, show 2 * (k - 1) + 1 = 2 * k + 1 - 2 by omega]
  exact (lemma1_exit hk le_rfl (by omega) rfl).1

/-- Tracing one full pair-stage `(βα)^k ββ` from `U_{2j - 1}` to `U_{2j + 1}` (`2 ≤ j ≤ k`). -/
lemma stage_pair {k j : ℕ} (hk : 2 ≤ k) (hj2 : 2 ≤ j) (hjk : j ≤ k) :
    preList k hk (baPow k ++ [true, true]) (Uset k (2 * j - 1)) = Uset k (2 * j + 1) := by
  have hsplit : baPow k ++ [true, true] =
      (baPow (j - 1) ++ [true, false]) ++ (baPow (k - j) ++ [true, true]) := by
    have hba : baPow k = baPow (j - 1) ++ [true, false] ++ baPow (k - j) := by
      have h1 : baPow (j - 1) ++ [true, false] = baPow j := by
        unfold baPow
        conv_rhs => rw [show j = (j - 1) + 1 by omega]
        rw [List.replicate_succ', List.flatten_append, List.flatten_singleton]
      rw [h1]
      unfold baPow
      rw [← List.flatten_append, ← List.replicate_add, show j + (k - j) = k by omega]
    rw [hba]; simp [List.append_assoc]
  rw [hsplit, preList_append]
  have hodd_stage : preList k hk (baPow (j - 1) ++ [true, false]) (Uset k (2 * j - 1)) = Uset k (2 * j) := by
    let r := 2 * k + 2 - 2 * j
    have hU : Uset k (2 * j - 1) = Finset.univ \ Iset k r 0 := by
      ext i; simp only [Uset, Iset, Finset.mem_sdiff, Finset.mem_univ, true_and, mem_ivl,
        show ¬ (2 * j - 1 ≥ 2 * k + 1) by omega, show (2 * j - 1) % 2 ≠ 0 by omega, ↓reduceIte]
      have hi := i.isLt; omega
    have hpre_compl : ∀ (l : List Bool) (S : Finset (Fin (2 * k + 1))),
        preList k hk l (Finset.univ \ S) = Finset.univ \ preList k hk l S := by
      intro l
      induction l with
      | nil => intro S; rfl
      | cons c rest ih =>
        intro S; simp only [preList, List.foldl_cons, pre_sdiff_univ]; exact ih _
    rw [hU, hpre_compl, preList_append, trace_baPow_even hk (by omega) (by omega) (by omega) (by omega)]
    simp only [preList, List.foldl_cons, List.foldl_nil, pre, ↓reduceIte, Bool.false_eq_true]
    have hβ : β k hk (Iset k r (2 * (j - 1))) = Iset k r (2 * k + 1 - r) := by
      have hstep := ((lemma1_main_interior (r := r) (t := 2 * (j - 1)) hk (by omega) (by omega) (by omega) (by omega) (by omega)).2 (by omega)).2
      rw [hstep]; congr 1; omega
    rw [hβ, (lemma1_exit hk (by omega) (by omega) (by omega)).2]
    ext i
    split_ifs with hr4
    · simp only [Uset, Finset.mem_sdiff, Finset.mem_univ, true_and, mem_ivl,
        show ¬ (r - 1 ≥ 2 * k + 1) by omega, show (r - 1) % 2 ≠ 0 by omega,
        show ¬ (2 * j ≥ 2 * k + 1) by omega, show (2 * j) % 2 = 0 by omega, ↓reduceIte]
      have hi := i.isLt; omega
    · simp only [Uset, Finset.mem_sdiff, Finset.mem_univ, true_and, Finset.mem_singleton,
        Fin.ext_iff, mem_ivl, show ¬ (2 * j ≥ 2 * k + 1) by omega, show (2 * j) % 2 = 0 by omega,
        ↓reduceIte]
      have hi := i.isLt; omega
  rw [hodd_stage]
  have hU_ev : Uset k (2 * j) = Iset k (2 * j) 0 := by
    unfold Uset Iset; rw [if_neg (by omega), if_pos (by omega), if_pos rfl]
  rw [hU_ev, preList_append, trace_baPow_even hk (by omega) (by omega) (by omega) (by omega)]
  simp only [preList, List.foldl_cons, List.foldl_nil, pre, ↓reduceIte]
  have hβ1 : β k hk (Iset k (2 * j) (2 * (k - j))) = Iset k (2 * j) (2 * k + 1 - 2 * j) := by
    by_cases htop : j = k
    · subst htop
      rw [Nat.sub_self, mul_zero, (lemma1_main_root hk (by omega) le_rfl (by omega)).1]
      congr 1; omega
    · have hstep := ((lemma1_main_interior (r := 2 * j) (t := 2 * (k - j)) hk (by omega) (by omega) (by omega) (by omega) (by omega)).2 (by omega)).2
      rw [hstep]; congr 1; omega
  rw [hβ1]
  exact (lemma1_exit hk (by omega) (by omega) (by omega)).1

/-- **Exact Upper Bound (`PROOF.md` §4):** `resetWord k` resets every state to `1`. -/
theorem resetWord_resets {k : ℕ} (hk : 2 ≤ k) (p : Fin (2 * k + 1)) :
    evalWord k hk p (resetWord k) = ⟨1, by omega⟩ := by
  suffices hback : preList k hk (backWord k) {⟨1, by omega⟩} = Finset.univ by
    have hmem : p ∈ preList k hk (resetWord k).reverse {⟨1, by omega⟩} := by
      unfold resetWord; rw [List.reverse_reverse, hback]; exact Finset.mem_univ p
    exact Finset.mem_singleton.mp ((mem_preList_reverse hk (resetWord k) {⟨1, by omega⟩} p).mp hmem)
  unfold backWord
  rw [preList_append, stage_v2 hk]
  have hiter : ∀ s : ℕ, s ≤ k - 1 →
      preList k hk (List.replicate s (baPow k ++ [true, true])).flatten (Uset k 3) =
      Uset k (2 * s + 3) := by
    intro s hs
    induction s with
    | zero => rfl
    | succ s ih =>
      rw [List.replicate_succ', List.flatten_append, List.flatten_singleton, preList_append,
          ih (by omega)]
      change preList k hk (baPow k ++ [true, true]) (Uset k (2 * (s + 2) - 1)) = Uset k (2 * (s + 2) + 1)
      exact stage_pair hk (by omega) (by omega)
  rw [hiter (k - 1) le_rfl, show 2 * (k - 1) + 3 = 2 * k + 1 by omega]
  unfold Uset; simp

/-- **Main Theorem (`arXiv:2508.15655v4` Item A6 / `arXiv:1604.02879v2` §1):**
    For every odd `n = 2k + 1 ≥ 5`, `M_n` is a strongly connected binary Eulerian synchronizing
    automaton whose exact reset threshold is `2k^2 + 2k - 2 = (n^2 - 5) / 2`. -/
theorem theorem_volkov_binary_eulerian_exact {k : ℕ} (hk : 2 ≤ k) :
    (∀ q : Fin (2 * k + 1),
      (Finset.univ.filter (fun i => dA k i = q)).card +
      (Finset.univ.filter (fun i => dB k hk i = q)).card = 2) ∧
    (∀ p q : Fin (2 * k + 1), ∃ w : List Bool, evalWord k hk p w = q) ∧
    ((resetWord k).length = 2 * k ^ 2 + 2 * k - 2 ∧
     2 * (resetWord k).length = (2 * k + 1) ^ 2 - 5 ∧
     ∀ p : Fin (2 * k + 1), evalWord k hk p (resetWord k) = ⟨1, by omega⟩) ∧
    (∀ (w : List Bool) (q : Fin (2 * k + 1)),
      (∀ p : Fin (2 * k + 1), evalWord k hk p w = q) →
      2 * k ^ 2 + 2 * k - 2 ≤ w.length) := by
  refine ⟨eulerian_indegree_two hk, strongly_connected hk,
    ⟨resetWord_length hk, ?_, resetWord_resets hk⟩,
    fun w q h => reset_word_length_ge hk w q h⟩
  rw [resetWord_length hk]
  zify [hk, show 2 ≤ 2 * k ^ 2 + 2 * k by nlinarith, show 5 ≤ (2 * k + 1) ^ 2 by nlinarith]
  ring

end OpenMath.Volkov250815655BinaryEulerianLb
