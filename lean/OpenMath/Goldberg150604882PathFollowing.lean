import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic

/-!
# Counterexample to Goldberg (2015) Conjectures A & B: Lex-Scan Path-Following in `FP^NP`

Formalization of `targets/goldberg-1506.04882-path-following-pspace/COUNTEREXAMPLE.md`,
refuting (under the standard complexity assumption `PSPACE ⊈ P^NP`, i.e., `PSPACE ≠ Δ₂^p`)
Conjectures A and B (and the main-paper conjecture in Abstract L124–127 and Section 3 L926–930)
of Paul W. Goldberg, *"The Complexity of the Path-following Solutions of Two-dimensional
Sperner/Brouwer Functions"*, `arXiv:1506.04882v1` (2015).

## Primary-Source Definitions & Main Theorems

1. **`EoL` (`EoLInstance`, Goldberg `def:eotl`, `paper.tex` L167–177):**
   Circuits `P, S : Fin (2^n) → Fin (2^n)` defining directed graph `G(P, S)` with arc `(u, v)` iff
   `v ≠ 0 ∧ S u = v ∧ P v = u`. Proves exact degree equivalence (`Claim 1`: `hasIn_iff_exists_arc`,
   `hasOut_iff_exists_arc`, `isSol_iff_def_eotl`) and PPAD totality (`exists_sol_of_valid0`).
2. **Path-Following Semantics (`EoLInstance.follow`, `IsPathSink`, Goldberg `def:pfa`):**
   Follows the unique directed path from `0` until reaching a sink `x*` (`hasIn x* ∧ ¬hasOut x*`).
3. **Theorem 1 (`EoL` / Conjecture B, `lexScanEoL`, `gMap`):**
   For every `n ≥ 1` and valid `EoL` instance `I = (P, S)` on `Fin (2^n)`, constructs an
   `(n + 2)`-bit `EoL` instance `f(I) = (P', S')` and instance-independent map `g(t, b, v) = v`
   such that:
   - `f(I)` is valid (`valid0`, with `P'(0) = 0 ≠ S'(0)` and `P'(S'(0)) = 0`),
   - the solution set of `f(I)` is exactly `{(0,0,v), (0,1,v), (1,0,v) : I.isSol v}`, so `g` maps
     every solution of `f(I)` to a solution of `I`,
   - zero spurious dangling pointers are introduced at non-solutions on Phases `t = 0` and `(1, 1)`,
   - the unique path from `0` terminates at `x* = (0, 0, v*)` in exactly `2 * v*` steps and outputs
     `g(x*) = v*`, where `v*` is the **lexicographically smallest solution** of `I`,
   - exact `n`-query binary-search `NP`-oracle algorithm (`binarySearch_correct`) computes `v*`
     (and hence both `x*` and `g(x*)`) in `FP^NP`.
4. **Theorem 2 (All `X ∈ PPAD` / Conjecture A, `shortlexEncode`, `ppadLexScanEoL`):**
   Proves bijectivity and order-preservation of the shortlex encoding `e(s) = 2^{|s|} + val(s)` on
   `{0,1}^{≤ m} → {1, …, 2^{m+1} - 1}`, constructs the `(k + 2)`-bit lex-scan reduction `(f_X, g_X)`
   for any total `PPAD` problem `X` with `k ≥ max(m + 2, n₀)`, proves soundness and exact path-sink
   identification `x* = (0, 0, e(s*))` (in `2 * e(s*)` steps) with `g_X(x*) = s*` the
   shortlex-smallest solution of `X`, computable in `m + 1` adaptive `NP`-oracle queries.
-/

namespace OpenMath.Goldberg150604882PathFollowing

/-! ## Section 1: End-of-Line (`def:eotl`), Claim 1, Totality, and Path-Following (`def:pfa`) -/

/-- An `n`-bit End-of-Line (`EoL`) instance `I = (P, S)` on `{0, 1}^n ≅ Fin (2^n)`
    (Goldberg `def:eotl`, `paper.tex` L167–177). -/
structure EoLInstance (n : ℕ) where
  P : Fin (2 ^ n) → Fin (2 ^ n)
  S : Fin (2 ^ n) → Fin (2 ^ n)

namespace EoLInstance

/-- The distinguished all-zeroes vertex `0 ∈ Fin (2^n)`. -/
def zero (n : ℕ) : Fin (2 ^ n) := ⟨0, Nat.two_pow_pos n⟩

@[simp] lemma zero_val (n : ℕ) : (zero n).val = 0 := rfl

/-- Directed arc `(u, v)` in `G(P, S)` per `def:eotl`: `S(u) = v`, `P(v) = u`, and `v ≠ 0`
    ("the all-zeroes bit string 0 is deemed to have no incoming edge"). -/
def HasArc {n : ℕ} (I : EoLInstance n) (u v : Fin (2 ^ n)) : Prop :=
  v.val ≠ 0 ∧ I.S u = v ∧ I.P v = u

/-- Standard source promise on `0`: `0` has an outgoing arc in `G(P, S)`. -/
def valid0 {n : ℕ} (I : EoLInstance n) : Prop :=
  (I.S (zero n)).val ≠ 0 ∧ I.P (I.S (zero n)) = zero n

/-- Local incoming-arc predicate `hasIn(v)`. -/
def hasIn {n : ℕ} (I : EoLInstance n) (v : Fin (2 ^ n)) : Prop :=
  v.val ≠ 0 ∧ I.S (I.P v) = v

/-- Local outgoing-arc predicate `hasOut(v)`. -/
def hasOut {n : ℕ} (I : EoLInstance n) (v : Fin (2 ^ n)) : Prop :=
  (I.S v).val ≠ 0 ∧ I.P (I.S v) = v

/-- Local solution predicate `isSol(v)`: `v ≠ 0` and `hasIn(v) ⊕ hasOut(v)`. -/
def isSol {n : ℕ} (I : EoLInstance n) (v : Fin (2 ^ n)) : Prop :=
  v.val ≠ 0 ∧ (I.hasIn v ↔ ¬ I.hasOut v)

instance instDecidableHasIn {n : ℕ} (I : EoLInstance n) (v : Fin (2 ^ n)) :
    Decidable (I.hasIn v) := by
  unfold hasIn; infer_instance

instance instDecidableHasOut {n : ℕ} (I : EoLInstance n) (v : Fin (2 ^ n)) :
    Decidable (I.hasOut v) := by
  unfold hasOut; infer_instance

instance instDecidableIsSol {n : ℕ} (I : EoLInstance n) (v : Fin (2 ^ n)) :
    Decidable (I.isSol v) := by
  unfold isSol; infer_instance

/-- **Claim 1(a):** `hasIn(v)` holds iff `v` has an incoming arc in `G(P, S)`. -/
lemma hasIn_iff_exists_arc {n : ℕ} (I : EoLInstance n) (v : Fin (2 ^ n)) :
    I.hasIn v ↔ ∃ u, I.HasArc u v := by
  constructor
  · rintro ⟨hv0, hSP⟩
    exact ⟨I.P v, hv0, hSP, rfl⟩
  · rintro ⟨u, hv0, hSu, hPv⟩
    exact ⟨hv0, by rw [hPv, hSu]⟩

/-- **Claim 1(b):** `hasOut(v)` holds iff `v` has an outgoing arc in `G(P, S)`. -/
lemma hasOut_iff_exists_arc {n : ℕ} (I : EoLInstance n) (v : Fin (2 ^ n)) :
    I.hasOut v ↔ ∃ w, I.HasArc v w := by
  constructor
  · rintro ⟨hS0, hPS⟩
    exact ⟨I.S v, hS0, rfl, hPS⟩
  · rintro ⟨w, hw0, hSv, hPw⟩
    exact ⟨by rwa [hSv], by rw [hSv, hPw]⟩

/-- Every vertex has in-degree at most 1. -/
lemma hasArc_left_unique {n : ℕ} (I : EoLInstance n) {u₁ u₂ v : Fin (2 ^ n)}
    (h₁ : I.HasArc u₁ v) (h₂ : I.HasArc u₂ v) : u₁ = u₂ := by
  rw [← h₁.2.2, h₂.2.2]

/-- Every vertex has out-degree at most 1. -/
lemma hasArc_right_unique {n : ℕ} (I : EoLInstance n) {u v₁ v₂ : Fin (2 ^ n)}
    (h₁ : I.HasArc u v₁) (h₂ : I.HasArc u v₂) : v₁ = v₂ := by
  rw [← h₁.2.1, h₂.2.1]

/-- **Claim 1(c):** `isSol(v)` holds iff `v ≠ 0` is a source (in=0, out=1) or a sink (in=1, out=0)
    in `G(P, S)`, matching Goldberg `def:eotl` verbatim. -/
theorem isSol_iff_def_eotl {n : ℕ} (I : EoLInstance n) (v : Fin (2 ^ n)) :
    I.isSol v ↔
      v.val ≠ 0 ∧
      (((∃ u, I.HasArc u v) ∧ ¬ ∃ w, I.HasArc v w) ∨
       ((¬ ∃ u, I.HasArc u v) ∧ ∃ w, I.HasArc v w)) := by
  unfold isSol
  rw [hasIn_iff_exists_arc, hasOut_iff_exists_arc]
  tauto

/-- **PPAD Totality / Handshaking Lemma:**
    Every `EoL` instance satisfying `valid0` has at least one solution `v ∈ Fin (2^n)`. -/
theorem exists_sol_of_valid0 {n : ℕ} (I : EoLInstance n) (hv0 : I.valid0) :
    ∃ v : Fin (2 ^ n), I.isSol v := by
  by_contra hnone
  push Not at hnone
  let outSet : Finset (Fin (2 ^ n)) := Finset.univ.filter (fun v => I.hasOut v)
  let inSet : Finset (Fin (2 ^ n)) := Finset.univ.filter (fun w => I.hasIn w)
  have hcard_eq : outSet.card = inSet.card := by
    apply Finset.card_bij (fun v _ => I.S v)
    · intro v hv
      have hout : I.hasOut v := (Finset.mem_filter.mp hv).2
      exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, hout.1, by rw [hout.2]⟩
    · intro v₁ hv₁ v₂ hv₂ hEq
      have ho₁ : I.hasOut v₁ := (Finset.mem_filter.mp hv₁).2
      have ho₂ : I.hasOut v₂ := (Finset.mem_filter.mp hv₂).2
      rw [← ho₁.2, hEq, ho₂.2]
    · intro w hw
      have hin : I.hasIn w := (Finset.mem_filter.mp hw).2
      exact ⟨I.P w, Finset.mem_filter.mpr ⟨Finset.mem_univ _, by rw [hin.2]; exact hin.1,
        by rw [hin.2]⟩, hin.2⟩
  have h0_out : zero n ∈ outSet := Finset.mem_filter.mpr ⟨Finset.mem_univ _, hv0⟩
  have hEq_erase : outSet.erase (zero n) = inSet := by
    ext v
    simp only [outSet, inSet, Finset.mem_erase, Finset.mem_filter, Finset.mem_univ, true_and]
    by_cases hv : v.val = 0
    · have hvz : v = zero n := Fin.ext hv
      subst hvz
      simp [hasIn]
    · have hvz : v ≠ zero n := fun h => hv (congrArg Fin.val h)
      have hno := hnone v
      unfold isSol at hno
      have hiff : I.hasIn v ↔ I.hasOut v := by tauto
      simp [hvz, hiff]
  have h1 : outSet.card = inSet.card + 1 := by
    rw [← hEq_erase, Finset.card_erase_add_one h0_out]
  omega

/-- Single step along the unique outgoing arc from `u` (stuttering once at a sink). -/
def step {n : ℕ} (I : EoLInstance n) (u : Fin (2 ^ n)) : Fin (2 ^ n) :=
  if I.hasOut u then I.S u else u

/-- Vertex reached after `k` steps of following the path starting at `0` (`def:pfa`). -/
def follow {n : ℕ} (I : EoLInstance n) (k : ℕ) : Fin (2 ^ n) :=
  I.step^[k] (zero n)

lemma step_of_hasArc {n : ℕ} (I : EoLInstance n) {u v : Fin (2 ^ n)} (h : I.HasArc u v) :
    I.step u = v := by
  have hout : I.hasOut u := (I.hasOut_iff_exists_arc u).mpr ⟨v, h⟩
  simp [step, hout, h.2.1]

lemma step_of_not_hasOut {n : ℕ} (I : EoLInstance n) {u : Fin (2 ^ n)} (h : ¬ I.hasOut u) :
    I.step u = u := by
  simp [step, h]

lemma follow_zero {n : ℕ} (I : EoLInstance n) : I.follow 0 = zero n := rfl

lemma follow_succ {n : ℕ} (I : EoLInstance n) (k : ℕ) :
    I.follow (k + 1) = I.step (I.follow k) := by
  simp [follow, Function.iterate_succ_apply']

/-- Once `follow` reaches a sink (`¬hasOut x`), it remains at `x` for all later steps. -/
lemma follow_eq_of_ge_sink {n : ℕ} (I : EoLInstance n) {k m : ℕ} {x : Fin (2 ^ n)}
    (hk : I.follow k = x) (hsink : ¬ I.hasOut x) (hkm : k ≤ m) :
    I.follow m = x := by
  obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le hkm
  induction d with
  | zero => simpa using hk
  | succ d ih =>
    rw [← Nat.add_assoc, follow_succ, ih (by omega), step_of_not_hasOut I hsink]

/-- `x` is the unique sink reached by following the path starting at `0` (`def:pfa`). -/
def IsPathSink {n : ℕ} (I : EoLInstance n) (x : Fin (2 ^ n)) : Prop :=
  (∃ k, I.follow k = x) ∧ I.hasIn x ∧ ¬ I.hasOut x

/-- The path-following sink from `0` is unique. -/
theorem isPathSink_unique {n : ℕ} (I : EoLInstance n) {x y : Fin (2 ^ n)}
    (hx : I.IsPathSink x) (hy : I.IsPathSink y) : x = y := by
  rcases hx with ⟨⟨kx, hkx⟩, _, hsx⟩
  rcases hy with ⟨⟨ky, hky⟩, _, hsy⟩
  rcases le_total kx ky with hle | hle
  · rw [← hky, follow_eq_of_ge_sink I hkx hsx hle]
  · rw [← hkx, follow_eq_of_ge_sink I hky hsy hle]

end EoLInstance

/-! ## Section 2: Bit-Packing `{0, 1} × {0, 1} × Fin (2^n) ≃ Fin (2^(n+2))` -/

/-- Pack `(t, b, v) ∈ Bool × Bool × Fin (2^n)` into `Fin (2^(n+2))` as
    `t * 2^(n+1) + b * 2^n + v`. -/
def encodeTri {n : ℕ} (t b : Bool) (v : Fin (2 ^ n)) : Fin (2 ^ (n + 2)) :=
  ⟨(if t then 2 ^ (n + 1) else 0) + (if b then 2 ^ n else 0) + v.val, by
    have hpow1 : 2 ^ (n + 1) = 2 * 2 ^ n := by ring
    have hpow2 : 2 ^ (n + 2) = 4 * 2 ^ n := by ring
    have hv := v.isLt
    cases t <;> cases b <;> simp only [↓reduceIte, Bool.false_eq_true] <;> omega⟩

/-- Unpack `x ∈ Fin (2^(n+2))` into `(t, b, v) ∈ Bool × Bool × Fin (2^n)`. -/
def decodeTri {n : ℕ} (x : Fin (2 ^ (n + 2))) : Bool × Bool × Fin (2 ^ n) :=
  let t : Bool := decide (2 ^ (n + 1) ≤ x.val)
  let rem1 : ℕ := x.val % 2 ^ (n + 1)
  let b : Bool := decide (2 ^ n ≤ rem1)
  let v : Fin (2 ^ n) := ⟨x.val % 2 ^ n, Nat.mod_lt x.val (Nat.two_pow_pos n)⟩
  (t, b, v)

@[simp] lemma encodeTri_false_false_zero (n : ℕ) :
    encodeTri false false (EoLInstance.zero n) = EoLInstance.zero (n + 2) := by
  apply Fin.ext; simp [encodeTri, EoLInstance.zero]

lemma encodeTri_injective {n : ℕ} {t₁ b₁ t₂ b₂ : Bool} {v₁ v₂ : Fin (2 ^ n)}
    (h : encodeTri t₁ b₁ v₁ = encodeTri t₂ b₂ v₂) : t₁ = t₂ ∧ b₁ = b₂ ∧ v₁ = v₂ := by
  have hval := congrArg Fin.val h
  dsimp only [encodeTri] at hval
  have hv1 := v₁.isLt
  have hv2 := v₂.isLt
  have hpow1 : 2 ^ (n + 1) = 2 * 2 ^ n := by ring
  cases t₁ <;> cases b₁ <;> cases t₂ <;> cases b₂ <;>
    simp only [↓reduceIte, Bool.false_eq_true] at hval <;>
    try (refine ⟨rfl, rfl, Fin.ext (by omega)⟩)
  all_goals omega

lemma decodeTri_encodeTri {n : ℕ} (t b : Bool) (v : Fin (2 ^ n)) :
    decodeTri (encodeTri t b v) = (t, b, v) := by
  have hv := v.isLt
  have hpow1 : 2 ^ (n + 1) = 2 * 2 ^ n := by ring
  unfold decodeTri encodeTri
  cases t <;> cases b <;> simp only [↓reduceIte, Bool.false_eq_true, Prod.mk.injEq, Fin.ext_iff]
  · refine ⟨?_, ?_, ?_⟩
    · simp only [decide_eq_false_iff_not, not_le]; omega
    · simp only [decide_eq_false_iff_not, not_le, zero_add, Nat.mod_eq_of_lt (by omega : v.val < 2 ^ (n + 1))]; omega
    · simp only [zero_add, Nat.mod_eq_of_lt hv]
  · refine ⟨?_, ?_, ?_⟩
    · simp only [decide_eq_false_iff_not, not_le]; omega
    · simp only [decide_eq_true_eq, zero_add, Nat.mod_eq_of_lt (by omega : 2 ^ n + v.val < 2 ^ (n + 1))]; omega
    · rw [zero_add, Nat.add_mod_left, Nat.mod_eq_of_lt hv]
  · refine ⟨?_, ?_, ?_⟩
    · simp only [decide_eq_true_eq]; omega
    · simp only [add_zero, decide_eq_false_iff_not, not_le, Nat.add_mod_left,
                 Nat.mod_eq_of_lt (by omega : v.val < 2 ^ (n + 1))]; omega
    · rw [add_zero, hpow1, mul_comm 2 (2 ^ n), Nat.mul_add_mod, Nat.mod_eq_of_lt hv]
  · refine ⟨?_, ?_, ?_⟩
    · simp only [decide_eq_true_eq]; omega
    · simp only [decide_eq_true_eq, add_assoc, Nat.add_mod_left,
                 Nat.mod_eq_of_lt (by omega : 2 ^ n + v.val < 2 ^ (n + 1))]; omega
    · rw [hpow1, show 2 * 2 ^ n + 2 ^ n + v.val = 2 ^ n * 3 + v.val by omega,
          Nat.mul_add_mod, Nat.mod_eq_of_lt hv]

lemma encodeTri_decodeTri {n : ℕ} (x : Fin (2 ^ (n + 2))) :
    encodeTri (decodeTri x).1 (decodeTri x).2.1 (decodeTri x).2.2 = x := by
  have hx := x.isLt
  have hpow1 : 2 ^ (n + 1) = 2 * 2 ^ n := by ring
  have hpow2 : 2 ^ (n + 2) = 4 * 2 ^ n := by ring
  apply Fin.ext
  unfold decodeTri encodeTri
  dsimp only
  by_cases ht : 2 ^ (n + 1) ≤ x.val
  · have hrem : x.val % 2 ^ (n + 1) = x.val - 2 ^ (n + 1) := by
      have hlt : x.val - 2 ^ (n + 1) < 2 ^ (n + 1) := by omega
      have : x.val = 2 ^ (n + 1) + (x.val - 2 ^ (n + 1)) := by omega
      conv_lhs => rw [this]
      rw [Nat.add_mod_left, Nat.mod_eq_of_lt hlt]
    by_cases hb : 2 ^ n ≤ x.val % 2 ^ (n + 1)
    · have hmod : x.val % 2 ^ n = x.val - 3 * 2 ^ n := by
        have hlt : x.val - 3 * 2 ^ n < 2 ^ n := by omega
        have : x.val = 2 ^ n * 3 + (x.val - 3 * 2 ^ n) := by omega
        conv_lhs => rw [this]
        rw [Nat.mul_add_mod, Nat.mod_eq_of_lt hlt]
      simp only [ht, hb, decide_true, ↓reduceIte, hmod]
      omega
    · have hmod : x.val % 2 ^ n = x.val - 2 * 2 ^ n := by
        have hlt : x.val - 2 * 2 ^ n < 2 ^ n := by omega
        have : x.val = 2 ^ n * 2 + (x.val - 2 * 2 ^ n) := by omega
        conv_lhs => rw [this]
        rw [Nat.mul_add_mod, Nat.mod_eq_of_lt hlt]
      simp only [ht, hb, decide_true, decide_false, ↓reduceIte, Bool.false_eq_true, hmod]
      omega
  · have hrem : x.val % 2 ^ (n + 1) = x.val := Nat.mod_eq_of_lt (by omega)
    by_cases hb : 2 ^ n ≤ x.val % 2 ^ (n + 1)
    · have hmod : x.val % 2 ^ n = x.val - 2 ^ n := by
        have hlt : x.val - 2 ^ n < 2 ^ n := by omega
        have : x.val = 2 ^ n + (x.val - 2 ^ n) := by omega
        conv_lhs => rw [this]
        rw [Nat.add_mod_left, Nat.mod_eq_of_lt hlt]
      simp only [ht, hb, decide_false, decide_true, ↓reduceIte, Bool.false_eq_true, hmod]
      omega
    · have hmod : x.val % 2 ^ n = x.val := Nat.mod_eq_of_lt (by omega)
      simp only [ht, hb, decide_false, ↓reduceIte, Bool.false_eq_true, hmod]
      omega

@[simp] lemma encodeTri_val_eq_zero_iff {n : ℕ} (t b : Bool) (v : Fin (2 ^ n)) :
    (encodeTri t b v).val = 0 ↔ t = false ∧ b = false ∧ v.val = 0 := by
  have hpos : 0 < 2 ^ n := Nat.two_pow_pos n
  have hpos1 : 0 < 2 ^ (n + 1) := Nat.two_pow_pos (n + 1)
  cases t <;> cases b <;>
    simp only [encodeTri, ↓reduceIte, Bool.false_eq_true, Bool.true_eq_false, false_and, true_and,
               and_false, iff_false] <;> omega

@[simp] lemma encodeTri_eq_zero_iff {n : ℕ} (t b : Bool) (v : Fin (2 ^ n)) :
    encodeTri t b v = 0 ↔ t = false ∧ b = false ∧ v.val = 0 := by
  rw [← Fin.val_eq_zero_iff]
  exact encodeTri_val_eq_zero_iff t b v

/-- Toggle bit `0` (`u ↦ u ⊕ 1`) inside `Fin (2^n)` for `n ≥ 1`. -/
def flipBit0 {n : ℕ} (hn : 1 ≤ n) (u : Fin (2 ^ n)) : Fin (2 ^ n) :=
  if h : u.val % 2 = 0 then
    ⟨u.val + 1, by
      have h2 : 2 ∣ 2 ^ n := dvd_pow_self 2 (by omega)
      rcases h2 with ⟨q, hq⟩
      have hu := u.isLt
      omega⟩
  else
    ⟨u.val - 1, by omega⟩

lemma flipBit0_ne_self {n : ℕ} (hn : 1 ≤ n) (u : Fin (2 ^ n)) : flipBit0 hn u ≠ u := by
  unfold flipBit0
  split_ifs with h
  · intro heq; have := congrArg Fin.val heq; dsimp at this; omega
  · intro heq; have := congrArg Fin.val heq; dsimp at this; omega

lemma flipBit0_involutive {n : ℕ} (hn : 1 ≤ n) (u : Fin (2 ^ n)) :
    flipBit0 hn (flipBit0 hn u) = u := by
  apply Fin.ext
  unfold flipBit0
  by_cases h : u.val % 2 = 0
  · simp only [h, ↓reduceDIte]
    have h1 : (u.val + 1) % 2 ≠ 0 := by omega
    simp only [h1, ↓reduceDIte]
    omega
  · simp only [h, ↓reduceDIte]
    have h1 : (u.val - 1) % 2 = 0 := by omega
    simp only [h1, ↓reduceDIte]
    omega

/-! ## Section 3: Theorem 1 (`EoL` / Conjecture B) — Lex-Scan Reduction & Exact Analysis -/

/-- Instance-independent solution decoder `g(t, b, v) = v`. -/
def gMap (n : ℕ) (x : Fin (2 ^ (n + 2))) : Fin (2 ^ n) :=
  (decodeTri x).2.2

@[simp] lemma gMap_encodeTri {n : ℕ} (t b : Bool) (v : Fin (2 ^ n)) :
    gMap n (encodeTri t b v) = v := by
  simp [gMap, decodeTri_encodeTri]

/-- Predecessor circuit `P'` of the lex-scan reduction `f(I)` (Case B, `COUNTEREXAMPLE.md` L48–64). -/
def lexScanP {n : ℕ} (hn : 1 ≤ n) (I : EoLInstance n) (x : Fin (2 ^ (n + 2))) :
    Fin (2 ^ (n + 2)) :=
  match decodeTri x with
  | (false, false, v) =>
    if hv : v.val = 0 then encodeTri false false (EoLInstance.zero n)
    else encodeTri false true ⟨v.val - 1, by omega⟩
  | (false, true, v) =>
    if hv : v.val = 0 then encodeTri false false (EoLInstance.zero n)
    else if I.isSol v then encodeTri false true v
    else encodeTri false false v
  | (true, false, u) =>
    if u.val = 0 then encodeTri false true ⟨2 ^ n - 1, by have := Nat.two_pow_pos n; omega⟩
    else encodeTri true false (I.P u)
  | (true, true, u) => encodeTri true true (flipBit0 hn u)

/-- Successor circuit `S'` of the lex-scan reduction `f(I)` (Case B, `COUNTEREXAMPLE.md` L48–64). -/
def lexScanS {n : ℕ} (hn : 1 ≤ n) (I : EoLInstance n) (x : Fin (2 ^ (n + 2))) :
    Fin (2 ^ (n + 2)) :=
  match decodeTri x with
  | (false, false, v) =>
    if hv : v.val = 0 then encodeTri false true (EoLInstance.zero n)
    else if I.isSol v then encodeTri false false v
    else encodeTri false true v
  | (false, true, v) =>
    if hv : v.val = 0 then encodeTri false false ⟨1, by have : 2 ≤ 2 ^ n := Nat.le_self_pow (by omega) 2; omega⟩
    else if hlast : v.val + 1 < 2 ^ n then encodeTri false false ⟨v.val + 1, hlast⟩
    else encodeTri true false (EoLInstance.zero n)
  | (true, false, u) => encodeTri true false (I.S u)
  | (true, true, u) => encodeTri true true (flipBit0 hn u)

/-- The lex-scan `EoL` instance `f(I) = (P', S')` on `n + 2` bits. -/
def lexScanEoL {n : ℕ} (hn : 1 ≤ n) (I : EoLInstance n) : EoLInstance (n + 2) where
  P := lexScanP hn I
  S := lexScanS hn I

-- Simplification lemmas for `lexScanP` and `lexScanS` on encoded triples:
@[simp] lemma lexScanP_ff {n : ℕ} (hn : 1 ≤ n) (I : EoLInstance n) (v : Fin (2 ^ n)) :
    (lexScanEoL hn I).P (encodeTri false false v) =
      if hv : v.val = 0 then encodeTri false false (EoLInstance.zero n)
      else encodeTri false true ⟨v.val - 1, by omega⟩ := by
  simp [lexScanEoL, lexScanP, decodeTri_encodeTri]

@[simp] lemma lexScanP_ft {n : ℕ} (hn : 1 ≤ n) (I : EoLInstance n) (v : Fin (2 ^ n)) :
    (lexScanEoL hn I).P (encodeTri false true v) =
      if v.val = 0 then encodeTri false false (EoLInstance.zero n)
      else if I.isSol v then encodeTri false true v
      else encodeTri false false v := by
  simp [lexScanEoL, lexScanP, decodeTri_encodeTri]

@[simp] lemma lexScanP_tf {n : ℕ} (hn : 1 ≤ n) (I : EoLInstance n) (u : Fin (2 ^ n)) :
    (lexScanEoL hn I).P (encodeTri true false u) =
      if u.val = 0 then encodeTri false true ⟨2 ^ n - 1, by have := Nat.two_pow_pos n; omega⟩
      else encodeTri true false (I.P u) := by
  simp [lexScanEoL, lexScanP, decodeTri_encodeTri]

@[simp] lemma lexScanP_tt {n : ℕ} (hn : 1 ≤ n) (I : EoLInstance n) (u : Fin (2 ^ n)) :
    (lexScanEoL hn I).P (encodeTri true true u) = encodeTri true true (flipBit0 hn u) := by
  simp [lexScanEoL, lexScanP, decodeTri_encodeTri]

@[simp] lemma lexScanS_ff {n : ℕ} (hn : 1 ≤ n) (I : EoLInstance n) (v : Fin (2 ^ n)) :
    (lexScanEoL hn I).S (encodeTri false false v) =
      if v.val = 0 then encodeTri false true (EoLInstance.zero n)
      else if I.isSol v then encodeTri false false v
      else encodeTri false true v := by
  simp [lexScanEoL, lexScanS, decodeTri_encodeTri]

@[simp] lemma lexScanS_ft {n : ℕ} (hn : 1 ≤ n) (I : EoLInstance n) (v : Fin (2 ^ n)) :
    (lexScanEoL hn I).S (encodeTri false true v) =
      if v.val = 0 then
        encodeTri false false ⟨1, by have : 2 ≤ 2 ^ n := Nat.le_self_pow (by omega) 2; omega⟩
      else if hlast : v.val + 1 < 2 ^ n then encodeTri false false ⟨v.val + 1, hlast⟩
      else encodeTri true false (EoLInstance.zero n) := by
  simp [lexScanEoL, lexScanS, decodeTri_encodeTri]

@[simp] lemma lexScanS_tf {n : ℕ} (hn : 1 ≤ n) (I : EoLInstance n) (u : Fin (2 ^ n)) :
    (lexScanEoL hn I).S (encodeTri true false u) = encodeTri true false (I.S u) := by
  simp [lexScanEoL, lexScanS, decodeTri_encodeTri]

@[simp] lemma lexScanS_tt {n : ℕ} (hn : 1 ≤ n) (I : EoLInstance n) (u : Fin (2 ^ n)) :
    (lexScanEoL hn I).S (encodeTri true true u) = encodeTri true true (flipBit0 hn u) := by
  simp [lexScanEoL, lexScanS, decodeTri_encodeTri]

/-- **Theorem 1(1):** `f(I)` satisfies `valid0` (and `P'(0) = 0 ≠ S'(0)` and `P'(S'(0)) = 0`). -/
theorem lexScanEoL_valid0 {n : ℕ} (hn : 1 ≤ n) (I : EoLInstance n) :
    (lexScanEoL hn I).valid0 ∧
    (lexScanEoL hn I).P (EoLInstance.zero (n + 2)) = EoLInstance.zero (n + 2) := by
  unfold EoLInstance.valid0
  rw [← encodeTri_false_false_zero]
  refine ⟨⟨?_, ?_⟩, ?_⟩
  · rw [lexScanS_ff, if_pos (EoLInstance.zero_val n)]; simp
  · rw [lexScanS_ff, if_pos (EoLInstance.zero_val n), lexScanP_ft, if_pos (EoLInstance.zero_val n)]
  · rw [lexScanP_ff, dif_pos (EoLInstance.zero_val n)]

/-- Exact degree analysis for Phase `t = 0, b = 0, v ≥ 1`. -/
lemma lexScanEoL_deg_ff {n : ℕ} (hn : 1 ≤ n) (I : EoLInstance n) (v : Fin (2 ^ n))
    (hv : v.val ≠ 0) :
    (lexScanEoL hn I).hasIn (encodeTri false false v) ∧
    ((lexScanEoL hn I).hasOut (encodeTri false false v) ↔ ¬ I.isSol v) := by
  have hv_lt := v.isLt
  have h2pow : 2 ≤ 2 ^ n := Nat.le_self_pow (by omega) 2
  constructor
  · refine ⟨by simp [hv], ?_⟩
    rw [lexScanP_ff, dif_neg hv, lexScanS_ft]
    by_cases hv1 : v.val = 1
    · have h0 : (⟨v.val - 1, by omega⟩ : Fin (2 ^ n)).val = 0 := by dsimp; omega
      rw [if_pos h0]
      congr 1; apply Fin.ext; dsimp; omega
    · have hne0 : (⟨v.val - 1, by omega⟩ : Fin (2 ^ n)).val ≠ 0 := by dsimp; omega
      have hlt : (⟨v.val - 1, by omega⟩ : Fin (2 ^ n)).val + 1 < 2 ^ n := by dsimp; omega
      simp only [hne0, ↓reduceIte, hlt, ↓reduceDIte]
      congr 1; apply Fin.ext; dsimp; omega
  · unfold EoLInstance.hasOut
    rw [lexScanS_ff, if_neg hv]
    by_cases hsol : I.isSol v
    · simp only [hsol, ↓reduceIte, not_true_eq_false, iff_false, not_and]
      intro _ hP
      rw [lexScanP_ff, dif_neg hv] at hP
      exact absurd (encodeTri_injective hP).2.1 (by decide)
    · simp only [hsol, ↓reduceIte, not_false_eq_true, iff_true]
      refine ⟨by simp, ?_⟩
      rw [lexScanP_ft, if_neg hv, if_neg hsol]

/-- Exact degree analysis for Phase `t = 0, b = 1, v ≥ 1`. -/
lemma lexScanEoL_deg_ft {n : ℕ} (hn : 1 ≤ n) (I : EoLInstance n) (v : Fin (2 ^ n))
    (hv : v.val ≠ 0) :
    ((lexScanEoL hn I).hasIn (encodeTri false true v) ↔ ¬ I.isSol v) ∧
    (lexScanEoL hn I).hasOut (encodeTri false true v) := by
  have hv_lt := v.isLt
  constructor
  · unfold EoLInstance.hasIn
    rw [lexScanP_ft, if_neg hv]
    by_cases hsol : I.isSol v
    · simp only [hsol, ↓reduceIte, not_true_eq_false, iff_false, not_and]
      intro _ hS
      rw [lexScanS_ft, if_neg hv] at hS
      split_ifs at hS with hlast
      · exact absurd (encodeTri_injective hS).2.1 (by decide)
      · exact absurd (encodeTri_injective hS).1 (by decide)
    · simp only [hsol, ↓reduceIte, not_false_eq_true, iff_true]
      refine ⟨by simp, ?_⟩
      rw [lexScanS_ff, if_neg hv, if_neg hsol]
  · unfold EoLInstance.hasOut
    rw [lexScanS_ft, if_neg hv]
    split_ifs with hlast
    · refine ⟨by simp, ?_⟩
      rw [lexScanP_ff, dif_neg (by dsimp; omega)]
      congr 1
    · refine ⟨by simp, ?_⟩
      rw [lexScanP_tf, if_pos (EoLInstance.zero_val n)]
      congr 1; apply Fin.ext; dsimp; omega

/-- Exact degree analysis for Phase `t = 0, b = 1, v = 0`: degree `(1, 1)` (non-solution). -/
lemma lexScanEoL_deg_ft_zero {n : ℕ} (hn : 1 ≤ n) (I : EoLInstance n) :
    (lexScanEoL hn I).hasIn (encodeTri false true (EoLInstance.zero n)) ∧
    (lexScanEoL hn I).hasOut (encodeTri false true (EoLInstance.zero n)) := by
  constructor
  · refine ⟨by simp, ?_⟩
    rw [lexScanP_ft, if_pos (EoLInstance.zero_val n), lexScanS_ff, if_pos (EoLInstance.zero_val n)]
  · refine ⟨by simp, ?_⟩
    rw [lexScanS_ft, if_pos (EoLInstance.zero_val n), lexScanP_ff, dif_neg (by dsimp; omega)]
    congr 1

/-- Exact degree analysis for Phase `t = 1, b = 0, u = 0`: degree `(1, 1)` when `I.valid0`. -/
lemma lexScanEoL_deg_tf_zero {n : ℕ} (hn : 1 ≤ n) (I : EoLInstance n) (hv0 : I.valid0) :
    (lexScanEoL hn I).hasIn (encodeTri true false (EoLInstance.zero n)) ∧
    (lexScanEoL hn I).hasOut (encodeTri true false (EoLInstance.zero n)) := by
  have h2pow : 2 ≤ 2 ^ n := Nat.le_self_pow (by omega) 2
  constructor
  · refine ⟨by simp, ?_⟩
    rw [lexScanP_tf, if_pos (EoLInstance.zero_val n), lexScanS_ft]
    have hne0 : (⟨2 ^ n - 1, by omega⟩ : Fin (2 ^ n)).val ≠ 0 := by dsimp; omega
    have hnotlt : ¬ ((⟨2 ^ n - 1, by omega⟩ : Fin (2 ^ n)).val + 1 < 2 ^ n) := by dsimp; omega
    simp [hne0, hnotlt]
  · refine ⟨by simp, ?_⟩
    rw [lexScanS_tf, lexScanP_tf, if_neg hv0.1, hv0.2]

/-- Exact degree analysis for Phase `t = 1, b = 0, u ≥ 1`: preserves `hasIn` and `hasOut` of `I`. -/
lemma lexScanEoL_deg_tf {n : ℕ} (hn : 1 ≤ n) (I : EoLInstance n) (u : Fin (2 ^ n))
    (hu : u.val ≠ 0) :
    ((lexScanEoL hn I).hasIn (encodeTri true false u) ↔ I.hasIn u) ∧
    ((lexScanEoL hn I).hasOut (encodeTri true false u) ↔ I.hasOut u) := by
  constructor
  · unfold EoLInstance.hasIn
    rw [lexScanP_tf, if_neg hu, lexScanS_tf]
    simp only [ne_eq, encodeTri_val_eq_zero_iff, Bool.true_eq_false, false_and, not_false_eq_true,
               true_and, hu]
    constructor
    · intro h; exact (encodeTri_injective h).2.2
    · intro h; rw [h]
  · unfold EoLInstance.hasOut
    rw [lexScanS_tf, lexScanP_tf]
    by_cases hSu : (I.S u).val = 0
    · simp only [hSu, ↓reduceIte, ne_eq, not_true_eq_false, false_and, iff_false, not_and]
      intro _ hEq
      exact absurd (encodeTri_injective hEq).1 (by decide)
    · simp only [hSu, ↓reduceIte, ne_eq, encodeTri_val_eq_zero_iff, Bool.true_eq_false, false_and,
                 not_false_eq_true, true_and]
      constructor
      · intro h; exact (encodeTri_injective h).2.2
      · intro h; rw [h]

/-- Exact degree analysis for Phase `t = 1, b = 1`: isolated 2-cycles, degree `(1, 1)`. -/
lemma lexScanEoL_deg_tt {n : ℕ} (hn : 1 ≤ n) (I : EoLInstance n) (u : Fin (2 ^ n)) :
    (lexScanEoL hn I).hasIn (encodeTri true true u) ∧
    (lexScanEoL hn I).hasOut (encodeTri true true u) := by
  constructor
  · refine ⟨by simp, ?_⟩
    simp [flipBit0_involutive]
  · refine ⟨by simp, ?_⟩
    simp [flipBit0_involutive]

/-- **Theorem 1(2) (Exact Solution-Set Characterization & Reduction Soundness):**
    When `I.valid0`, the solutions of `f(I)` are precisely `{(0,0,v), (0,1,v), (1,0,v) : I.isSol v}`,
    so `g(t, b, v) = v` maps every solution of `f(I)` to a valid solution of `I`. -/
theorem lexScanEoL_isSol_iff {n : ℕ} (hn : 1 ≤ n) (I : EoLInstance n) (hv0 : I.valid0)
    (t b : Bool) (v : Fin (2 ^ n)) :
    (lexScanEoL hn I).isSol (encodeTri t b v) ↔ (t = false ∨ b = false) ∧ I.isSol v := by
  cases t <;> cases b
  · -- `(false, false, v)`
    by_cases hv : v.val = 0
    · simp [EoLInstance.isSol, hv]
    · have ⟨hin, hout⟩ := lexScanEoL_deg_ff hn I v hv
      simp only [EoLInstance.isSol, ne_eq, encodeTri_val_eq_zero_iff, hv, and_false,
                 not_false_eq_true, true_and, hin, true_iff, hout, not_not, true_or]
  · -- `(false, true, v)`
    by_cases hv : v.val = 0
    · have hvz : v = EoLInstance.zero n := Fin.ext hv
      subst hvz
      have ⟨hin, hout⟩ := lexScanEoL_deg_ft_zero hn I
      simp [EoLInstance.isSol, hin, hout]
    · have ⟨hin, hout⟩ := lexScanEoL_deg_ft hn I v hv
      simp only [EoLInstance.isSol, ne_eq, encodeTri_val_eq_zero_iff, Bool.true_eq_false,
                 false_and, and_false, not_false_eq_true, true_and, hin, hout, not_true_eq_false,
                 iff_false, not_not, true_or]
  · -- `(true, false, v)`
    by_cases hv : v.val = 0
    · have hvz : v = EoLInstance.zero n := Fin.ext hv
      subst hvz
      have ⟨hin, hout⟩ := lexScanEoL_deg_tf_zero hn I hv0
      simp [EoLInstance.isSol, hin, hout]
    · have ⟨hin, hout⟩ := lexScanEoL_deg_tf hn I v hv
      simp only [EoLInstance.isSol, ne_eq, encodeTri_val_eq_zero_iff, Bool.true_eq_false,
                 false_and, not_false_eq_true, true_and, hin, hout, or_true, hv]
  · -- `(true, true, v)`
    have ⟨hin, hout⟩ := lexScanEoL_deg_tt hn I v
    simp [EoLInstance.isSol, hin, hout]

theorem lexScanEoL_sound {n : ℕ} (hn : 1 ≤ n) (I : EoLInstance n) (hv0 : I.valid0)
    (y : Fin (2 ^ (n + 2))) (hy : (lexScanEoL hn I).isSol y) : I.isSol (gMap n y) := by
  have hEq := encodeTri_decodeTri y
  rw [← hEq] at hy
  have := (lexScanEoL_isSol_iff hn I hv0 _ _ _).mp hy
  exact this.2

/-- Exact path trace of `lexScanEoL` along Phase `t = 0`:
    if no `u` with `1 ≤ u < m` is a solution of `I`, then after `2 * m` steps from `0`,
    `follow (2 * m) = encodeTri false false m`. -/
lemma lexScanEoL_follow_phase0 {n : ℕ} (hn : 1 ≤ n) (I : EoLInstance n)
    (m : ℕ) (hm : m < 2 ^ n)
    (hno : ∀ u : Fin (2 ^ n), u.val < m → ¬ I.isSol u) :
    (lexScanEoL hn I).follow (2 * m) = encodeTri false false ⟨m, hm⟩ := by
  induction m with
  | zero =>
    change EoLInstance.zero (n + 2) = encodeTri false false (EoLInstance.zero n)
    exact (encodeTri_false_false_zero n).symm
  | succ m ih =>
    have hm' : m < 2 ^ n := by omega
    have hno' : ∀ u : Fin (2 ^ n), u.val < m → ¬ I.isSol u := fun u hu => hno u (by omega)
    have hprev := ih hm' hno'
    have h1 : (lexScanEoL hn I).follow (2 * m + 1) = encodeTri false true ⟨m, hm'⟩ := by
      rw [EoLInstance.follow_succ, hprev]
      apply EoLInstance.step_of_hasArc
      by_cases hm0 : m = 0
      · subst hm0
        refine ⟨by simp, ?_, ?_⟩
        · rw [lexScanS_ff, if_pos rfl]; rfl
        · rw [lexScanP_ft, if_pos rfl]; rfl
      · have hnotSol : ¬ I.isSol ⟨m, hm'⟩ := hno ⟨m, hm'⟩ (by dsimp; omega)
        refine ⟨by simp, ?_, ?_⟩
        · simp [hm0, hnotSol]
        · simp [hm0, hnotSol]
    have h2 : (lexScanEoL hn I).follow (2 * (m + 1)) = encodeTri false false ⟨m + 1, hm⟩ := by
      rw [show 2 * (m + 1) = (2 * m + 1) + 1 by omega, EoLInstance.follow_succ, h1]
      apply EoLInstance.step_of_hasArc
      by_cases hm0 : m = 0
      · subst hm0
        refine ⟨by simp, ?_, ?_⟩
        · rw [lexScanS_ft, if_pos rfl]
        · rw [lexScanP_ff, dif_neg (by dsimp; omega)]
          congr 1
      · refine ⟨by simp, ?_, ?_⟩
        · rw [lexScanS_ft, if_neg (by dsimp; omega), dif_pos (by dsimp; omega)]
        · rw [lexScanP_ff, dif_neg (by dsimp; omega)]
          congr 1
    exact h2

/-- The lexicographically smallest solution `v*` of a valid `EoL` instance `I`. -/
def lexMinSol {n : ℕ} (I : EoLInstance n) (hv0 : I.valid0) : Fin (2 ^ n) :=
  (Finset.univ.filter (fun v => I.isSol v)).min' (by
    rcases I.exists_sol_of_valid0 hv0 with ⟨v, hv⟩
    exact ⟨v, Finset.mem_filter.mpr ⟨Finset.mem_univ v, hv⟩⟩)

lemma lexMinSol_isSol {n : ℕ} (I : EoLInstance n) (hv0 : I.valid0) :
    I.isSol (lexMinSol I hv0) :=
  (Finset.mem_filter.mp (Finset.min'_mem _ _)).2

lemma lexMinSol_min {n : ℕ} (I : EoLInstance n) (hv0 : I.valid0)
    {u : Fin (2 ^ n)} (hu : I.isSol u) : lexMinSol I hv0 ≤ u :=
  Finset.min'_le _ u (Finset.mem_filter.mpr ⟨Finset.mem_univ u, hu⟩)

/-- **Theorem 1(3) (Exact Path-Following Output = Lex-Smallest Solution):**
    In `f(I) = lexScanEoL hn I`, the unique path starting from `0` reaches the sink
    `x* = (0, 0, v*)` in exactly `2 * v*` steps, and outputs `g(x*) = v* = lexMinSol I hv0`. -/
theorem lexScanEoL_path_sink {n : ℕ} (hn : 1 ≤ n) (I : EoLInstance n) (hv0 : I.valid0) :
    let vStar := lexMinSol I hv0
    (lexScanEoL hn I).follow (2 * vStar.val) = encodeTri false false vStar ∧
    (lexScanEoL hn I).IsPathSink (encodeTri false false vStar) ∧
    gMap n (encodeTri false false vStar) = vStar := by
  let vStar := lexMinSol I hv0
  have hvSol : I.isSol vStar := lexMinSol_isSol I hv0
  have hno : ∀ u : Fin (2 ^ n), u.val < vStar.val → ¬ I.isSol u := by
    intro u hlt hu
    have hle := lexMinSol_min I hv0 hu
    exact absurd hlt (not_lt_of_ge hle)
  have hfollow : (lexScanEoL hn I).follow (2 * vStar.val) = encodeTri false false vStar := by
    simpa [vStar] using lexScanEoL_follow_phase0 hn I vStar.val vStar.isLt hno
  have ⟨hin, hout_iff⟩ := lexScanEoL_deg_ff hn I vStar hvSol.1
  have hnotOut : ¬ (lexScanEoL hn I).hasOut (encodeTri false false vStar) := by
    rw [hout_iff]; exact not_not.mpr hvSol
  exact ⟨hfollow, ⟨⟨2 * vStar.val, hfollow⟩, hin, hnotOut⟩, gMap_encodeTri false false vStar⟩

/-! ## Section 4: Exact `n`-Query Adaptive `NP`-Oracle Binary Search (`FP^NP` Upper Bound) -/

/-- `NP` prefix-existence oracle `O(k) ↔ ∃ v ∈ {1, …, k}, P(v) = true`. -/
def prefixOracle (P : ℕ → Bool) (k : ℕ) : Bool :=
  decide (((Finset.Icc 1 k).filter (fun v => P v = true)).Nonempty)

/-- Adaptive binary search over `[lo, hi]` performing at most `steps` oracle queries. -/
def binSearch (O : ℕ → Bool) : ℕ → ℕ → ℕ → ℕ
  | lo, _, 0 => lo
  | lo, hi, steps + 1 =>
    let mid := (lo + hi) / 2
    if O mid then binSearch O lo mid steps
    else binSearch O (mid + 1) hi steps

/-- Number of oracle queries made by `binSearch O lo hi steps` is literally `steps`. -/
lemma binSearch_correct {P : ℕ → Bool} {vStar lo hi steps : ℕ}
    (hlo : 1 ≤ lo) (hle : lo ≤ vStar) (hhi : vStar ≤ hi)
    (hspan : hi - lo < 2 ^ steps)
    (hmin : P vStar = true ∧ ∀ u, 1 ≤ u → u < vStar → P u = false) :
    binSearch (prefixOracle P) lo hi steps = vStar := by
  induction steps generalizing lo hi with
  | zero =>
    simp only [pow_zero] at hspan
    simp only [binSearch]
    omega
  | succ steps ih =>
    simp only [binSearch]
    set mid := (lo + hi) / 2
    have hpow : 2 ^ (steps + 1) = 2 * 2 ^ steps := by ring
    by_cases hO : prefixOracle P mid = true
    · rw [if_pos hO]
      have hv_le_mid : vStar ≤ mid := by
        unfold prefixOracle at hO
        rw [decide_eq_true_eq] at hO
        rcases hO with ⟨u, hu⟩
        have ⟨huIcc, hPu⟩ := Finset.mem_filter.mp hu
        have ⟨hu1, humid⟩ := Finset.mem_Icc.mp huIcc
        by_contra hgt
        have := hmin.2 u hu1 (by omega)
        rw [this] at hPu; cases hPu
      exact ih hlo hle hv_le_mid (by omega)
    · rw [if_neg hO]
      have hmid_lt_v : mid + 1 ≤ vStar := by
        by_contra hlt
        have : prefixOracle P mid = true := by
          unfold prefixOracle
          rw [decide_eq_true_eq]
          exact ⟨vStar, Finset.mem_filter.mpr ⟨Finset.mem_Icc.mpr ⟨by omega, by omega⟩, hmin.1⟩⟩
        exact hO this
      exact ih (by omega) hmid_lt_v hhi (by omega)

/-- **Theorem 1(4) (`FP^NP` Upper Bound):**
    For every valid `n`-bit `EoL` instance `I` (`n ≥ 1`), `n` adaptive queries to the `NP`
    prefix oracle compute `(lexMinSol I hv0).val` (and hence both `x*` and `g(x*)`) exactly. -/
theorem lexMinSol_binSearch_exact {n : ℕ} (hn : 1 ≤ n) (I : EoLInstance n) (hv0 : I.valid0) :
    let P : ℕ → Bool := fun v =>
      if h : v < 2 ^ n then decide (I.isSol ⟨v, h⟩) else false
    binSearch (prefixOracle P) 1 (2 ^ n - 1) n = (lexMinSol I hv0).val := by
  intro P
  let vStar := lexMinSol I hv0
  have hvSol : I.isSol vStar := lexMinSol_isSol I hv0
  have hv1 : 1 ≤ vStar.val := by have := hvSol.1; omega
  have hvHi : vStar.val ≤ 2 ^ n - 1 := by have := vStar.isLt; omega
  have h2pow : 2 ≤ 2 ^ n := Nat.le_self_pow (by omega) 2
  apply binSearch_correct le_rfl hv1 hvHi (by omega)
  refine ⟨?_, ?_⟩
  · simp only [P, vStar.isLt, ↓reduceDIte, decide_eq_true_eq]
    exact hvSol
  · intro u hu1 hult
    have hu_lt : u < 2 ^ n := by have := vStar.isLt; omega
    simp only [P, hu_lt, ↓reduceDIte, decide_eq_false_iff_not]
    intro hsol
    have := lexMinSol_min I hv0 hsol
    exact absurd hult (not_lt_of_ge this)

/-! ## Section 5: Theorem 2 (All `X ∈ PPAD` / Conjecture A) — Shortlex Encoding & Reduction -/

/-- Binary value of a bitstring `s : List Bool` (most-significant bit first). -/
def bitsVal : List Bool → ℕ
  | [] => 0
  | b :: rest => (if b then 2 ^ rest.length else 0) + bitsVal rest

lemma bitsVal_lt (s : List Bool) : bitsVal s < 2 ^ s.length := by
  induction s with
  | nil => simp [bitsVal]
  | cons b rest ih =>
    simp only [bitsVal, List.length_cons, pow_succ]
    cases b <;> simp only [↓reduceIte, Bool.false_eq_true] <;> omega

/-- **Shortlex encoding (`COUNTEREXAMPLE.md` L119):** `e(s) = 2^{|s|} + val(s)`. -/
def shortlexEncode (s : List Bool) : ℕ :=
  2 ^ s.length + bitsVal s

lemma shortlexEncode_pos (s : List Bool) : 1 ≤ shortlexEncode s := by
  unfold shortlexEncode
  have := Nat.two_pow_pos s.length
  omega

lemma shortlexEncode_lt_pow (s : List Bool) : shortlexEncode s < 2 ^ (s.length + 1) := by
  unfold shortlexEncode
  have := bitsVal_lt s
  rw [pow_succ]; omega

lemma shortlexEncode_le_of_length_le {m : ℕ} {s : List Bool} (hs : s.length ≤ m) :
    shortlexEncode s ≤ 2 ^ (m + 1) - 1 := by
  have h1 := shortlexEncode_lt_pow s
  have h2 : 2 ^ (s.length + 1) ≤ 2 ^ (m + 1) := Nat.pow_le_pow_right (by omega) (by omega)
  omega

/-- Shortlex order on bitstrings: shorter strings first, then lexicographic (`false < true`). -/
def ShortlexLt (s₁ s₂ : List Bool) : Prop :=
  s₁.length < s₂.length ∨ (s₁.length = s₂.length ∧ bitsVal s₁ < bitsVal s₂)

/-- `shortlexEncode` strictly preserves shortlex order (and is therefore injective!). -/
theorem shortlexEncode_lt_iff (s₁ s₂ : List Bool) :
    shortlexEncode s₁ < shortlexEncode s₂ ↔ ShortlexLt s₁ s₂ := by
  unfold shortlexEncode ShortlexLt
  have h1 := bitsVal_lt s₁
  have h2 := bitsVal_lt s₂
  constructor
  · intro hlt
    by_cases hlen : s₁.length < s₂.length
    · exact Or.inl hlen
    · by_cases heq : s₁.length = s₂.length
      · exact Or.inr ⟨heq, by rw [heq] at hlt; omega⟩
      · have hgt : s₂.length + 1 ≤ s₁.length := by omega
        have hpow : 2 ^ (s₂.length + 1) ≤ 2 ^ s₁.length := Nat.pow_le_pow_right (by omega) hgt
        have hpow2 : 2 ^ (s₂.length + 1) = 2 * 2 ^ s₂.length := by ring
        omega
  · rintro (hlen | ⟨heq, hval⟩)
    · have hpow : 2 ^ (s₁.length + 1) ≤ 2 ^ s₂.length :=
        Nat.pow_le_pow_right (by omega) (by omega)
      have hpow1 : 2 ^ (s₁.length + 1) = 2 * 2 ^ s₁.length := by ring
      omega
    · rw [heq]; omega

lemma bitsVal_injective_of_length_eq {s₁ s₂ : List Bool}
    (hlen : s₁.length = s₂.length) (hval : bitsVal s₁ = bitsVal s₂) : s₁ = s₂ := by
  induction s₁ generalizing s₂ with
  | nil =>
    cases s₂ with
    | nil => rfl
    | cons _ _ => simp at hlen
  | cons b₁ r₁ ih =>
    cases s₂ with
    | nil => simp at hlen
    | cons b₂ r₂ =>
      simp only [List.length_cons, Nat.succ.injEq] at hlen
      simp only [bitsVal, hlen] at hval
      have hr1 := bitsVal_lt r₁
      have hr2 := bitsVal_lt r₂
      rw [hlen] at hr1
      have hb : b₁ = b₂ := by
        cases b₁ <;> cases b₂ <;> simp only [↓reduceIte, Bool.false_eq_true] at hval <;>
          first | rfl | omega
      subst hb
      have hrv : bitsVal r₁ = bitsVal r₂ := by
        cases b₁ <;> simp only [↓reduceIte, Bool.false_eq_true] at hval <;> omega
      exact congrArg (b₁ :: ·) (ih hlen hrv)

theorem shortlexEncode_injective : Function.Injective shortlexEncode := by
  intro s₁ s₂ h
  have h1 := bitsVal_lt s₁
  have h2 := bitsVal_lt s₂
  have hlen : s₁.length = s₂.length := by
    by_contra hne
    rcases lt_or_gt_of_ne hne with hlt | hgt
    · have := (shortlexEncode_lt_iff s₁ s₂).mpr (Or.inl hlt); omega
    · have := (shortlexEncode_lt_iff s₂ s₁).mpr (Or.inl hgt); omega
  apply bitsVal_injective_of_length_eq hlen
  unfold shortlexEncode at h
  rw [hlen] at h
  omega

/-- Self-delimiting inverse `shortlexDecode : ℕ → List Bool` (peeling bits down to the leading 1). -/
def shortlexDecode : ℕ → List Bool
  | 0 => []
  | 1 => []
  | w + 2 => shortlexDecode ((w + 2) / 2) ++ [decide ((w + 2) % 2 = 1)]

lemma bitsVal_append_singleton (s : List Bool) (b : Bool) :
    bitsVal (s ++ [b]) = 2 * bitsVal s + (if b then 1 else 0) := by
  induction s with
  | nil =>
    cases b <;> simp [bitsVal]
  | cons a rest ih =>
    simp only [List.cons_append, bitsVal, List.length_append, List.length_singleton, ih]
    have hp : 2 ^ (rest.length + 1) = 2 * 2 ^ rest.length := by ring
    cases a <;> cases b <;> simp only [↓reduceIte, Bool.false_eq_true] <;> omega

lemma shortlexEncode_append_singleton (s : List Bool) (b : Bool) :
    shortlexEncode (s ++ [b]) = 2 * shortlexEncode s + (if b then 1 else 0) := by
  unfold shortlexEncode
  rw [List.length_append, List.length_singleton, bitsVal_append_singleton]
  have hp : 2 ^ (s.length + 1) = 2 * 2 ^ s.length := by ring
  omega

/-- Bijection check 1: `shortlexDecode (shortlexEncode s) = s` for every bitstring `s`. -/
theorem shortlexDecode_encode (s : List Bool) : shortlexDecode (shortlexEncode s) = s := by
  induction s using List.reverseRecOn with
  | nil => simp [shortlexDecode, shortlexEncode, bitsVal]
  | append_singleton s b ih =>
    have hpos : 1 ≤ shortlexEncode s := shortlexEncode_pos s
    have hval := shortlexEncode_append_singleton s b
    have hge2 : 2 ≤ shortlexEncode (s ++ [b]) := by omega
    obtain ⟨w, hw⟩ : ∃ w, shortlexEncode (s ++ [b]) = w + 2 := ⟨shortlexEncode (s ++ [b]) - 2, by omega⟩
    rw [hw, shortlexDecode, ← hw, hval]
    have hdiv : (2 * shortlexEncode s + if b then 1 else 0) / 2 = shortlexEncode s := by
      cases b <;> simp <;> omega
    have hmod : decide ((2 * shortlexEncode s + if b then 1 else 0) % 2 = 1) = b := by
      cases b <;> simp <;> omega
    rw [hdiv, hmod, ih]

/-- Bijection check 2: `shortlexEncode (shortlexDecode w) = w` for every `w ≥ 1`. -/
theorem shortlexEncode_decode (w : ℕ) (hw : 1 ≤ w) :
    shortlexEncode (shortlexDecode w) = w := by
  induction w using Nat.strong_induction_on with
  | ind w ih =>
    match w with
    | 0 => omega
    | 1 => simp [shortlexDecode, shortlexEncode, bitsVal]
    | w + 2 =>
      rw [shortlexDecode, shortlexEncode_append_singleton]
      have hdiv_lt : (w + 2) / 2 < w + 2 := by omega
      have hdiv_pos : 1 ≤ (w + 2) / 2 := by omega
      rw [ih ((w + 2) / 2) hdiv_lt hdiv_pos]
      by_cases hodd : (w + 2) % 2 = 1
      · have hd : decide ((w + 2) % 2 = 1) = true := decide_eq_true hodd
        rw [hd, if_pos rfl]; omega
      · have hd : decide ((w + 2) % 2 = 1) = false := decide_eq_false hodd
        rw [hd, if_neg (by decide)]; omega

lemma shortlexDecode_length_le {m w : ℕ} (hw1 : 1 ≤ w) (hw2 : w ≤ 2 ^ (m + 1) - 1) :
    (shortlexDecode w).length ≤ m := by
  by_contra hgt
  have hge : m + 1 ≤ (shortlexDecode w).length := by omega
  have h1 : 2 ^ (m + 1) ≤ 2 ^ (shortlexDecode w).length := Nat.pow_le_pow_right (by omega) hge
  have h2 : 2 ^ (shortlexDecode w).length ≤ shortlexEncode (shortlexDecode w) := by
    unfold shortlexEncode; omega
  rw [shortlexEncode_decode w hw1] at h2
  omega

/-- **Theorem 2 (`PPAD` lex-scan reduction `f_X(I) = (P', S')`, `COUNTEREXAMPLE.md` L121–126):**
    Given any total search problem with predicate `R_X : List Bool → Bool` on `{0,1}^{≤ m}`,
    a valid `EoL` reduction target `I₀ : EoLInstance n₀` (`n₀ ≥ 1`, `I₀.valid0`), and
    `k ≥ max (m + 2) n₀`, builds the `(k + 2)`-bit `EoL` instance `ppadLexScanEoL`. -/
def ppadIsSolIndex (m : ℕ) (R_X : List Bool → Bool) (w : ℕ) : Bool :=
  decide (1 ≤ w ∧ w ≤ 2 ^ (m + 1) - 1) && R_X (shortlexDecode w)

def ppadLexScanP (m : ℕ) {n₀ k : ℕ} (hn₀ : 1 ≤ n₀) (hk_n₀ : n₀ ≤ k)
    (R_X : List Bool → Bool) (I₀ : EoLInstance n₀) (x : Fin (2 ^ (k + 2))) :
    Fin (2 ^ (k + 2)) :=
  have hk1 : 1 ≤ k := by omega
  match decodeTri x with
  | (false, false, v) =>
    if hv : v.val = 0 then encodeTri false false (EoLInstance.zero k)
    else encodeTri false true ⟨v.val - 1, by omega⟩
  | (false, true, v) =>
    if v.val = 0 then encodeTri false false (EoLInstance.zero k)
    else if ppadIsSolIndex m R_X v.val then encodeTri false true v
    else encodeTri false false v
  | (true, false, u) =>
    if u.val = 0 then encodeTri false true ⟨2 ^ k - 1, by have := Nat.two_pow_pos k; omega⟩
    else if hu : u.val < 2 ^ n₀ then
      encodeTri true false ⟨(I₀.P ⟨u.val, hu⟩).val,
        lt_of_lt_of_le (I₀.P ⟨u.val, hu⟩).isLt (Nat.pow_le_pow_right (by omega) hk_n₀)⟩
    else encodeTri true false (flipBit0 hk1 u)
  | (true, true, u) => encodeTri true true (flipBit0 hk1 u)

def ppadLexScanS (m : ℕ) {n₀ k : ℕ} (hn₀ : 1 ≤ n₀) (hk_n₀ : n₀ ≤ k)
    (R_X : List Bool → Bool) (I₀ : EoLInstance n₀) (x : Fin (2 ^ (k + 2))) :
    Fin (2 ^ (k + 2)) :=
  have hk1 : 1 ≤ k := by omega
  match decodeTri x with
  | (false, false, v) =>
    if v.val = 0 then encodeTri false true (EoLInstance.zero k)
    else if ppadIsSolIndex m R_X v.val then encodeTri false false v
    else encodeTri false true v
  | (false, true, v) =>
    if v.val = 0 then
      encodeTri false false ⟨1, by have : 2 ≤ 2 ^ k := Nat.le_self_pow (by omega) 2; omega⟩
    else if hlast : v.val + 1 < 2 ^ k then encodeTri false false ⟨v.val + 1, hlast⟩
    else encodeTri true false (EoLInstance.zero k)
  | (true, false, u) =>
    if hu : u.val < 2 ^ n₀ then
      encodeTri true false ⟨(I₀.S ⟨u.val, hu⟩).val,
        lt_of_lt_of_le (I₀.S ⟨u.val, hu⟩).isLt (Nat.pow_le_pow_right (by omega) hk_n₀)⟩
    else encodeTri true false (flipBit0 hk1 u)
  | (true, true, u) => encodeTri true true (flipBit0 hk1 u)

def ppadLexScanEoL (m : ℕ) {n₀ k : ℕ} (hn₀ : 1 ≤ n₀) (hk_n₀ : n₀ ≤ k)
    (R_X : List Bool → Bool) (I₀ : EoLInstance n₀) : EoLInstance (k + 2) where
  P := ppadLexScanP m hn₀ hk_n₀ R_X I₀
  S := ppadLexScanS m hn₀ hk_n₀ R_X I₀

/-- Solution decoder `g_X` for Theorem 2. -/
def ppadGMap {n₀ k : ℕ} (g₀ : Fin (2 ^ n₀) → List Bool) (x : Fin (2 ^ (k + 2))) : List Bool :=
  match decodeTri x with
  | (false, _, v) => shortlexDecode v.val
  | (true, false, u) =>
    if hu : u.val < 2 ^ n₀ then g₀ ⟨u.val, hu⟩ else []
  | (true, true, _) => []

lemma flipBit0_ge_pow {n₀ k : ℕ} (hn₀ : 1 ≤ n₀) (hk_n₀ : n₀ ≤ k) {u : Fin (2 ^ k)}
    (hu : ¬ u.val < 2 ^ n₀) : ¬ (flipBit0 (by omega) u).val < 2 ^ n₀ := by
  have h2 : 2 ∣ 2 ^ n₀ := dvd_pow_self 2 (by omega)
  rcases h2 with ⟨q, hq⟩
  unfold flipBit0
  split_ifs with h <;> dsimp <;> omega

/-- **Theorem 2 (Complete Resolution of Conjecture A for all `X ∈ PPAD`):**
    1. `ppadLexScanEoL` satisfies `valid0`.
    2. Every solution `y` of `ppadLexScanEoL` maps via `ppadGMap` to a valid solution `s` of `X`
       (`R_X s = true ∧ s.length ≤ m`).
    3. The unique path starting at `0` reaches `x* = (0, 0, e(s*))` in exactly `2 * e(s*)` steps
       and outputs `ppadGMap g₀ x* = s*`, where `s*` is the **shortlex-smallest** solution of `X`.
    4. At most `m + 1` adaptive queries to the `NP` prefix oracle compute `e(s*)` (hence `x*` and
       `s*`) in `FP^NP`. -/
theorem theorem2_ppad_lexScan {m n₀ k : ℕ} (hn₀ : 1 ≤ n₀) (hk_m : m + 2 ≤ k) (hk_n₀ : n₀ ≤ k)
    (R_X : List Bool → Bool) (I₀ : EoLInstance n₀) (hv0 : I₀.valid0)
    (g₀ : Fin (2 ^ n₀) → List Bool)
    (hg₀ : ∀ u : Fin (2 ^ n₀), I₀.isSol u → R_X (g₀ u) = true ∧ (g₀ u).length ≤ m) :
    let F := ppadLexScanEoL m hn₀ hk_n₀ R_X I₀
    F.valid0 ∧
    (∀ y : Fin (2 ^ (k + 2)), F.isSol y →
      R_X (ppadGMap g₀ y) = true ∧ (ppadGMap g₀ y).length ≤ m) ∧
    (∃ (sStar : List Bool) (hsLen : sStar.length ≤ m),
      R_X sStar = true ∧
      (∀ s : List Bool, R_X s = true → s.length ≤ m →
        sStar = s ∨ ShortlexLt sStar s) ∧
      let wStar : Fin (2 ^ k) :=
        ⟨shortlexEncode sStar,
          lt_of_lt_of_le (shortlexEncode_lt_pow sStar) (Nat.pow_le_pow_right (by omega) (by omega))⟩
      F.follow (2 * wStar.val) = encodeTri false false wStar ∧
      F.IsPathSink (encodeTri false false wStar) ∧
      ppadGMap g₀ (encodeTri false false wStar) = sStar ∧
      binSearch (prefixOracle (ppadIsSolIndex m R_X)) 1 (2 ^ (m + 1) - 1) (m + 1) = wStar.val) := by
  intro F
  have hk1 : 1 ≤ k := by omega
  have h2k : 2 ≤ 2 ^ k := Nat.le_self_pow (by omega) 2
  have h2n0_le : 2 ^ n₀ ≤ 2 ^ k := Nat.pow_le_pow_right (by omega) hk_n₀
  have h2m1_lt : 2 ^ (m + 1) < 2 ^ k := by
    have : 2 ^ (m + 2) ≤ 2 ^ k := Nat.pow_le_pow_right (by omega) hk_m
    have : 2 ^ (m + 2) = 2 * 2 ^ (m + 1) := by ring
    have := Nat.two_pow_pos (m + 1)
    omega
  -- Helper simp lemmas for `F.P` and `F.S` on `encodeTri`
  have hP_ff : ∀ v : Fin (2 ^ k), F.P (encodeTri false false v) =
      if hv : v.val = 0 then encodeTri false false (EoLInstance.zero k)
      else encodeTri false true ⟨v.val - 1, by omega⟩ := fun v => by
    simp [F, ppadLexScanEoL, ppadLexScanP, decodeTri_encodeTri]
  have hP_ft : ∀ v : Fin (2 ^ k), F.P (encodeTri false true v) =
      if v.val = 0 then encodeTri false false (EoLInstance.zero k)
      else if ppadIsSolIndex m R_X v.val then encodeTri false true v
      else encodeTri false false v := fun v => by
    simp [F, ppadLexScanEoL, ppadLexScanP, decodeTri_encodeTri]
  have hP_tf : ∀ u : Fin (2 ^ k), F.P (encodeTri true false u) =
      if u.val = 0 then encodeTri false true ⟨2 ^ k - 1, by omega⟩
      else if hu : u.val < 2 ^ n₀ then
        encodeTri true false ⟨(I₀.P ⟨u.val, hu⟩).val, lt_of_lt_of_le (I₀.P ⟨u.val, hu⟩).isLt h2n0_le⟩
      else encodeTri true false (flipBit0 hk1 u) := fun u => by
    simp [F, ppadLexScanEoL, ppadLexScanP, decodeTri_encodeTri]
  have hP_tt : ∀ u : Fin (2 ^ k), F.P (encodeTri true true u) =
      encodeTri true true (flipBit0 hk1 u) := fun u => by
    simp [F, ppadLexScanEoL, ppadLexScanP, decodeTri_encodeTri]
  have hS_ff : ∀ v : Fin (2 ^ k), F.S (encodeTri false false v) =
      if v.val = 0 then encodeTri false true (EoLInstance.zero k)
      else if ppadIsSolIndex m R_X v.val then encodeTri false false v
      else encodeTri false true v := fun v => by
    simp [F, ppadLexScanEoL, ppadLexScanS, decodeTri_encodeTri]
  have hS_ft : ∀ v : Fin (2 ^ k), F.S (encodeTri false true v) =
      if v.val = 0 then encodeTri false false ⟨1, by omega⟩
      else if hlast : v.val + 1 < 2 ^ k then encodeTri false false ⟨v.val + 1, hlast⟩
      else encodeTri true false (EoLInstance.zero k) := fun v => by
    simp [F, ppadLexScanEoL, ppadLexScanS, decodeTri_encodeTri]
  have hS_tf : ∀ u : Fin (2 ^ k), F.S (encodeTri true false u) =
      if hu : u.val < 2 ^ n₀ then
        encodeTri true false ⟨(I₀.S ⟨u.val, hu⟩).val, lt_of_lt_of_le (I₀.S ⟨u.val, hu⟩).isLt h2n0_le⟩
      else encodeTri true false (flipBit0 hk1 u) := fun u => by
    simp [F, ppadLexScanEoL, ppadLexScanS, decodeTri_encodeTri]
  have hS_tt : ∀ u : Fin (2 ^ k), F.S (encodeTri true true u) =
      encodeTri true true (flipBit0 hk1 u) := fun u => by
    simp [F, ppadLexScanEoL, ppadLexScanS, decodeTri_encodeTri]

  -- Part 1: `F.valid0`
  have hF_valid0 : F.valid0 := by
    rw [EoLInstance.valid0, ← encodeTri_false_false_zero, hS_ff, if_pos (EoLInstance.zero_val k)]
    exact ⟨by simp [encodeTri_val_eq_zero_iff], by rw [hP_ft, if_pos (EoLInstance.zero_val k)]⟩

  -- Phase 0 degree lemmas
  have hdeg_ff : ∀ v : Fin (2 ^ k), v.val ≠ 0 →
      F.hasIn (encodeTri false false v) ∧
      (F.hasOut (encodeTri false false v) ↔ ppadIsSolIndex m R_X v.val = false) := by
    intro v hv
    constructor
    · refine ⟨by simp [encodeTri_val_eq_zero_iff, hv], ?_⟩
      rw [hP_ff, dif_neg hv, hS_ft]
      by_cases hv1 : v.val = 1
      · have h0 : (⟨v.val - 1, by omega⟩ : Fin (2 ^ k)).val = 0 := by dsimp; omega
        rw [if_pos h0]; congr 1; apply Fin.ext; dsimp; omega
      · have hne0 : (⟨v.val - 1, by omega⟩ : Fin (2 ^ k)).val ≠ 0 := by dsimp; omega
        have hlt : (⟨v.val - 1, by omega⟩ : Fin (2 ^ k)).val + 1 < 2 ^ k := by
          have := v.isLt; dsimp; omega
        simp only [hne0, ↓reduceIte, hlt, ↓reduceDIte]; congr 1; apply Fin.ext; dsimp; omega
    · unfold EoLInstance.hasOut
      rw [hS_ff, if_neg hv]
      cases hidx : ppadIsSolIndex m R_X v.val
      · simp only [Bool.false_eq_true, ↓reduceIte, iff_true]
        refine ⟨by simp [encodeTri_val_eq_zero_iff], ?_⟩
        rw [hP_ft, if_neg hv, hidx]; simp
      · simp only [↓reduceIte, Bool.true_eq_false, iff_false, not_and]
        intro _ hP
        rw [hP_ff, dif_neg hv] at hP
        exact absurd (encodeTri_injective hP).2.1 (by decide)

  have hdeg_ft : ∀ v : Fin (2 ^ k), v.val ≠ 0 →
      (F.hasIn (encodeTri false true v) ↔ ppadIsSolIndex m R_X v.val = false) ∧
      F.hasOut (encodeTri false true v) := by
    intro v hv
    constructor
    · unfold EoLInstance.hasIn
      rw [hP_ft, if_neg hv]
      cases hidx : ppadIsSolIndex m R_X v.val
      · simp only [Bool.false_eq_true, ↓reduceIte, iff_true]
        refine ⟨by simp [encodeTri_val_eq_zero_iff], ?_⟩
        rw [hS_ff, if_neg hv, hidx]; simp
      · simp only [↓reduceIte, Bool.true_eq_false, iff_false, not_and]
        intro _ hS
        rw [hS_ft, if_neg hv] at hS
        split_ifs at hS
        · exact absurd (encodeTri_injective hS).2.1 (by decide)
        · exact absurd (encodeTri_injective hS).1 (by decide)
    · unfold EoLInstance.hasOut
      rw [hS_ft, if_neg hv]
      split_ifs with hlast
      · refine ⟨by simp, ?_⟩
        rw [hP_ff, dif_neg (by dsimp; omega)]
        congr 1
      · refine ⟨by simp, ?_⟩
        rw [hP_tf, if_pos (EoLInstance.zero_val k)]
        congr 1; apply Fin.ext; dsimp; omega

  -- Part 2: Soundness of `ppadGMap` on all solutions of `F`
  have hF_sound : ∀ y : Fin (2 ^ (k + 2)), F.isSol y →
      R_X (ppadGMap g₀ y) = true ∧ (ppadGMap g₀ y).length ≤ m := by
    intro y hy
    have hEq := encodeTri_decodeTri y
    rw [← hEq] at hy ⊢
    generalize decodeTri y = tri at hy ⊢
    rcases tri with ⟨t, b, v⟩
    cases t <;> cases b
    · by_cases hv : v.val = 0
      · exfalso; exact hy.1 (by simp [hv])
      · have ⟨hin, hout⟩ := hdeg_ff v hv
        have hidx : ppadIsSolIndex m R_X v.val = true := by
          have hno : ¬ F.hasOut (encodeTri false false v) := by
            have := hy.2.mp hin; exact this
          cases h : ppadIsSolIndex m R_X v.val
          · exact absurd (hout.mpr h) hno
          · rfl
        simp only [ppadIsSolIndex, Bool.and_eq_true, decide_eq_true_eq] at hidx
        simp only [ppadGMap, decodeTri_encodeTri]
        exact ⟨hidx.2, shortlexDecode_length_le hidx.1.1 hidx.1.2⟩
    · by_cases hv : v.val = 0
      · exfalso
        have hvz : v = EoLInstance.zero k := Fin.ext hv
        subst hvz
        have hin : F.hasIn (encodeTri false true (EoLInstance.zero k)) :=
          ⟨by simp,
           by rw [hP_ft, if_pos (EoLInstance.zero_val k), hS_ff, if_pos (EoLInstance.zero_val k)]⟩
        have hout : F.hasOut (encodeTri false true (EoLInstance.zero k)) := by
          refine ⟨by rw [hS_ft, if_pos (EoLInstance.zero_val k)]; simp, ?_⟩
          rw [hS_ft, if_pos (EoLInstance.zero_val k), hP_ff, dif_neg (by dsimp; omega)]
          congr 1
        exact hy.2.mp hin hout
      · have ⟨hin, hout⟩ := hdeg_ft v hv
        have hidx : ppadIsSolIndex m R_X v.val = true := by
          have hno : ¬ F.hasIn (encodeTri false true v) := fun h => hy.2.mp h hout
          cases h : ppadIsSolIndex m R_X v.val
          · exact absurd (hin.mpr h) hno
          · rfl
        simp only [ppadIsSolIndex, Bool.and_eq_true, decide_eq_true_eq] at hidx
        simp only [ppadGMap, decodeTri_encodeTri]
        exact ⟨hidx.2, shortlexDecode_length_le hidx.1.1 hidx.1.2⟩
    · by_cases hv0' : v.val = 0
      · exfalso
        have hvz : v = EoLInstance.zero k := Fin.ext hv0'
        subst hvz
        have hin : F.hasIn (encodeTri true false (EoLInstance.zero k)) := by
          refine ⟨by simp, ?_⟩
          rw [hP_tf, if_pos (EoLInstance.zero_val k), hS_ft, if_neg (by dsimp; omega), dif_neg (by dsimp; omega)]
        have hout : F.hasOut (encodeTri true false (EoLInstance.zero k)) := by
          have h0_lt : (EoLInstance.zero k).val < 2 ^ n₀ := Nat.two_pow_pos n₀
          refine ⟨by rw [hS_tf, dif_pos h0_lt]; simp, ?_⟩
          rw [hS_tf, dif_pos h0_lt, hP_tf]
          have hS0_ne : (I₀.S (EoLInstance.zero n₀)).val ≠ 0 := hv0.1
          have hS0_lt : (I₀.S (EoLInstance.zero n₀)).val < 2 ^ n₀ := (I₀.S _).isLt
          have heq0 : (⟨(EoLInstance.zero k).val, h0_lt⟩ : Fin (2 ^ n₀)) = EoLInstance.zero n₀ := rfl
          rw [heq0, if_neg (by dsimp; exact hS0_ne), dif_pos (by dsimp; exact hS0_lt)]
          congr 1; apply Fin.ext; dsimp; rw [hv0.2]; rfl
        exact hy.2.mp hin hout
      · by_cases hlt : v.val < 2 ^ n₀
        · have hu_sol : I₀.isSol ⟨v.val, hlt⟩ := by
            have hin_iff : F.hasIn (encodeTri true false v) ↔ I₀.hasIn ⟨v.val, hlt⟩ := by
              unfold EoLInstance.hasIn
              rw [hP_tf, if_neg hv0', dif_pos hlt, hS_tf, dif_pos (by dsimp; exact (I₀.P _).isLt)]
              simp only [ne_eq, encodeTri_val_eq_zero_iff, Bool.true_eq_false, false_and,
                         not_false_eq_true, true_and, hv0']
              constructor
              · intro h
                have hval := congrArg Fin.val (encodeTri_injective h).2.2
                exact Fin.ext hval
              · intro h
                have hval := congrArg Fin.val h
                congr 1; exact Fin.ext hval
            have hout_iff : F.hasOut (encodeTri true false v) ↔ I₀.hasOut ⟨v.val, hlt⟩ := by
              unfold EoLInstance.hasOut
              rw [hS_tf, dif_pos hlt, hP_tf]
              by_cases hSv : (I₀.S ⟨v.val, hlt⟩).val = 0
              · simp only [hSv, ↓reduceIte, ne_eq, not_true_eq_false, false_and, iff_false, not_and]
                intro _ hEq; exact absurd (encodeTri_injective hEq).1 (by decide)
              · simp only [hSv, ↓reduceIte, dif_pos (I₀.S ⟨v.val, hlt⟩).isLt,
                           ne_eq, encodeTri_val_eq_zero_iff, Bool.true_eq_false, false_and,
                           not_false_eq_true, true_and]
                constructor
                · intro h
                  have hval := congrArg Fin.val (encodeTri_injective h).2.2
                  exact Fin.ext hval
                · intro h
                  have hval := congrArg Fin.val h
                  congr 1; exact Fin.ext hval
            refine ⟨hv0', ?_⟩
            rw [← hin_iff, ← hout_iff]
            exact hy.2
          simp only [ppadGMap, decodeTri_encodeTri, dif_pos hlt]
          exact hg₀ ⟨v.val, hlt⟩ hu_sol
        · exfalso
          have hflip := flipBit0_ge_pow hn₀ hk_n₀ hlt
          have hflip_ne0 : (flipBit0 hk1 v).val ≠ 0 := by
            have := Nat.two_pow_pos n₀; omega
          have hin : F.hasIn (encodeTri true false v) := by
            refine ⟨by simp, ?_⟩
            rw [hP_tf, if_neg hv0', dif_neg hlt, hS_tf, dif_neg hflip, flipBit0_involutive]
          have hout : F.hasOut (encodeTri true false v) := by
            refine ⟨by rw [hS_tf, dif_neg hlt]; simp, ?_⟩
            rw [hS_tf, dif_neg hlt, hP_tf, if_neg hflip_ne0, dif_neg hflip, flipBit0_involutive]
          exact hy.2.mp hin hout
    · exfalso
      have hin : F.hasIn (encodeTri true true v) :=
        ⟨by simp, by rw [hP_tt, hS_tt, flipBit0_involutive]⟩
      have hout : F.hasOut (encodeTri true true v) :=
        ⟨by rw [hS_tt]; simp, by rw [hS_tt, hP_tt, flipBit0_involutive]⟩
      exact hy.2.mp hin hout

  -- Part 3 & 4: Existence of shortlex-smallest solution `sStar`, path sink, and `(m+1)`-query binSearch
  have hExSol : ∃ w ∈ Finset.Icc 1 (2 ^ (m + 1) - 1), ppadIsSolIndex m R_X w = true := by
    rcases I₀.exists_sol_of_valid0 hv0 with ⟨u₀, hu₀⟩
    have ⟨hR, hlen⟩ := hg₀ u₀ hu₀
    let w₀ := shortlexEncode (g₀ u₀)
    refine ⟨w₀, Finset.mem_Icc.mpr ⟨shortlexEncode_pos _, shortlexEncode_le_of_length_le hlen⟩, ?_⟩
    simp only [ppadIsSolIndex, Bool.and_eq_true, decide_eq_true_eq]
    exact ⟨⟨shortlexEncode_pos _, shortlexEncode_le_of_length_le hlen⟩,
           by rw [shortlexDecode_encode]; exact hR⟩
  let solIndices : Finset ℕ := (Finset.Icc 1 (2 ^ (m + 1) - 1)).filter (fun w => ppadIsSolIndex m R_X w = true)
  have hsolNE : solIndices.Nonempty := by
    rcases hExSol with ⟨w, hwIcc, hwP⟩
    exact ⟨w, Finset.mem_filter.mpr ⟨hwIcc, hwP⟩⟩
  let wMin : ℕ := solIndices.min' hsolNE
  have hwMin_mem := Finset.mem_filter.mp (Finset.min'_mem solIndices hsolNE)
  have hwMin_icc := Finset.mem_Icc.mp hwMin_mem.1
  have hwMin_sol : ppadIsSolIndex m R_X wMin = true := hwMin_mem.2
  have hwMin_le : ∀ w, 1 ≤ w → w ≤ 2 ^ (m + 1) - 1 → ppadIsSolIndex m R_X w = true → wMin ≤ w :=
    fun w h1 h2 hP => Finset.min'_le solIndices w (Finset.mem_filter.mpr ⟨Finset.mem_Icc.mpr ⟨h1, h2⟩, hP⟩)
  let sStar : List Bool := shortlexDecode wMin
  have hsStar_enc : shortlexEncode sStar = wMin := shortlexEncode_decode wMin hwMin_icc.1
  have hsStar_R : R_X sStar = true := by
    simp only [ppadIsSolIndex, Bool.and_eq_true, decide_eq_true_eq] at hwMin_sol
    exact hwMin_sol.2
  have hsStar_len : sStar.length ≤ m := shortlexDecode_length_le hwMin_icc.1 hwMin_icc.2

  -- Path trace along Phase 0 up to `wMin`
  have hfollow_aux : ∀ t : ℕ, (ht : t < 2 ^ k) →
      (∀ u : ℕ, 1 ≤ u → u < t → ppadIsSolIndex m R_X u = false) →
      F.follow (2 * t) = encodeTri false false ⟨t, ht⟩ := by
    intro t
    induction t with
    | zero =>
      intro _ _
      change EoLInstance.zero (k + 2) = encodeTri false false (EoLInstance.zero k)
      exact (encodeTri_false_false_zero k).symm
    | succ t ih =>
      intro ht1 hno
      have ht : t < 2 ^ k := by omega
      have hprev := ih ht (fun u hu1 hut => hno u hu1 (by omega))
      have h1 : F.follow (2 * t + 1) = encodeTri false true ⟨t, ht⟩ := by
        rw [EoLInstance.follow_succ, hprev]
        apply EoLInstance.step_of_hasArc
        by_cases ht0 : t = 0
        · subst ht0
          refine ⟨by simp, ?_, ?_⟩
          · rw [hS_ff, if_pos rfl]; rfl
          · rw [hP_ft, if_pos rfl]; rfl
        · have hidx : ppadIsSolIndex m R_X t = false := hno t (by omega) (by omega)
          refine ⟨by simp, ?_, ?_⟩
          · rw [hS_ff, if_neg (by dsimp; omega), hidx]; simp
          · rw [hP_ft, if_neg (by dsimp; omega), hidx]; simp
      rw [show 2 * (t + 1) = (2 * t + 1) + 1 by omega, EoLInstance.follow_succ, h1]
      apply EoLInstance.step_of_hasArc
      by_cases ht0 : t = 0
      · subst ht0
        refine ⟨by simp, ?_, ?_⟩
        · rw [hS_ft, if_pos rfl]
        · rw [hP_ff, dif_neg (by dsimp; omega)]; congr 1
      · refine ⟨by simp, ?_, ?_⟩
        · rw [hS_ft, if_neg (by dsimp; omega), dif_pos (by dsimp; omega)]
        · rw [hP_ff, dif_neg (by dsimp; omega)]
          congr 1

  have hno_lt_wMin : ∀ u : ℕ, 1 ≤ u → u < wMin → ppadIsSolIndex m R_X u = false := by
    intro u hu1 hult
    cases h : ppadIsSolIndex m R_X u
    · rfl
    · have hle := hwMin_le u hu1 (by omega) h
      omega

  refine ⟨hF_valid0, hF_sound, sStar, hsStar_len, hsStar_R, ?_, ?_⟩
  · intro s hsR hslen
    have hws_icc1 : 1 ≤ shortlexEncode s := shortlexEncode_pos s
    have hws_icc2 : shortlexEncode s ≤ 2 ^ (m + 1) - 1 := shortlexEncode_le_of_length_le hslen
    have hws_idx : ppadIsSolIndex m R_X (shortlexEncode s) = true := by
      simp only [ppadIsSolIndex, Bool.and_eq_true, decide_eq_true_eq]
      exact ⟨⟨hws_icc1, hws_icc2⟩, by rw [shortlexDecode_encode]; exact hsR⟩
    have hle := hwMin_le (shortlexEncode s) hws_icc1 hws_icc2 hws_idx
    rw [← hsStar_enc] at hle
    rcases eq_or_lt_of_le hle with heq | hlt
    · exact Or.inl (shortlexEncode_injective heq)
    · exact Or.inr ((shortlexEncode_lt_iff sStar s).mp hlt)
  · dsimp only
    let wStar : Fin (2 ^ k) :=
      ⟨shortlexEncode sStar,
        lt_of_lt_of_le (shortlexEncode_lt_pow sStar) (Nat.pow_le_pow_right (by omega) (by omega))⟩
    have hwStar_val : wStar.val = wMin := hsStar_enc
    have hfollow : F.follow (2 * wStar.val) = encodeTri false false wStar := by
      have := hfollow_aux wStar.val wStar.isLt (by rw [hwStar_val]; exact hno_lt_wMin)
      simpa [wStar] using this
    have ⟨hin, hout_iff⟩ := hdeg_ff wStar (by rw [hwStar_val]; omega)
    have hnotOut : ¬ F.hasOut (encodeTri false false wStar) := by
      rw [hout_iff, hwStar_val, hwMin_sol]; simp
    refine ⟨hfollow, ⟨⟨2 * wStar.val, hfollow⟩, hin, hnotOut⟩, ?_, ?_⟩
    · simp [ppadGMap, decodeTri_encodeTri, shortlexDecode_encode]
    · rw [hsStar_enc]
      have hpos_m : 1 ≤ 2 ^ (m + 1) := Nat.two_pow_pos (m + 1)
      exact binSearch_correct le_rfl hwMin_icc.1 hwMin_icc.2 (by omega) ⟨hwMin_sol, hno_lt_wMin⟩

end OpenMath.Goldberg150604882PathFollowing
