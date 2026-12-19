import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic

/-!
# Optimal Exponential `Σ_2^p`-Inapproximability of `BOOLEAN EXPRESSION COMPONENT LENGTH` (`phcom [*AN3]`)

Formalization of `targets/phcom-an3-boolean-component-length/PROOF.md`, resolving the 40-year-old
open nonapproximability problem of K. W. Wagner (*Acta Informatica* 23, 1986) and
M. Schaefer & C. Umans (`phcom [*AN3]`, 2002/2008, p. 18) with **zero external gap lemmas**,
directly from `∃∀-3DNF` (complement of `phcom [L1]`).

## Main Definitions and Theorems Formalized

1. **Primary-source definitions & `Σ_2^p` characterization (§1, §3.1):**
   - `bitMSB`, `valMSB` (with both inverses `bitMSB_valMSB` and `valMSB_bitMSB`),
     `lang` (`L(φ)`), `IsConnected`, `IsComponent`, `optCompLen` (`OPT(φ)`), and `HasCompGe`.
   - `exists_component_card_ge_iff_hasCompGe`, `le_optCompLen_iff_hasCompGe`, `optCompLen_eq_zero_of_empty`,
     `optCompLen_ge_iff_sigma2` (covering `1 ≤ k`, plus `k = 0` and `k > 2^N` clauses, matching
     `PROOF.md` §3.1 against `IsComponent`/`optCompLen`), and `hasCompGe_iff_sigma2` (for all `1 ≤ k`).
   - `valLSB_rev_eq_valMSB` & `optCompLen_lsb_eq_msb` (LSB-first equivalence via variable reversal).
2. **Semantic core (`theorem1_an3_exact_gap`, §3.2–§3.4):**
   For every `m, l ≥ 1`, `ψ : (Fin m → Bool) → (Fin l → Bool) → Bool`, `S₀ ≥ m + l + 2`, and
   `K ≥ 2` (`t = K * S₀`, `N = m + 1 + t + l`), `redFormula m t l ψ` satisfies `OPT(φ) ≥ 1`,
   exact `OPT(φ) = 2^(t + l)` in the YES case, `1 ≤ OPT(φ) ≤ 2^l - 1` in the NO case, and
   `IsEssential` on every variable `j : Fin N`.
3. **Syntactic Boolean formula reduction & exponential gaps (`theorem1_an3_syntactic`, §2, §3.4):**
   - `BoolFormula n` over `{⊤, ⊥, var, ¬, ∧, ∨}` with `eval`, `litCount`, `nodeCount`, `IsNNF`,
     `IsConstFreeNNF`, and explicit `redSyntax m t l ψ` matching `redFormula` with exact literal count
     `redSyntax.litCount = ψ.litCount + 1 + N = (K + 1) * S₀` (`S₀ = ψ.litCount + m + l + 2`),
     `IsComponent (lang N _) {0}`, exact `optCompLen` equalities/bounds, and essentiality of all `N`
     variables.
   - `theorem_epsilon_gap` & `approx_separation_conv1_conv2`: for every `ε ∈ (0, 1)` with
     `K = ⌈1/ε⌉ ≥ 2`, `(1 - ε) * N < (1 - ε) * |φ| < t`,
     `2^((1 - ε) * N) < 2^((1 - ε) * |φ|) < 2^t`, and strict Convention 1 (`OPT/α ≤ A ≤ OPT`) and
     Convention 2 (`OPT ≤ A ≤ α * OPT`) separation for all `1 ≤ α ≤ 2^t`.
   - `theorem_lbit_gap`: for every `ε ∈ (0, 1)` and explicit binary encoding length `encBitLen`
     (with `redSyntax_encBitLen_le` for constant-free NNF `ψ`), existence of `t₀(ε) ≥ 8` with
     `L_bit^(1 - ε) < t` for all `t ≥ t₀(ε)`, plus the sharper `c * (L_bit / log₂ L_bit) < t` bound.
4. **Fixed YES/NO gadgets (§3.4):** `fixed_yes_gadget`, `fixed_no_gadget`, and syntactic
   `yesGadgetFormula` / `noGadgetFormula` (`litCount` `1` and `s`, `optCompLen = 1`, all variables
   essential, and `no_gadget_gap` proving `1 < 2^s / α` for `α = 2^((1 - ε) * s)` and any `0 < α < 2^s`,
   plus `no_gadget_lbit_threshold`).

*Scope note:* Polynomial-time TM computability, `Σ_2^p` membership/completeness of `∃∀-3DNF`, and
Remark 2's DNF-distribution variant are outside the Lean formalization (the reduction applies directly
to arbitrary `BoolFormula (m + l)` and bounds `nodeCount` on `IsConstFreeNNF`, which subsumes 3-DNF).
-/

namespace OpenMath.PhcomAn3BooleanComponentLength

/-! ## Section 1: Binary Encoding, Component Length, and `Σ_2^p` Characterization -/

/-- Extract the `j`-th MSB-first bit of natural number `u < 2^N`: bit `(N - 1 - j)` of `u`. -/
def bitMSB (N : ℕ) (u : ℕ) (j : Fin N) : Bool :=
  (u / 2 ^ (N - 1 - j.val)) % 2 == 1

/-- MSB-first integer value `val_N(v) = ∑_{j=0}^{N-1} v_j * 2^(N - 1 - j)`. -/
def valMSB (N : ℕ) (v : Fin N → Bool) : ℕ :=
  ∑ j : Fin N, (if v j then 1 else 0) * 2 ^ (N - 1 - j.val)

/-- A Boolean function `φ : (Fin N → Bool) → Bool` has a contiguous true interval (`component`)
    of length `≥ k` inside `{0, ..., 2^N - 1}`. -/
def HasCompGe (N : ℕ) (φ : (Fin N → Bool) → Bool) (k : ℕ) : Prop :=
  ∃ a : ℕ, a + k ≤ 2 ^ N ∧ ∀ u : ℕ, a ≤ u → u < a + k → φ (bitMSB N u) = true

/-- Exact `∃∀` interval re-indexing of `HasCompGe` (for all `1 ≤ k`; see `optCompLen_ge_iff_sigma2`
    below for the full primary-source bridge to `IsComponent` and `OPT(φ)`). -/
theorem hasCompGe_iff_sigma2 (N : ℕ) (φ : (Fin N → Bool) → Bool) (k : ℕ) (hk : 1 ≤ k) :
    HasCompGe N φ k ↔
      ∃ a : ℕ, a ≤ 2 ^ N - k ∧ k ≤ 2 ^ N ∧
        ∀ u : ℕ, u < 2 ^ N → a ≤ u → u ≤ a + k - 1 → φ (bitMSB N u) = true := by
  constructor
  · rintro ⟨a, hak, hall⟩
    refine ⟨a, by omega, by omega, fun u _ hau huk => hall u hau (by omega)⟩
  · rintro ⟨a, ha, hkN, hall⟩
    refine ⟨a, by omega, fun u hau huk => hall u (by omega) hau (by omega)⟩

/-- Variable `j : Fin N` is semantically essential for `φ` (nonzero Boolean influence). -/
def IsEssential {N : ℕ} (φ : (Fin N → Bool) → Bool) (j : Fin N) : Prop :=
  ∃ v : Fin N → Bool, φ (Function.update v j (!(v j))) ≠ φ v

/-! ## Section 2: Reduction Formula `φ(x, g, z, y)` and Exact Block Coordinates -/

/-- Unpack an integer `u < 2^(m + 1 + t + l)` into its `(x, g, y)` MSB-first bit fields. -/
def xBits (m t l : ℕ) (u : ℕ) : Fin m → Bool :=
  fun i => bitMSB (m + 1 + t + l) u ⟨i.val, by have := i.isLt; omega⟩

def gBit (m t l : ℕ) (u : ℕ) : Bool :=
  bitMSB (m + 1 + t + l) u ⟨m, by omega⟩

def yBits (m t l : ℕ) (u : ℕ) : Fin l → Bool :=
  fun j => bitMSB (m + 1 + t + l) u ⟨m + 1 + t + j.val, by have := j.isLt; omega⟩

/-- The reduced Boolean formula `φ(x, g, z, y) := (g ∧ ψ(x, y)) ∨ (all inputs false)` on
    `N = m + 1 + t + l` variables (`x_1..x_m, g, z_1..z_t, y_1..y_l`). -/
def redFormula (m t l : ℕ) (ψ : (Fin m → Bool) → (Fin l → Bool) → Bool)
    (v : Fin (m + 1 + t + l) → Bool) : Bool :=
  let xv : Fin m → Bool := fun i => v ⟨i.val, by have := i.isLt; omega⟩
  let gv : Bool := v ⟨m, by omega⟩
  let yv : Fin l → Bool := fun j => v ⟨m + 1 + t + j.val, by have := j.isLt; omega⟩
  (gv && ψ xv yv) || decide (∀ idx : Fin (m + 1 + t + l), v idx = false)

/-! ### Exact Bit-Extraction Lemmas for `u = q * 2^(t + l + 1) + g * 2^(t + l) + z * 2^l + r` -/

lemma bitMSB_zero (N : ℕ) (j : Fin N) : bitMSB N 0 j = false := by
  simp [bitMSB]

/-- If `bitMSB N u j = false` for all `j : Fin N` and `u < 2^N`, then `u = 0`. -/
lemma eq_zero_of_all_bitMSB_false :
    ∀ (N u : ℕ), u < 2 ^ N → (∀ j : Fin N, bitMSB N u j = false) → u = 0 := by
  intro N
  induction N with
  | zero => intro u hu _; simp at hu; exact hu
  | succ N ih =>
    intro u hu hall
    have htop := hall ⟨0, Nat.succ_pos N⟩
    simp only [bitMSB, Nat.sub_zero, Nat.add_sub_cancel, beq_eq_false_iff_ne, ne_eq] at htop
    have hdiv_lt2 : u / 2 ^ N < 2 := by
      have h1 : u < 2 ^ N * 2 := by rw [pow_succ] at hu; exact hu
      exact Nat.div_lt_of_lt_mul (by linarith)
    have hdiv0 : u / 2 ^ N = 0 := by
      interval_cases h : u / 2 ^ N
      · rfl
      · simp at htop
    have hu_lt : u < 2 ^ N := by
      by_contra hge; push Not at hge
      have := Nat.div_pos hge (Nat.two_pow_pos N); omega
    apply ih u hu_lt
    intro j
    have hj := hall ⟨j.val + 1, by have := j.isLt; omega⟩
    simp only [bitMSB] at hj ⊢
    have hexp : N + 1 - 1 - (j.val + 1) = N - 1 - j.val := by omega
    rw [hexp] at hj
    exact hj

/-- `bitMSB` extracts the `g`-bit cleanly: `gBit m t l u = true ↔ (u / 2^(t + l)) % 2 = 1`. -/
lemma gBit_eq_true_iff (m t l u : ℕ) :
    gBit m t l u = true ↔ (u / 2 ^ (t + l)) % 2 = 1 := by
  simp only [gBit, bitMSB, beq_iff_eq]
  have hexp : m + 1 + t + l - 1 - m = t + l := by omega
  rw [hexp]

lemma gBit_eq_false_iff (m t l u : ℕ) :
    gBit m t l u = false ↔ (u / 2 ^ (t + l)) % 2 = 0 := by
  rw [Bool.eq_false_iff, ne_eq, gBit_eq_true_iff]
  omega

/-- Two integers with the same `x`-block `u / 2^(t + l + 1)` have identical `xBits`. -/
lemma xBits_eq_of_div_eq (m t l u₁ u₂ : ℕ)
    (hdiv : u₁ / 2 ^ (t + l + 1) = u₂ / 2 ^ (t + l + 1)) :
    xBits m t l u₁ = xBits m t l u₂ := by
  funext i
  simp only [xBits, bitMSB]
  have hexp : m + 1 + t + l - 1 - i.val = (t + l + 1) + (m - 1 - i.val) := by
    have := i.isLt; omega
  rw [hexp, pow_add, ← Nat.div_div_eq_div_mul, ← Nat.div_div_eq_div_mul, hdiv]

/-- Two integers with the same `y`-suffix `u % 2^l` have identical `yBits`. -/
lemma yBits_eq_of_mod_eq (m t l u₁ u₂ : ℕ) (hmod : u₁ % 2 ^ l = u₂ % 2 ^ l) :
    yBits m t l u₁ = yBits m t l u₂ := by
  funext j
  simp only [yBits, bitMSB]
  have hexp : m + 1 + t + l - 1 - (m + 1 + t + j.val) = l - 1 - j.val := by omega
  rw [hexp]
  have hbit : ∀ u : ℕ, (u / 2 ^ (l - 1 - j.val)) % 2 = ((u % 2 ^ l) / 2 ^ (l - 1 - j.val)) % 2 := by
    intro u
    have hsplit : u = 2 ^ l * (u / 2 ^ l) + u % 2 ^ l := (Nat.div_add_mod u (2 ^ l)).symm
    have hpow : 2 ^ l = 2 ^ (l - 1 - j.val) * (2 * 2 ^ j.val) := by
      have hj := j.isLt
      calc 2 ^ l = 2 ^ ((l - 1 - j.val) + (j.val + 1)) := by congr 1; omega
        _ = 2 ^ (l - 1 - j.val) * 2 ^ (j.val + 1) := pow_add _ _ _
        _ = 2 ^ (l - 1 - j.val) * (2 * 2 ^ j.val) := by rw [pow_succ']
    have hdiv : (2 ^ l * (u / 2 ^ l) + u % 2 ^ l) / 2 ^ (l - 1 - j.val) =
        2 * (2 ^ j.val * (u / 2 ^ l)) + (u % 2 ^ l) / 2 ^ (l - 1 - j.val) := by
      calc (2 ^ l * (u / 2 ^ l) + u % 2 ^ l) / 2 ^ (l - 1 - j.val)
          = (2 ^ (l - 1 - j.val) * (2 * (2 ^ j.val * (u / 2 ^ l))) + u % 2 ^ l) / 2 ^ (l - 1 - j.val) := by
            rw [hpow]; ring_nf
        _ = 2 * (2 ^ j.val * (u / 2 ^ l)) + (u % 2 ^ l) / 2 ^ (l - 1 - j.val) :=
            Nat.mul_add_div (Nat.two_pow_pos _) _ _
    conv_lhs => rw [hsplit]
    rw [hdiv, Nat.mul_add_mod]
  rw [hbit u₁, hbit u₂, hmod]

/-- Exact value of `valMSB` is `< 2^N` and inverts `bitMSB`! -/
lemma valMSB_lt_pow : ∀ (N : ℕ) (v : Fin N → Bool), valMSB N v < 2 ^ N := by
  intro N
  induction N with
  | zero => intro v; simp [valMSB]
  | succ N ih =>
    intro v
    unfold valMSB
    rw [Fin.sum_univ_succ]
    simp only [Fin.val_zero, Nat.sub_zero, Nat.add_sub_cancel, Fin.val_succ]
    have htail : ∑ i : Fin N, (if v i.succ then 1 else 0) * 2 ^ (N - 1 - i.val) < 2 ^ N := by
      simpa [valMSB] using ih (fun i => v i.succ)
    have hsub : ∀ i : Fin N, N - (i.val + 1) = N - 1 - i.val := fun i => by omega
    simp_rw [hsub]
    rw [pow_succ']
    cases v 0
    · simp only [Bool.false_eq_true, ↓reduceIte, zero_mul, zero_add]; omega
    · simp only [↓reduceIte, one_mul]; omega

lemma bitMSB_valMSB : ∀ (N : ℕ) (v : Fin N → Bool), bitMSB N (valMSB N v) = v := by
  intro N
  induction N with
  | zero => intro v; funext i; exact Fin.elim0 i
  | succ N ih =>
    intro v
    have hval_split : valMSB (N + 1) v =
        (if v 0 then 1 else 0) * 2 ^ N + valMSB N (fun i => v i.succ) := by
      unfold valMSB
      rw [Fin.sum_univ_succ]
      simp only [Fin.val_zero, Nat.sub_zero, Nat.add_sub_cancel, Fin.val_succ]
      congr 1
      refine Finset.sum_congr rfl fun i _ => ?_
      have : N - (i.val + 1) = N - 1 - i.val := by omega
      rw [this]
    have htail_lt : valMSB N (fun i => v i.succ) < 2 ^ N := valMSB_lt_pow N _
    funext j
    refine Fin.cases ?_ (fun i => ?_) j
    · simp only [bitMSB, Fin.val_zero, Nat.sub_zero, Nat.add_sub_cancel, hval_split]
      rw [mul_comm, Nat.mul_add_div (Nat.two_pow_pos N), Nat.div_eq_of_lt htail_lt, add_zero]
      cases v 0 <;> simp
    · have hih := congrFun (ih (fun k => v k.succ)) i
      simp only [bitMSB, Fin.val_succ] at hih ⊢
      have hexp : N + 1 - 1 - (i.val + 1) = N - 1 - i.val := by omega
      rw [hexp, hval_split]
      have hpow : 2 ^ N = 2 ^ (N - 1 - i.val) * (2 * 2 ^ i.val) := by
        have hi := i.isLt
        calc 2 ^ N = 2 ^ ((N - 1 - i.val) + (i.val + 1)) := by congr 1; omega
          _ = 2 ^ (N - 1 - i.val) * 2 ^ (i.val + 1) := pow_add _ _ _
          _ = 2 ^ (N - 1 - i.val) * (2 * 2 ^ i.val) := by rw [pow_succ']
      rw [hpow, show (if v 0 then 1 else 0) * (2 ^ (N - 1 - i.val) * (2 * 2 ^ i.val)) =
            2 ^ (N - 1 - i.val) * (2 * ((if v 0 then 1 else 0) * 2 ^ i.val)) by ring,
          Nat.mul_add_div (Nat.two_pow_pos _), Nat.mul_add_mod]
      exact hih

/-- Helper: `xBits` of `valMSB m x * 2^(t + l + 1) + r` (with `r < 2^(t + l + 1)`) equals `x`. -/
lemma xBits_of_block (m t l : ℕ) (x : Fin m → Bool) (r : ℕ) (hr : r < 2 ^ (t + l + 1)) :
    xBits m t l (valMSB m x * 2 ^ (t + l + 1) + r) = x := by
  funext i
  simp only [xBits, bitMSB]
  have hexp : m + 1 + t + l - 1 - i.val = (t + l + 1) + (m - 1 - i.val) := by
    have := i.isLt; omega
  rw [hexp, pow_add 2 (t + l + 1) (m - 1 - i.val), ← Nat.div_div_eq_div_mul,
      mul_comm (valMSB m x), Nat.mul_add_div (Nat.two_pow_pos _),
      Nat.div_eq_of_lt hr, add_zero]
  exact congrFun (bitMSB_valMSB m x) i

/-- Helper: `yBits` of `q * 2^l + valMSB l y` equals `y`. -/
lemma yBits_of_suffix (m t l q : ℕ) (y : Fin l → Bool) :
    yBits m t l (q * 2 ^ l + valMSB l y) = y := by
  have hmod : (q * 2 ^ l + valMSB l y) % 2 ^ l = valMSB l y % 2 ^ l := by
    rw [mul_comm, Nat.mul_add_mod]
  rw [yBits_eq_of_mod_eq m t l _ (valMSB l y) hmod]
  funext j
  simp only [yBits, bitMSB]
  have hexp : m + 1 + t + l - 1 - (m + 1 + t + j.val) = l - 1 - j.val := by omega
  rw [hexp]
  exact congrFun (bitMSB_valMSB l y) j

/-! ## Section 3: Main Theorem — Exact Component Lengths, Essentiality, and Exponential Gap -/

/-- **Main Theorem (`targets/phcom-an3-boolean-component-length`, Theorem 1):**
    For every `m, l ≥ 1`, every `ψ : (Fin m → Bool) → (Fin l → Bool) → Bool`, every `S₀ ≥ m + l + 2`
    (with `S₀ = |ψ| + m + l + 2`), and every integer `K ≥ 2` (`t = K * S₀`, `N = m + 1 + t + l`):
    1. `HasCompGe N φ 1` always holds (`OPT(φ) ≥ 1`).
    2. **YES case:** `(∃ x, ∀ y, ψ x y = true) → HasCompGe N φ (2^(t + l)) ∧ ¬ HasCompGe N φ (2^(t + l) + 1)`.
    3. **NO case:** `(∀ x, ∃ y, ψ x y = false) → ¬ HasCompGe N φ (2^l)` (i.e. `OPT(φ) ≤ 2^l - 1`).
    4. **Semantic essentiality:** every single variable `j : Fin N` is semantically essential for `φ`.
    5. **Exact exponential gap inequalities:** with `φSize := S₀ + t = (K + 1) * S₀`:
       `N < φSize`, `K * φSize = (K + 1) * t`, and `2 ^ t * (2 ^ l - 1) < 2 ^ (t + l)`. -/
theorem theorem1_an3_exact_gap {m l S₀ K : ℕ}
    (hm : 1 ≤ m) (hl : 1 ≤ l) (hS₀ : m + l + 2 ≤ S₀) (hK : 2 ≤ K)
    (ψ : (Fin m → Bool) → (Fin l → Bool) → Bool) :
    let t := K * S₀
    let N := m + 1 + t + l
    let φ := redFormula m t l ψ
    let φSize := S₀ + t
    HasCompGe N φ 1 ∧
    ((∃ x : Fin m → Bool, ∀ y : Fin l → Bool, ψ x y = true) →
      HasCompGe N φ (2 ^ (t + l)) ∧ ¬ HasCompGe N φ (2 ^ (t + l) + 1)) ∧
    ((∀ x : Fin m → Bool, ∃ y : Fin l → Bool, ψ x y = false) →
      ¬ HasCompGe N φ (2 ^ l)) ∧
    (∀ j : Fin N, IsEssential φ j) ∧
    (N < φSize ∧ K * φSize = (K + 1) * t ∧ 2 ^ t * (2 ^ l - 1) < 2 ^ (t + l)) := by
  intro t N φ φSize
  have ht8 : 8 ≤ t := by dsimp [t]; nlinarith
  have hphi_zero : φ (bitMSB N 0) = true := by
    simp [φ, redFormula, bitMSB_zero]
  have hphi_g0 : ∀ u : ℕ, u < 2 ^ N → gBit m t l u = false →
      φ (bitMSB N u) = true → u = 0 := by
    intro u hu hg0 htrue
    simp only [φ, redFormula, Bool.or_eq_true, Bool.and_eq_true, decide_eq_true_eq] at htrue
    rcases htrue with ⟨hg1, _⟩ | hall0
    · dsimp [gBit] at hg0; rw [hg0] at hg1; cases hg1
    · exact eq_zero_of_all_bitMSB_false N u hu hall0
  have hge1 : HasCompGe N φ 1 := by
    refine ⟨0, Nat.one_le_two_pow, fun u h0 h1 => ?_⟩
    have : u = 0 := by omega
    subst this; exact hphi_zero
  have hno_gt : ¬ HasCompGe N φ (2 ^ (t + l) + 1) := by
    rintro ⟨a, haN, hall⟩
    have hpow_ge2 : 2 ≤ 2 ^ (t + l) := by
      calc 2 = 2 ^ 1 := by norm_num
        _ ≤ 2 ^ (t + l) := Nat.pow_le_pow_right (by omega) (by omega)
    set B := 2 ^ (t + l)
    by_cases hpar : (a / B) % 2 = 0
    · by_cases ha0 : a = 0
      · have hg0 : gBit m t l 1 = false := by
          rw [gBit_eq_false_iff, Nat.div_eq_of_lt (by omega : 1 < B)]
        have h1 := hphi_g0 1 (by omega) hg0 (hall 1 (by omega) (by omega))
        omega
      · have hg0 : gBit m t l a = false := by
          rw [gBit_eq_false_iff]; exact hpar
        exact ha0 (hphi_g0 a (by omega) hg0 (hall a le_rfl (by omega)))
    · let u := (a / B + 1) * B
      have hdm := Nat.div_add_mod a B
      have hmod_lt : a % B < B := Nat.mod_lt a (Nat.two_pow_pos _)
      have hu_expand : u = B * (a / B) + B := by dsimp [u]; ring
      have hau : a ≤ u := by omega
      have hu_le : u < a + B + 1 := by omega
      have hupos : 0 < u := by omega
      have hg0 : gBit m t l u = false := by
        rw [gBit_eq_false_iff]
        dsimp [u]
        rw [Nat.mul_div_cancel _ (Nat.two_pow_pos _)]
        omega
      have hu0 := hphi_g0 u (by omega) hg0 (hall u hau hu_le)
      omega
  have hYES : (∃ x : Fin m → Bool, ∀ y : Fin l → Bool, ψ x y = true) →
      HasCompGe N φ (2 ^ (t + l)) ∧ ¬ HasCompGe N φ (2 ^ (t + l) + 1) := by
    rintro ⟨xStar, hxStar⟩
    refine ⟨?_, hno_gt⟩
    let a := valMSB m xStar * 2 ^ (t + l + 1) + 2 ^ (t + l)
    have hval_lt : valMSB m xStar < 2 ^ m := valMSB_lt_pow m xStar
    have haN : a + 2 ^ (t + l) ≤ 2 ^ N := by
      have h1 : a + 2 ^ (t + l) = (valMSB m xStar + 1) * 2 ^ (t + l + 1) := by
        dsimp [a]; rw [pow_succ]; ring
      have h2 : 2 ^ N = 2 ^ m * 2 ^ (t + l + 1) := by
        dsimp [N]; rw [← pow_add]; congr 1; omega
      rw [h1, h2]
      exact Nat.mul_le_mul_right _ hval_lt
    refine ⟨a, haN, fun u hau hu_lt => ?_⟩
    set r := u - valMSB m xStar * 2 ^ (t + l + 1)
    have hr_lo : 2 ^ (t + l) ≤ r := by dsimp [r, a] at *; omega
    have hr_hi : r < 2 ^ (t + l + 1) := by
      have : 2 ^ (t + l + 1) = 2 ^ (t + l) + 2 ^ (t + l) := by rw [pow_succ]; ring
      dsimp [r, a] at *; omega
    have hu_eq : u = valMSB m xStar * 2 ^ (t + l + 1) + r := by dsimp [r, a] at *; omega
    have hx_eq : xBits m t l u = xStar := by
      rw [hu_eq]; exact xBits_of_block m t l xStar r hr_hi
    have hg_eq : gBit m t l u = true := by
      rw [gBit_eq_true_iff, hu_eq, show 2 ^ (t + l + 1) = 2 ^ (t + l) * 2 by rw [pow_succ],
          show valMSB m xStar * (2 ^ (t + l) * 2) = 2 ^ (t + l) * (2 * valMSB m xStar) by ring,
          Nat.mul_add_div (Nat.two_pow_pos _), Nat.mul_add_mod]
      have hrdiv : r / 2 ^ (t + l) = 1 := by
        have h2 : 2 ^ (t + l + 1) = 2 * 2 ^ (t + l) := by rw [pow_succ']
        have hlt2 : r / 2 ^ (t + l) < 2 := Nat.div_lt_of_lt_mul (by omega)
        have hge1 : 1 ≤ r / 2 ^ (t + l) := Nat.div_pos hr_lo (Nat.two_pow_pos _)
        omega
      rw [hrdiv]
    simp only [φ, redFormula, Bool.or_eq_true, Bool.and_eq_true]
    left
    refine ⟨hg_eq, ?_⟩
    change ψ (xBits m t l u) (yBits m t l u) = true
    rw [hx_eq]; exact hxStar _
  have hNO : (∀ x : Fin m → Bool, ∃ y : Fin l → Bool, ψ x y = false) →
      ¬ HasCompGe N φ (2 ^ l) := by
    rintro hno ⟨a, haN, hall⟩
    by_cases hex_g0 : ∃ u : ℕ, a ≤ u ∧ u < a + 2 ^ l ∧ 0 < u ∧ gBit m t l u = false
    · rcases hex_g0 with ⟨u, hau, hu_lt, hupos, hg0⟩
      have := hphi_g0 u (by omega) hg0 (hall u hau hu_lt)
      omega
    · have ha_pos : 0 < a := by
        by_contra ha0; push Not at ha0
        have ha_eq : a = 0 := by omega
        have h2l : 2 ≤ 2 ^ l := by
          calc 2 = 2 ^ 1 := by norm_num
            _ ≤ 2 ^ l := Nat.pow_le_pow_right (by omega) hl
        have h2tl : 1 < 2 ^ (t + l) := by
          have : 2 ≤ 2 ^ (t + l) := by
            calc 2 = 2 ^ 1 := by norm_num
              _ ≤ 2 ^ (t + l) := Nat.pow_le_pow_right (by omega) (by omega)
          omega
        have hg1 : gBit m t l 1 = false := by
          rw [gBit_eq_false_iff, Nat.div_eq_of_lt h2tl]
        exact hex_g0 ⟨1, by omega, by omega, by omega, hg1⟩
      have hall_g1 : ∀ u : ℕ, a ≤ u → u < a + 2 ^ l → gBit m t l u = true := by
        intro u hau hu_lt
        by_contra hnot
        have hg0 : gBit m t l u = false := by cases h : gBit m t l u <;> simp_all
        exact hex_g0 ⟨u, hau, hu_lt, by omega, hg0⟩
      have hsame_x : ∀ u : ℕ, a ≤ u → u < a + 2 ^ l →
          u / 2 ^ (t + l + 1) = a / 2 ^ (t + l + 1) := by
        intro u hau hu_lt
        by_contra hneq
        have hge : a / 2 ^ (t + l + 1) + 1 ≤ u / 2 ^ (t + l + 1) := by
          have := Nat.div_le_div_right (c := 2 ^ (t + l + 1)) hau; omega
        let bnd := (a / 2 ^ (t + l + 1) + 1) * 2 ^ (t + l + 1)
        have ha_le_bnd : a ≤ bnd := by
          have hdm := Nat.div_add_mod a (2 ^ (t + l + 1))
          have hmlt := Nat.mod_lt a (Nat.two_pow_pos (t + l + 1))
          have hmul : bnd = 2 ^ (t + l + 1) * (a / 2 ^ (t + l + 1)) + 2 ^ (t + l + 1) := by
            dsimp [bnd]; ring
          omega
        have hbnd_le_u : bnd ≤ u := by
          have hdm := Nat.div_add_mod u (2 ^ (t + l + 1))
          have hle1 : bnd ≤ 2 ^ (t + l + 1) * (u / 2 ^ (t + l + 1)) := by
            rw [mul_comm]; exact Nat.mul_le_mul_right _ hge
          omega
        have hg1 := hall_g1 bnd ha_le_bnd (by omega)
        rw [gBit_eq_true_iff] at hg1
        dsimp [bnd] at hg1
        rw [show 2 ^ (t + l + 1) = 2 * 2 ^ (t + l) by rw [pow_succ'],
            show (a / (2 * 2 ^ (t + l)) + 1) * (2 * 2 ^ (t + l)) =
                 ((a / (2 * 2 ^ (t + l)) + 1) * 2) * 2 ^ (t + l) by ring,
            Nat.mul_div_cancel _ (Nat.two_pow_pos _), Nat.mul_mod_left] at hg1
        omega
      let x := xBits m t l a
      rcases hno x with ⟨yx, hyx⟩
      let r := valMSB l yx
      have hr_lt : r < 2 ^ l := valMSB_lt_pow l yx
      let d := (r + 2 ^ l - a % 2 ^ l) % 2 ^ l
      have hd_lt : d < 2 ^ l := Nat.mod_lt _ (Nat.two_pow_pos l)
      let uStar := a + d
      have hu_mod : uStar % 2 ^ l = r := by
        dsimp [uStar, d]
        have hmlt : a % 2 ^ l < 2 ^ l := Nat.mod_lt _ (Nat.two_pow_pos l)
        rw [Nat.add_mod_mod, Nat.add_mod,
            show (a % 2 ^ l + (r + 2 ^ l - a % 2 ^ l) % 2 ^ l) % 2 ^ l =
                 (a % 2 ^ l + (r + 2 ^ l - a % 2 ^ l)) % 2 ^ l by rw [Nat.add_mod_mod],
            show a % 2 ^ l + (r + 2 ^ l - a % 2 ^ l) = r + 2 ^ l by omega,
            Nat.add_mod_right, Nat.mod_eq_of_lt hr_lt]
      have hxStar : xBits m t l uStar = x :=
        xBits_eq_of_div_eq m t l uStar a (hsame_x uStar (by omega) (by omega))
      have hyStar : yBits m t l uStar = yx := by
        have h2 : uStar % 2 ^ l = (0 * 2 ^ l + valMSB l yx) % 2 ^ l := by
          rw [hu_mod, zero_mul, zero_add, Nat.mod_eq_of_lt hr_lt]
        rw [yBits_eq_of_mod_eq m t l uStar (0 * 2 ^ l + valMSB l yx) h2]
        exact yBits_of_suffix m t l 0 yx
      have htrue := hall uStar (by omega) (by omega)
      simp only [φ, redFormula, Bool.or_eq_true, Bool.and_eq_true, decide_eq_true_eq] at htrue
      rcases htrue with ⟨_, hψ⟩ | hall0
      · change ψ (xBits m t l uStar) (yBits m t l uStar) = true at hψ
        rw [hxStar, hyStar, hyx] at hψ; cases hψ
      · have := eq_zero_of_all_bitMSB_false N uStar (by omega) hall0
        omega
  have hess : ∀ j : Fin N, IsEssential φ j := by
    intro j
    by_cases hj : j.val = m
    · have hj_eq : j = ⟨m, by omega⟩ := Fin.ext hj
      rw [hj_eq]
      cases hψ0 : ψ (fun _ => false) (fun _ => false)
      · refine ⟨fun _ => false, ?_⟩
        simp only [φ, redFormula, Function.update_self, Bool.not_false, Bool.true_and,
                   Bool.false_and, Bool.false_or, ne_eq]
        have hnotall : ¬ ∀ idx : Fin (m + 1 + t + l),
            Function.update (fun _ : Fin (m + 1 + t + l) => false) ⟨m, by omega⟩ true idx = false := by
          intro h; have := h ⟨m, by omega⟩; simp at this
        have hx0 : (fun i : Fin m => Function.update (fun _ : Fin (m + 1 + t + l) => false) ⟨m, by omega⟩ true
            ⟨i.val, by have := i.isLt; omega⟩) = fun _ => false := by
          funext i; rw [Function.update_of_ne (by intro h; have := congrArg Fin.val h; dsimp at this; have := i.isLt; omega)]
        have hy0 : (fun k : Fin l => Function.update (fun _ : Fin (m + 1 + t + l) => false) ⟨m, by omega⟩ true
            ⟨m + 1 + t + k.val, by have := k.isLt; omega⟩) = fun _ => false := by
          funext k; rw [Function.update_of_ne (by intro h; have := congrArg Fin.val h; dsimp at this; omega)]
        rw [hx0, hy0, hψ0, decide_eq_false hnotall]; simp
      · let v1 : Fin (m + 1 + t + l) → Bool := fun idx => decide (m + 1 ≤ idx.val ∧ idx.val < m + 1 + t)
        refine ⟨v1, ?_⟩
        have hgv1 : v1 ⟨m, by omega⟩ = false := by simp [v1]
        have hnotall1 : ¬ ∀ idx : Fin (m + 1 + t + l), v1 idx = false := by
          intro h; have := h ⟨m + 1, by omega⟩; simp [v1] at this; omega
        have hxv1 : (fun i : Fin m => Function.update v1 ⟨m, by omega⟩ true
            ⟨i.val, by have := i.isLt; omega⟩) = fun _ => false := by
          funext i
          rw [Function.update_of_ne (by intro h; have := congrArg Fin.val h; dsimp at this; have := i.isLt; omega)]
          simp [v1]
        have hyv1 : (fun k : Fin l => Function.update v1 ⟨m, by omega⟩ true
            ⟨m + 1 + t + k.val, by have := k.isLt; omega⟩) = fun _ => false := by
          funext k
          rw [Function.update_of_ne (by intro h; have := congrArg Fin.val h; dsimp at this; omega)]
          simp [v1]
        simp only [φ, redFormula, hgv1, Bool.not_false, Function.update_self, Bool.true_and,
                   Bool.false_and, Bool.false_or, decide_eq_false hnotall1, hxv1, hyv1, hψ0,
                   Bool.true_or, ne_eq, Bool.true_eq_false, not_false_eq_true]
    · refine ⟨fun _ => false, ?_⟩
      have hne_g : (⟨m, by omega⟩ : Fin (m + 1 + t + l)) ≠ j := fun h => hj (congrArg Fin.val h).symm
      have hnotall : ¬ ∀ idx : Fin (m + 1 + t + l),
          Function.update (fun _ : Fin (m + 1 + t + l) => false) j true idx = false := by
        intro h; have := h j; simp at this
      simp only [φ, redFormula, Function.update_of_ne hne_g, Bool.not_false,
                 Bool.false_and, Bool.false_or]
      rw [decide_eq_false hnotall]
      simp
  have hgap : N < φSize ∧ K * φSize = (K + 1) * t ∧ 2 ^ t * (2 ^ l - 1) < 2 ^ (t + l) := by
    refine ⟨by dsimp [N, φSize, t]; omega, by dsimp [φSize, t]; ring, ?_⟩
    have h2l : 1 ≤ 2 ^ l := Nat.one_le_two_pow
    have hmul : 2 ^ t * (2 ^ l - 1) + 2 ^ t = 2 ^ (t + l) := by
      zify [h2l]; rw [pow_add]; ring
    have hpos : 0 < 2 ^ t := Nat.two_pow_pos t
    omega
  exact ⟨hge1, hYES, hNO, hess, hgap⟩

/-! ## Section 4: Small-Instance Fixed YES/NO Gadgets (§3.4) -/

/-- Fixed YES gadget `φ_YES(v₀) = v₀` (`N = 1`, `OPT = 1`, variable `0` essential). -/
lemma fixed_yes_gadget :
    let φ : (Fin 1 → Bool) → Bool := fun v => v 0
    HasCompGe 1 φ 1 ∧ ¬ HasCompGe 1 φ 2 ∧ IsEssential φ 0 := by
  intro φ
  refine ⟨⟨1, by norm_num, fun u h1 h2 => ?_⟩, ?_, ⟨fun _ => false, by simp [φ]⟩⟩
  · have : u = 1 := by omega
    subst this; simp [φ, bitMSB]
  · rintro ⟨a, ha, hall⟩
    have ha0 : a = 0 := by omega
    subst ha0
    have h0 := hall 0 le_rfl (by omega)
    simp [φ, bitMSB] at h0

/-- Fixed NO gadget `φ_NO(x₁, ..., x_s) = ⋀_{j=1}^s ¬x_j` (`OPT = 1`, all `s` variables essential). -/
lemma fixed_no_gadget (s : ℕ) (_hs : 2 ≤ s := by omega) :
    let φ : (Fin s → Bool) → Bool := fun v => decide (∀ j : Fin s, v j = false)
    HasCompGe s φ 1 ∧ ¬ HasCompGe s φ 2 ∧ ∀ j : Fin s, IsEssential φ j := by
  intro φ
  refine ⟨⟨0, Nat.one_le_two_pow, fun u h0 h1 => ?_⟩, ?_, fun j => ?_⟩
  · have : u = 0 := by omega
    subst this; simp [φ, bitMSB_zero]
  · rintro ⟨a, ha, hall⟩
    have h1 := hall (a + 1) (by omega) (by omega)
    simp only [φ, decide_eq_true_eq] at h1
    have := eq_zero_of_all_bitMSB_false s (a + 1) (by omega) h1
    omega
  · refine ⟨fun _ => false, ?_⟩
    have hnot : ¬ ∀ idx : Fin s, Function.update (fun _ : Fin s => false) j true idx = false := by
      intro h; have := h j; simp at this
    simp [φ, decide_eq_false hnot]

/-! ## Section 5: Primary-Source `L(φ)`, `IsConnected`, `IsComponent`, `OPT`, and LSB-First Bridge -/

/-- Right inverse `valMSB N (bitMSB N u) = u` for all `u < 2^N`. -/
lemma valMSB_bitMSB : ∀ (N u : ℕ), u < 2 ^ N → valMSB N (bitMSB N u) = u := by
  intro N
  induction N with
  | zero => intro u hu; simp only [pow_zero] at hu; simp [valMSB]; omega
  | succ N ih =>
    intro u hu
    have hval_split : valMSB (N + 1) (bitMSB (N + 1) u) =
        (if bitMSB (N + 1) u 0 then 1 else 0) * 2 ^ N +
          valMSB N (fun i => bitMSB (N + 1) u i.succ) := by
      unfold valMSB
      rw [Fin.sum_univ_succ]
      simp only [Fin.val_zero, Nat.sub_zero, Nat.add_sub_cancel, Fin.val_succ]
      congr 1
      refine Finset.sum_congr rfl fun i _ => ?_
      have : N - (i.val + 1) = N - 1 - i.val := by omega
      rw [this]
    have htop : (if bitMSB (N + 1) u 0 then 1 else 0) = u / 2 ^ N := by
      have hlt2 : u / 2 ^ N < 2 := by
        rw [pow_succ] at hu; exact Nat.div_lt_of_lt_mul hu
      simp only [bitMSB, Fin.val_zero, Nat.sub_zero, Nat.add_sub_cancel]
      interval_cases h : u / 2 ^ N <;> simp
    have htail_eq : (fun i : Fin N => bitMSB (N + 1) u i.succ) = bitMSB N (u % 2 ^ N) := by
      funext i
      simp only [bitMSB, Fin.val_succ]
      have hexp : N + 1 - 1 - (i.val + 1) = N - 1 - i.val := by omega
      rw [hexp]
      congr 1
      have hsplit : u = 2 ^ N * (u / 2 ^ N) + u % 2 ^ N := (Nat.div_add_mod u (2 ^ N)).symm
      have hpow : 2 ^ N = 2 ^ (N - 1 - i.val) * (2 * 2 ^ i.val) := by
        have hi := i.isLt
        calc 2 ^ N = 2 ^ ((N - 1 - i.val) + (i.val + 1)) := by congr 1; omega
          _ = 2 ^ (N - 1 - i.val) * 2 ^ (i.val + 1) := pow_add _ _ _
          _ = 2 ^ (N - 1 - i.val) * (2 * 2 ^ i.val) := by rw [pow_succ']
      conv_lhs => rw [hsplit]
      rw [show 2 ^ N * (u / 2 ^ N) + u % 2 ^ N =
            2 ^ (N - 1 - i.val) * (2 * (2 ^ i.val * (u / 2 ^ N))) + u % 2 ^ N by rw [hpow]; ring,
          Nat.mul_add_div (Nat.two_pow_pos _), Nat.mul_add_mod]
    rw [hval_split, htop, htail_eq, ih (u % 2 ^ N) (Nat.mod_lt u (Nat.two_pow_pos N)), mul_comm,
        Nat.div_add_mod]

/-- Integer language `L(φ) = { val_N(v) | φ(v) = true } ⊆ {0, ..., 2^N - 1}` (`phcom [*AN3]`). -/
def lang (N : ℕ) (φ : (Fin N → Bool) → Bool) : Finset ℕ :=
  (Finset.univ.filter (fun v => φ v = true)).image (valMSB N)

lemma mem_lang_iff (N : ℕ) (φ : (Fin N → Bool) → Bool) (u : ℕ) :
    u ∈ lang N φ ↔ u < 2 ^ N ∧ φ (bitMSB N u) = true := by
  constructor
  · intro h
    rcases Finset.mem_image.mp h with ⟨v, hv, rfl⟩
    exact ⟨valMSB_lt_pow N v, by rw [bitMSB_valMSB]; exact (Finset.mem_filter.mp hv).2⟩
  · rintro ⟨hu, hφ⟩
    exact Finset.mem_image.mpr
      ⟨bitMSB N u, Finset.mem_filter.mpr ⟨Finset.mem_univ _, hφ⟩, valMSB_bitMSB N u hu⟩

/-- A finite set `S ⊆ ℕ` is connected (a contiguous integer interval) iff it has no gaps. -/
def IsConnected (S : Finset ℕ) : Prop :=
  ∀ x ∈ S, ∀ z ∈ S, ∀ y : ℕ, x < y → y < z → y ∈ S

/-- A component of `L` is a maximal connected subset of `L` (`phcom [*AN3]`). -/
def IsComponent (L S : Finset ℕ) : Prop :=
  S ⊆ L ∧ IsConnected S ∧ ∀ T : Finset ℕ, S ⊆ T → T ⊆ L → IsConnected T → T = S

/-- Computable Boolean counterparts of `IsConnected` and `IsComponent` on `Finset ℕ`. -/
def isConnectedB (S : Finset ℕ) : Bool :=
  decide (∀ x ∈ S, ∀ z ∈ S, ∀ y ∈ Finset.Ioo x z, y ∈ S)

lemma isConnectedB_eq_true (S : Finset ℕ) : isConnectedB S = true ↔ IsConnected S := by
  simp only [isConnectedB, decide_eq_true_eq, Finset.mem_Ioo, IsConnected, and_imp]

def isComponentB (L S : Finset ℕ) : Bool :=
  decide (S ⊆ L) && isConnectedB S &&
    decide (∀ T ∈ L.powerset, S ⊆ T → isConnectedB T = true → T = S)

lemma isComponentB_eq_true (L S : Finset ℕ) : isComponentB L S = true ↔ IsComponent L S := by
  simp only [isComponentB, Bool.and_eq_true, decide_eq_true_eq, isConnectedB_eq_true,
    Finset.mem_powerset, IsComponent]
  constructor
  · rintro ⟨⟨h1, h2⟩, h3⟩; exact ⟨h1, h2, fun T hST hTL hTc => h3 T hTL hST hTc⟩
  · rintro ⟨h1, h2, h3⟩; exact ⟨⟨h1, h2⟩, fun T hTL hST hTc => h3 T hST hTL hTc⟩

/-- Maximum component length `OPT(φ) := max { |I| : I is a component of L(φ) }` (`0` if `L(φ) = ∅`). -/
def optCompLen (N : ℕ) (φ : (Fin N → Bool) → Bool) : ℕ :=
  ((lang N φ).powerset.filter (fun S => isComponentB (lang N φ) S = true)).sup Finset.card

lemma optCompLen_eq_zero_of_empty (N : ℕ) (φ : (Fin N → Bool) → Bool) (h : lang N φ = ∅) :
    optCompLen N φ = 0 := by
  unfold optCompLen; rw [h]; decide

lemma hasCompGe_mono (N : ℕ) (φ : (Fin N → Bool) → Bool) {k₁ k₂ : ℕ}
    (hle : k₁ ≤ k₂) (h : HasCompGe N φ k₂) : HasCompGe N φ k₁ := by
  rcases h with ⟨a, hak, hall⟩
  exact ⟨a, by omega, fun u hau huk => hall u hau (by omega)⟩

lemma exists_component_containing {L S : Finset ℕ} (hSL : S ⊆ L) (hSc : IsConnected S) :
    ∃ C : Finset ℕ, S ⊆ C ∧ IsComponent L C := by
  let cands : Finset (Finset ℕ) :=
    L.powerset.filter (fun T => S ⊆ T ∧ isConnectedB T = true)
  have hS_mem : S ∈ cands :=
    Finset.mem_filter.mpr ⟨Finset.mem_powerset.mpr hSL, hSc |> fun h =>
      ⟨Finset.Subset.rfl, (isConnectedB_eq_true S).mpr h⟩⟩
  rcases Finset.exists_max_image cands Finset.card ⟨S, hS_mem⟩ with ⟨C, hCm, hCmax⟩
  rcases Finset.mem_filter.mp hCm with ⟨hCL, hSC, hCc⟩
  refine ⟨C, hSC, Finset.mem_powerset.mp hCL, (isConnectedB_eq_true C).mp hCc, ?_⟩
  intro T hCT hTL hTc
  have hTm : T ∈ cands :=
    Finset.mem_filter.mpr ⟨Finset.mem_powerset.mpr hTL, hSC.trans hCT, (isConnectedB_eq_true T).mpr hTc⟩
  exact (Finset.eq_of_subset_of_card_le hCT (hCmax T hTm)).symm

/-- Exact bridge between primary-source components of `L(φ)` and `HasCompGe` (all `k : ℕ`). -/
theorem exists_component_card_ge_iff_hasCompGe (N : ℕ) (φ : (Fin N → Bool) → Bool) (k : ℕ) :
    (∃ C : Finset ℕ, IsComponent (lang N φ) C ∧ k ≤ C.card) ↔ HasCompGe N φ k := by
  constructor
  · rintro ⟨C, ⟨hCL, hCc, _⟩, hkC⟩
    by_cases hk0 : k = 0
    · subst hk0; exact ⟨0, by positivity, fun u h0 h1 => by omega⟩
    · have hne : C.Nonempty := Finset.card_pos.mp (by omega)
      let a := C.min' hne
      let b := C.max' hne
      have haC : a ∈ C := Finset.min'_mem C hne
      have hbC : b ∈ C := Finset.max'_mem C hne
      have hC_eq : C = Finset.Ico a (b + 1) := by
        ext u
        simp only [Finset.mem_Ico]
        constructor
        · intro hu
          exact ⟨Finset.min'_le C u hu, Nat.lt_succ_of_le (Finset.le_max' C u hu)⟩
        · rintro ⟨hau, hub⟩
          by_cases hua : u = a
          · exact hua ▸ haC
          · by_cases hub' : u = b
            · exact hub' ▸ hbC
            · exact hCc a haC b hbC u (by omega) (by omega)
      have hb_lt : b < 2 ^ N := ((mem_lang_iff N φ b).mp (hCL hbC)).1
      have hcard : C.card = b + 1 - a := by rw [hC_eq, Nat.card_Ico]
      refine ⟨a, by omega, fun u hau huk => ?_⟩
      have huC : u ∈ C := by rw [hC_eq, Finset.mem_Ico]; omega
      exact ((mem_lang_iff N φ u).mp (hCL huC)).2
  · rintro ⟨a, hak, hall⟩
    let S : Finset ℕ := Finset.Ico a (a + k)
    have hSL : S ⊆ lang N φ := by
      intro u hu
      rcases Finset.mem_Ico.mp hu with ⟨hau, huk⟩
      exact (mem_lang_iff N φ u).mpr ⟨by omega, hall u hau huk⟩
    have hSc : IsConnected S := by
      intro x hx z hz y hxy hyz
      rcases Finset.mem_Ico.mp hx with ⟨hax, _⟩
      rcases Finset.mem_Ico.mp hz with ⟨_, hzk⟩
      exact Finset.mem_Ico.mpr ⟨by omega, by omega⟩
    rcases exists_component_containing hSL hSc with ⟨C, hSC, hcomp⟩
    exact ⟨C, hcomp, by have := Finset.card_le_card hSC; rw [Nat.card_Ico] at this; omega⟩

/-- Exact bridge `k ≤ optCompLen N φ ↔ HasCompGe N φ k` (all `k : ℕ`). -/
theorem le_optCompLen_iff_hasCompGe (N : ℕ) (φ : (Fin N → Bool) → Bool) (k : ℕ) :
    k ≤ optCompLen N φ ↔ HasCompGe N φ k := by
  rw [← exists_component_card_ge_iff_hasCompGe]
  unfold optCompLen
  constructor
  · intro hk
    by_cases hk0 : k = 0
    · subst hk0
      rcases exists_component_containing (Finset.empty_subset (lang N φ))
        (fun x hx => absurd hx (Finset.notMem_empty x)) with ⟨C, _, hcomp⟩
      exact ⟨C, hcomp, Nat.zero_le _⟩
    · by_contra hall
      push Not at hall
      have hsup : ((lang N φ).powerset.filter (fun S => isComponentB (lang N φ) S = true)).sup
          Finset.card ≤ k - 1 := by
        refine Finset.sup_le fun S hS => ?_
        have hcomp := (isComponentB_eq_true _ _).mp (Finset.mem_filter.mp hS).2
        have := hall S hcomp
        omega
      omega
  · rintro ⟨C, hcomp, hkC⟩
    have hCm : C ∈ (lang N φ).powerset.filter (fun S => isComponentB (lang N φ) S = true) :=
      Finset.mem_filter.mpr ⟨Finset.mem_powerset.mpr hcomp.1, (isComponentB_eq_true _ _).mpr hcomp⟩
    exact hkC.trans (Finset.le_sup (f := Finset.card) hCm)

/-- Full `PROOF.md` §3.1 characterization against `optCompLen` / `IsComponent` (all `k : ℕ`). -/
theorem optCompLen_ge_iff_sigma2 (N : ℕ) (φ : (Fin N → Bool) → Bool) :
    (0 ≤ optCompLen N φ) ∧
    (∀ k : ℕ, 2 ^ N < k → ¬ (k ≤ optCompLen N φ)) ∧
    (∀ k : ℕ, 1 ≤ k →
      (k ≤ optCompLen N φ ↔
        ∃ a : ℕ, a ≤ 2 ^ N - k ∧ k ≤ 2 ^ N ∧
          ∀ u : ℕ, u < 2 ^ N → a ≤ u → u ≤ a + k - 1 → φ (bitMSB N u) = true)) := by
  refine ⟨Nat.zero_le _, ?_, fun k hk =>
    (le_optCompLen_iff_hasCompGe N φ k).trans (hasCompGe_iff_sigma2 N φ k hk)⟩
  intro k hk hle
  rcases (le_optCompLen_iff_hasCompGe N φ k).mp hle with ⟨a, hak, _⟩
  omega

/-- LSB-first integer value `∑ j, v_j * 2^j`, matching `valMSB` under `Fin.rev` (`PROOF.md` §1). -/
def valLSB (N : ℕ) (v : Fin N → Bool) : ℕ :=
  ∑ j : Fin N, (if v j then 1 else 0) * 2 ^ j.val

lemma valLSB_rev_eq_valMSB (N : ℕ) (v : Fin N → Bool) :
    valLSB N (fun j => v j.rev) = valMSB N v := by
  unfold valLSB valMSB
  refine Fintype.sum_equiv Fin.revPerm _ _ fun j => ?_
  simp only [Fin.revPerm_apply, Fin.val_rev]
  congr 2; have := j.isLt; omega

theorem optCompLen_lsb_eq_msb (N : ℕ) (φ : (Fin N → Bool) → Bool) :
    ((Finset.univ.filter (fun v => φ (fun j => v j.rev) = true)).image (valLSB N)) = lang N φ := by
  ext u
  simp only [lang, Finset.mem_image, Finset.mem_filter, Finset.mem_univ, true_and]
  constructor
  · rintro ⟨v, hv, rfl⟩
    refine ⟨fun j => v j.rev, hv, ?_⟩
    have h := valLSB_rev_eq_valMSB N (fun j => v j.rev)
    simpa [Fin.rev_rev] using h.symm
  · rintro ⟨w, hw, rfl⟩
    refine ⟨fun j => w j.rev, ?_, valLSB_rev_eq_valMSB N w⟩
    simpa [Fin.rev_rev] using hw

/-! ## Section 6: Syntactic Boolean Formulas, Literal Count, and End-to-End Syntactic Reduction -/

/-- Syntactic Boolean formulas over `{⊤, ⊥, var, ¬, ∧, ∨}` on `n` variables. -/
inductive BoolFormula (n : ℕ) : Type
  | top : BoolFormula n
  | bot : BoolFormula n
  | var : Fin n → BoolFormula n
  | not : BoolFormula n → BoolFormula n
  | and : BoolFormula n → BoolFormula n → BoolFormula n
  | or : BoolFormula n → BoolFormula n → BoolFormula n
  deriving DecidableEq, Repr

/-- Semantics of `BoolFormula`. -/
def BoolFormula.eval {n : ℕ} : BoolFormula n → (Fin n → Bool) → Bool
  | .top, _ => true
  | .bot, _ => false
  | .var i, v => v i
  | .not f, v => !(f.eval v)
  | .and f g, v => f.eval v && g.eval v
  | .or f g, v => f.eval v || g.eval v

/-- Number of literal (variable) occurrences `|φ|` (`phcom.pdf` & `PROOF.md`). -/
def BoolFormula.litCount {n : ℕ} : BoolFormula n → ℕ
  | .top => 0
  | .bot => 0
  | .var _ => 1
  | .not f => f.litCount
  | .and f g => f.litCount + g.litCount
  | .or f g => f.litCount + g.litCount

/-- Total AST node count of a `BoolFormula`. -/
def BoolFormula.nodeCount {n : ℕ} : BoolFormula n → ℕ
  | .top => 1
  | .bot => 1
  | .var _ => 1
  | .not f => 1 + f.nodeCount
  | .and f g => 1 + f.nodeCount + g.nodeCount
  | .or f g => 1 + f.nodeCount + g.nodeCount

/-- Negation normal form (`NNF`). -/
def BoolFormula.IsNNF {n : ℕ} : BoolFormula n → Prop
  | .top => True
  | .bot => True
  | .var _ => True
  | .not (.var _) => True
  | .not _ => False
  | .and f g => f.IsNNF ∧ g.IsNNF
  | .or f g => f.IsNNF ∧ g.IsNNF

/-- Constant-free NNF (subsumes every nonempty 3-DNF). -/
def BoolFormula.IsConstFreeNNF {n : ℕ} : BoolFormula n → Prop
  | .var _ => True
  | .not (.var _) => True
  | .and f g => f.IsConstFreeNNF ∧ g.IsConstFreeNNF
  | .or f g => f.IsConstFreeNNF ∧ g.IsConstFreeNNF
  | _ => False

lemma BoolFormula.isConstFreeNNF_isNNF {n : ℕ} (f : BoolFormula n) (h : f.IsConstFreeNNF) :
    f.IsNNF := by
  induction f with
  | var _ => trivial
  | not g => cases g <;> simp [IsConstFreeNNF, IsNNF] at h ⊢
  | and f g ihf ihg => exact ⟨ihf h.1, ihg h.2⟩
  | or f g ihf ihg => exact ⟨ihf h.1, ihg h.2⟩
  | top | bot => cases h

lemma BoolFormula.nodeCount_le_of_constFreeNNF {n : ℕ} (f : BoolFormula n) (h : f.IsConstFreeNNF) :
    f.nodeCount + 1 ≤ 3 * f.litCount := by
  induction f with
  | var _ => simp [nodeCount, litCount]
  | not g =>
    cases g <;> simp [IsConstFreeNNF] at h
    simp [nodeCount, litCount]
  | and f g ihf ihg =>
    have h1 := ihf h.1; have h2 := ihg h.2
    simp only [nodeCount, litCount]; omega
  | or f g ihf ihg =>
    have h1 := ihf h.1; have h2 := ihg h.2
    simp only [nodeCount, litCount]; omega
  | top | bot => cases h

/-- Variable renaming `BoolFormula a → BoolFormula b`. -/
def BoolFormula.rename {a b : ℕ} (ρ : Fin a → Fin b) : BoolFormula a → BoolFormula b
  | .top => .top
  | .bot => .bot
  | .var i => .var (ρ i)
  | .not f => .not (f.rename ρ)
  | .and f g => .and (f.rename ρ) (g.rename ρ)
  | .or f g => .or (f.rename ρ) (g.rename ρ)

lemma BoolFormula.eval_rename {a b : ℕ} (ρ : Fin a → Fin b) (f : BoolFormula a) (v : Fin b → Bool) :
    (f.rename ρ).eval v = f.eval (fun i => v (ρ i)) := by
  induction f with
  | top | bot | var _ => rfl
  | not f ih => simp [rename, eval, ih]
  | and f g ihf ihg => simp [rename, eval, ihf, ihg]
  | or f g ihf ihg => simp [rename, eval, ihf, ihg]

lemma BoolFormula.litCount_rename {a b : ℕ} (ρ : Fin a → Fin b) (f : BoolFormula a) :
    (f.rename ρ).litCount = f.litCount := by
  induction f with
  | top | bot | var _ => rfl
  | not f ih => simpa [rename, litCount] using ih
  | and f g ihf ihg => simp [rename, litCount, ihf, ihg]
  | or f g ihf ihg => simp [rename, litCount, ihf, ihg]

lemma BoolFormula.constFreeNNF_rename {a b : ℕ} (ρ : Fin a → Fin b) (f : BoolFormula a)
    (h : f.IsConstFreeNNF) : (f.rename ρ).IsConstFreeNNF := by
  induction f with
  | var _ => trivial
  | not g => cases g <;> simp [IsConstFreeNNF, rename] at h ⊢
  | and f g ihf ihg => exact ⟨ihf h.1, ihg h.2⟩
  | or f g ihf ihg => exact ⟨ihf h.1, ihg h.2⟩
  | top | bot => cases h

/-- Syntactic conjunction `⋀_{i ∈ l} ¬ v_i` (constant-free when `l` is nonempty). -/
def allNegList {n : ℕ} : List (Fin n) → BoolFormula n
  | [] => .top
  | [i] => .not (.var i)
  | i :: j :: rest => .and (.not (.var i)) (allNegList (j :: rest))

lemma allNegList_eval {n : ℕ} (L : List (Fin n)) (v : Fin n → Bool) :
    (allNegList L).eval v = decide (∀ i ∈ L, v i = false) := by
  induction L with
  | nil => simp [allNegList, BoolFormula.eval]
  | cons i rest ih =>
    cases rest with
    | nil => cases h : v i <;> simp [allNegList, BoolFormula.eval, h]
    | cons j rest' =>
      simp only [allNegList, BoolFormula.eval, ih, List.mem_cons, forall_eq_or_imp]
      cases h : v i <;> simp

lemma allNegList_litCount {n : ℕ} (L : List (Fin n)) :
    (allNegList L).litCount = L.length := by
  induction L with
  | nil => rfl
  | cons i rest ih =>
    cases rest with
    | nil => rfl
    | cons j rest' => simp only [allNegList, BoolFormula.litCount, ih, List.length_cons]; omega

lemma allNegList_constFreeNNF {n : ℕ} (L : List (Fin n)) (hne : L ≠ []) :
    (allNegList L).IsConstFreeNNF := by
  induction L with
  | nil => exact absurd rfl hne
  | cons i rest ih =>
    cases rest with
    | nil => trivial
    | cons j rest' => exact ⟨trivial, ih (List.cons_ne_nil j rest')⟩

/-- Syntactic all-zero clause `⋀_{j : Fin n} ¬ v_j`. -/
def noGadgetFormula (n : ℕ) : BoolFormula n := allNegList (List.finRange n)

/-- Syntactic fixed YES gadget `v_0`. -/
def yesGadgetFormula : BoolFormula 1 := .var 0

lemma noGadgetFormula_eval (n : ℕ) :
    (noGadgetFormula n).eval = fun v => decide (∀ j : Fin n, v j = false) := by
  funext v
  simp [noGadgetFormula, allNegList_eval]

lemma noGadgetFormula_litCount (n : ℕ) : (noGadgetFormula n).litCount = n := by
  simp [noGadgetFormula, allNegList_litCount]

/-- Coordinate embedding `Fin (m + l) → Fin (m + 1 + t + l)` sending `x` to `[0, m)` and `y` to
    `[m + 1 + t, m + 1 + t + l)`. -/
def xyEmbed (m t l : ℕ) (i : Fin (m + l)) : Fin (m + 1 + t + l) :=
  if h : i.val < m then ⟨i.val, by omega⟩
  else ⟨t + 1 + i.val, by have := i.isLt; omega⟩

/-- Explicit syntactic reduction formula `(g ∧ ψ(x, y)) ∨ (⋀_{j : Fin N} ¬ v_j)`. -/
def redSyntax (m t l : ℕ) (ψ : BoolFormula (m + l)) : BoolFormula (m + 1 + t + l) :=
  .or (.and (.var ⟨m, by omega⟩) (ψ.rename (xyEmbed m t l))) (noGadgetFormula (m + 1 + t + l))

lemma redSyntax_eval (m t l : ℕ) (ψ : BoolFormula (m + l)) :
    (redSyntax m t l ψ).eval = redFormula m t l (fun x y => ψ.eval (Fin.append x y)) := by
  funext v
  simp only [redSyntax, BoolFormula.eval, BoolFormula.eval_rename, noGadgetFormula_eval, redFormula]
  congr 3
  funext i
  refine Fin.addCases (fun i₁ => ?_) (fun i₂ => ?_) i
  · simp [xyEmbed, i₁.isLt, Fin.append_left]
  · have hge : ¬ (m + i₂.val < m) := by omega
    have heq : t + 1 + (m + i₂.val) = m + 1 + t + i₂.val := by omega
    rw [Fin.append_right]
    simp only [xyEmbed, Fin.val_natAdd, hge, ↓reduceDIte]
    congr 1; exact Fin.ext heq

lemma redSyntax_litCount (m t l : ℕ) (ψ : BoolFormula (m + l)) :
    (redSyntax m t l ψ).litCount = ψ.litCount + 1 + (m + 1 + t + l) := by
  simp only [redSyntax, BoolFormula.litCount, BoolFormula.litCount_rename, noGadgetFormula_litCount]
  omega

lemma redSyntax_constFreeNNF (m t l : ℕ) (ψ : BoolFormula (m + l)) (h : ψ.IsConstFreeNNF) :
    (redSyntax m t l ψ).IsConstFreeNNF := by
  refine ⟨⟨trivial, ψ.constFreeNNF_rename _ h⟩, allNegList_constFreeNNF _ ?_⟩
  intro hemp
  have := congrArg List.length hemp
  simp at this

lemma redFormula_zero_component {m t l : ℕ} (htl : 1 ≤ t + l)
    (ψ : (Fin m → Bool) → (Fin l → Bool) → Bool) :
    IsComponent (lang (m + 1 + t + l) (redFormula m t l ψ)) {0} := by
  refine ⟨?_, ?_, ?_⟩
  · intro u hu
    rw [Finset.mem_singleton.mp hu, mem_lang_iff]
    exact ⟨Nat.two_pow_pos _, by simp [redFormula, bitMSB_zero]⟩
  · intro x hx z hz y hxy hyz
    rw [Finset.mem_singleton.mp hx] at hxy
    rw [Finset.mem_singleton.mp hz] at hyz
    omega
  · intro T h0T hTL hTc
    ext u
    rw [Finset.mem_singleton]
    constructor
    · intro huT
      by_contra hu0
      have h1T : 1 ∈ T := by
        by_cases hu1 : u = 1
        · exact hu1 ▸ huT
        · exact hTc 0 (h0T (Finset.mem_singleton_self 0)) u huT 1 (by omega) (by omega)
      have h1L := (mem_lang_iff _ _ 1).mp (hTL h1T)
      have h2tl : 1 < 2 ^ (t + l) := by
        calc 1 < 2 ^ 1 := by norm_num
          _ ≤ 2 ^ (t + l) := Nat.pow_le_pow_right (by omega) htl
      have hg0 : gBit m t l 1 = false := by
        rw [gBit_eq_false_iff, Nat.div_eq_of_lt h2tl]
      have hphi := h1L.2
      simp only [redFormula, Bool.or_eq_true, Bool.and_eq_true, decide_eq_true_eq] at hphi
      rcases hphi with ⟨hg1, _⟩ | hall0
      · dsimp [gBit] at hg0; rw [hg0] at hg1; cases hg1
      · have := eq_zero_of_all_bitMSB_false _ 1 h1L.1 hall0; omega
    · rintro rfl; exact h0T (Finset.mem_singleton_self 0)

/-- **Syntactic End-to-End Main Theorem (`PROOF.md` Theorem 1, literal-count & `OPT`):**
    Combines `redSyntax`, exact `litCount = |ψ| + 1 + N = (K + 1) * S₀`, `IsComponent L(φ) {0}`,
    exact `optCompLen` values, and semantic essentiality of all `N` variables. -/
theorem theorem1_an3_syntactic {m l K : ℕ} (hm : 1 ≤ m) (hl : 1 ≤ l) (hK : 2 ≤ K)
    (ψ : BoolFormula (m + l)) :
    let S₀ := ψ.litCount + m + l + 2
    let t := K * S₀
    let N := m + 1 + t + l
    let φ := redSyntax m t l ψ
    φ.litCount = ψ.litCount + 1 + N ∧
    φ.litCount = (K + 1) * S₀ ∧
    N < φ.litCount ∧
    K * φ.litCount = (K + 1) * t ∧
    IsComponent (lang N φ.eval) {0} ∧
    1 ≤ optCompLen N φ.eval ∧
    ((∃ x : Fin m → Bool, ∀ y : Fin l → Bool, ψ.eval (Fin.append x y) = true) →
      optCompLen N φ.eval = 2 ^ (t + l)) ∧
    ((∀ x : Fin m → Bool, ∃ y : Fin l → Bool, ψ.eval (Fin.append x y) = false) →
      1 ≤ optCompLen N φ.eval ∧ optCompLen N φ.eval ≤ 2 ^ l - 1) ∧
    (∀ j : Fin N, IsEssential φ.eval j) := by
  intro S₀ t N φ
  have hS₀ : m + l + 2 ≤ S₀ := by dsimp [S₀]; omega
  have ⟨hge1, hYES, hNO, hess, hNlt, hKeq, _⟩ :=
    theorem1_an3_exact_gap hm hl hS₀ hK (fun x y => ψ.eval (Fin.append x y))
  have heval : φ.eval = redFormula m t l (fun x y => ψ.eval (Fin.append x y)) :=
    redSyntax_eval m t l ψ
  have hlit1 : φ.litCount = ψ.litCount + 1 + N := redSyntax_litCount m t l ψ
  have hlit_eq : φ.litCount = S₀ + t := by dsimp [S₀, N]; omega
  have hopt_ge1 : 1 ≤ optCompLen N φ.eval := by
    rw [le_optCompLen_iff_hasCompGe, heval]; exact hge1
  refine ⟨hlit1, by rw [hlit_eq]; dsimp only [t]; ring,
    by omega, by rw [hlit_eq]; dsimp only [t]; ring, ?_, hopt_ge1, ?_, ?_, by rwa [heval]⟩
  · rw [heval]; exact redFormula_zero_component (by omega) _
  · intro hsat
    have ⟨hy1, hy2⟩ := hYES hsat
    rw [← le_optCompLen_iff_hasCompGe, ← heval] at hy1 hy2
    dsimp only [t, N] at hy1 hy2 ⊢
    omega
  · intro hunsat
    have hn := hNO hunsat
    rw [← le_optCompLen_iff_hasCompGe, ← heval] at hn
    dsimp only [t, N] at hn ⊢
    exact ⟨hopt_ge1, by omega⟩

/-- Syntactic fixed YES and NO gadgets with exact `litCount` (`1` and `s`) and `optCompLen = 1`. -/
theorem syntactic_fixed_gadgets (s : ℕ) (hs : 2 ≤ s) :
    (yesGadgetFormula.litCount = 1 ∧
      optCompLen 1 yesGadgetFormula.eval = 1 ∧
      IsEssential yesGadgetFormula.eval 0) ∧
    ((noGadgetFormula s).litCount = s ∧
      optCompLen s (noGadgetFormula s).eval = 1 ∧
      ∀ j : Fin s, IsEssential (noGadgetFormula s).eval j) := by
  have ⟨hy1, hy2, hye⟩ := fixed_yes_gadget
  have ⟨hn1, hn2, hne⟩ := fixed_no_gadget s hs
  rw [← le_optCompLen_iff_hasCompGe] at hy1 hy2 hn1 hn2
  have hyeval : yesGadgetFormula.eval = fun v => v 0 := rfl
  refine ⟨⟨rfl, by rw [hyeval]; omega, hye⟩,
    ⟨noGadgetFormula_litCount s, by rw [noGadgetFormula_eval]; omega, by rwa [noGadgetFormula_eval]⟩⟩

/-! ## Section 7: `ε ∈ (0, 1)` Exponent Gaps, Convention 1/2 Separation, and `L_bit` Bounds -/

/-- Exact `ε ∈ (0, 1)` exponent-gap inequalities for `K = ⌈1/ε⌉` (`PROOF.md` §3.4). -/
theorem theorem_epsilon_gap {ε : ℝ} (hε0 : 0 < ε) (hε1 : ε < 1)
    {m l : ℕ} (ψ : BoolFormula (m + l)) :
    let K := Nat.ceil (1 / ε)
    let S₀ := ψ.litCount + m + l + 2
    let t := K * S₀
    let N := m + 1 + t + l
    let φ := redSyntax m t l ψ
    2 ≤ K ∧
    (1 - ε) * (N : ℝ) < (1 - ε) * (φ.litCount : ℝ) ∧
    (1 - ε) * (φ.litCount : ℝ) < (t : ℝ) ∧
    (2 : ℝ) ^ ((1 - ε) * (N : ℝ)) < (2 : ℝ) ^ ((1 - ε) * (φ.litCount : ℝ)) ∧
    (2 : ℝ) ^ ((1 - ε) * (φ.litCount : ℝ)) < (2 : ℝ) ^ (t : ℝ) := by
  intro K S₀ t N φ
  have hinv_gt1 : (1 : ℝ) < 1 / ε := (one_lt_div hε0).mpr hε1
  have hK_ge_inv : 1 / ε ≤ (K : ℝ) := Nat.le_ceil (1 / ε)
  have hK2 : 2 ≤ K := by
    have : (1 : ℝ) < (K : ℝ) := lt_of_lt_of_le hinv_gt1 hK_ge_inv
    have h1 : 1 < K := by exact_mod_cast this
    omega
  have hN_lt_lit : N < φ.litCount := by
    rw [redSyntax_litCount]; dsimp [N]; omega
  have h1 : (1 - ε) * (N : ℝ) < (1 - ε) * (φ.litCount : ℝ) :=
    mul_lt_mul_of_pos_left (by exact_mod_cast hN_lt_lit) (by linarith)
  have hlit_eq : (φ.litCount : ℝ) = ((K : ℝ) + 1) * (S₀ : ℝ) := by
    have : φ.litCount = (K + 1) * S₀ := by
      rw [redSyntax_litCount]; dsimp [S₀, t, N]; ring
    exact_mod_cast this
  have ht_eq : (t : ℝ) = (K : ℝ) * (S₀ : ℝ) := by dsimp [t]; push_cast; rfl
  have hS₀_pos : (0 : ℝ) < (S₀ : ℝ) := by
    have : 0 < S₀ := by dsimp [S₀]; omega
    exact_mod_cast this
  have hKε : (1 : ℝ) ≤ (K : ℝ) * ε := by
    have := (div_le_iff₀ hε0).mp hK_ge_inv; linarith
  have hcoef : (1 - ε) * ((K : ℝ) + 1) < (K : ℝ) := by nlinarith
  have h2 : (1 - ε) * (φ.litCount : ℝ) < (t : ℝ) := by
    rw [hlit_eq, ht_eq, ← mul_assoc]
    exact mul_lt_mul_of_pos_right hcoef hS₀_pos
  exact ⟨hK2, h1, h2,
    Real.rpow_lt_rpow_of_exponent_lt (by norm_num) h1,
    Real.rpow_lt_rpow_of_exponent_lt (by norm_num) h2⟩

/-- Strict separation under both Convention 1 (`OPT/α ≤ A ≤ OPT`) and Convention 2
    (`OPT ≤ A ≤ α * OPT`) for every `1 ≤ α ≤ 2^t`, plus the gap promise `2^l - 1 < 2^(t+l) / α`. -/
theorem approx_separation_conv1_conv2 {t l : ℕ} {α : ℝ} (hα1 : 1 ≤ α) (hαt : α ≤ (2 : ℝ) ^ t) :
    (((2 ^ l - 1 : ℕ) : ℝ) < (2 : ℝ) ^ (t + l) / α) ∧
    (∀ A : ℝ, (2 : ℝ) ^ (t + l) / α ≤ A → (2 : ℝ) ^ l ≤ A) ∧
    (∀ A : ℝ, A ≤ ((2 ^ l - 1 : ℕ) : ℝ) → A < (2 : ℝ) ^ l) ∧
    (∀ A : ℝ, (2 : ℝ) ^ (t + l) ≤ A → (2 : ℝ) ^ (t + l) ≤ A) ∧
    (∀ A : ℝ, A ≤ α * ((2 ^ l - 1 : ℕ) : ℝ) → A < (2 : ℝ) ^ (t + l)) := by
  have hα_pos : (0 : ℝ) < α := by linarith
  have h2t_pos : (0 : ℝ) < (2 : ℝ) ^ t := by positivity
  have h2l_pos : (0 : ℝ) < (2 : ℝ) ^ l := by positivity
  have hno_eq : ((2 ^ l - 1 : ℕ) : ℝ) = (2 : ℝ) ^ l - 1 := by
    have h1 : 1 ≤ 2 ^ l := Nat.one_le_two_pow
    rw [Nat.cast_sub h1]; push_cast; rfl
  have hno_nonneg : (0 : ℝ) ≤ ((2 ^ l - 1 : ℕ) : ℝ) := Nat.cast_nonneg _
  have hdiv_ge : (2 : ℝ) ^ l ≤ (2 : ℝ) ^ (t + l) / α := by
    rw [le_div_iff₀ hα_pos, pow_add]
    have := mul_le_mul_of_nonneg_right hαt (le_of_lt h2l_pos)
    linarith
  have hmul_lt : α * ((2 ^ l - 1 : ℕ) : ℝ) < (2 : ℝ) ^ (t + l) := by
    calc α * ((2 ^ l - 1 : ℕ) : ℝ)
        ≤ (2 : ℝ) ^ t * ((2 ^ l - 1 : ℕ) : ℝ) := mul_le_mul_of_nonneg_right hαt hno_nonneg
      _ = (2 : ℝ) ^ t * ((2 : ℝ) ^ l - 1) := by rw [hno_eq]
      _ < (2 : ℝ) ^ t * (2 : ℝ) ^ l := by nlinarith
      _ = (2 : ℝ) ^ (t + l) := (pow_add 2 t l).symm
  exact ⟨by linarith, fun A hA => le_trans hdiv_ge hA, fun A hA => by linarith,
    fun _ hA => hA, fun A hA => lt_of_le_of_lt hA hmul_lt⟩

/-- Gap inequality `1 < 2^s / α` for the fixed NO gadget (`|φ_NO| = s`). -/
theorem no_gadget_gap {s : ℕ} (hs : 2 ≤ s) {ε : ℝ} (hε0 : 0 < ε) :
    (2 : ℝ) ^ ((1 - ε) * (s : ℝ)) < (2 : ℝ) ^ (s : ℝ) ∧
    (1 : ℝ) < (2 : ℝ) ^ (s : ℝ) / (2 : ℝ) ^ ((1 - ε) * (s : ℝ)) ∧
    ∀ α : ℝ, 0 < α → α < (2 : ℝ) ^ s → (1 : ℝ) < (2 : ℝ) ^ s / α := by
  have hs_pos : (0 : ℝ) < (s : ℝ) := by exact_mod_cast (by omega : 0 < s)
  have hexp : (1 - ε) * (s : ℝ) < (s : ℝ) := by nlinarith
  have hlt : (2 : ℝ) ^ ((1 - ε) * (s : ℝ)) < (2 : ℝ) ^ (s : ℝ) :=
    Real.rpow_lt_rpow_of_exponent_lt (by norm_num) hexp
  refine ⟨hlt, (one_lt_div (Real.rpow_pos_of_pos (by norm_num) _)).mpr hlt,
    fun α hα hαs => (one_lt_div hα).mpr hαs⟩

/-- Explicit standard binary encoding bit-length `L_bit(φ, k)` for an `N`-variable formula `φ`
    and binary threshold `k` (`PROOF.md` §3.4 Theorem 1(2)). -/
def encBitLen (N : ℕ) (φ : BoolFormula N) (k : ℕ) : ℕ :=
  φ.nodeCount * (Nat.log 2 (max N 2) + 4) + (Nat.log 2 (max k 2) + 2)

lemma nat_log2_le_real_logb2 {x : ℕ} (hx : 1 ≤ x) :
    (Nat.log 2 x : ℝ) ≤ Real.logb 2 (x : ℝ) := by
  have hpow : (2 : ℝ) ^ Nat.log 2 x ≤ (x : ℝ) := by
    exact_mod_cast Nat.pow_log_le_self 2 (by omega)
  have hlog := Real.logb_le_logb_of_le (b := 2) (by norm_num) (by positivity) hpow
  rwa [Real.logb_pow, Real.logb_self_eq_one (by norm_num), mul_one] at hlog

lemma logb2_ge_three {t : ℕ} (ht : 8 ≤ t) : (3 : ℝ) ≤ Real.logb 2 (t : ℝ) := by
  have h1 : (2 : ℝ) ^ (3 : ℕ) ≤ (t : ℝ) := by exact_mod_cast (by omega : 2 ^ 3 ≤ t)
  have h2 := Real.logb_le_logb_of_le (b := 2) (by norm_num) (by norm_num) h1
  rwa [Real.logb_pow, Real.logb_self_eq_one (by norm_num), mul_one] at h2

/-- `L_bit ≤ 30 * t * log₂ t` for `redSyntax` on any constant-free NNF `ψ`. -/
lemma redSyntax_encBitLen_le {m l K : ℕ} (hK : 2 ≤ K)
    (ψ : BoolFormula (m + l)) (hnnf : ψ.IsConstFreeNNF) :
    let t := K * (ψ.litCount + m + l + 2)
    let N := m + 1 + t + l
    (encBitLen N (redSyntax m t l ψ) (2 ^ (t + l)) : ℝ) ≤ 30 * (t : ℝ) * Real.logb 2 (t : ℝ) := by
  intro t N
  have hS₀ : 2 ≤ ψ.litCount + m + l + 2 := by omega
  have ht4 : 4 ≤ t := by dsimp [t]; nlinarith
  have hN_le : N ≤ 2 * t := by dsimp [N, t]; nlinarith
  have hlit_le : (redSyntax m t l ψ).litCount ≤ 2 * t := by
    rw [redSyntax_litCount]; dsimp [N, t]; nlinarith
  have hnode_le : (redSyntax m t l ψ).nodeCount ≤ 6 * t := by
    have := (redSyntax m t l ψ).nodeCount_le_of_constFreeNNF (redSyntax_constFreeNNF m t l ψ hnnf)
    omega
  have hmaxN_le : max N 2 ≤ t * t := by
    have : 2 * t ≤ t * t := Nat.mul_le_mul_right t (by omega)
    omega
  have hlogN : Nat.log 2 (max N 2) ≤ 2 * Nat.log 2 t + 1 := by
    have h1 : Nat.log 2 (max N 2) ≤ Nat.log 2 (t * t) := Nat.log_mono_right hmaxN_le
    have h2 : t * t < 2 ^ (2 * Nat.log 2 t + 2) := by
      have htlt : t < 2 ^ (Nat.log 2 t + 1) := Nat.lt_pow_succ_log_self (by omega) t
      calc t * t < 2 ^ (Nat.log 2 t + 1) * 2 ^ (Nat.log 2 t + 1) := Nat.mul_lt_mul'' htlt htlt
        _ = 2 ^ (2 * Nat.log 2 t + 2) := by rw [← pow_add]; congr 1; omega
    have h3 : Nat.log 2 (t * t) < 2 * Nat.log 2 t + 2 :=
      (Nat.log_lt_iff_lt_pow (by omega) (by positivity)).mpr h2
    omega
  have hmaxk : max (2 ^ (t + l)) 2 = 2 ^ (t + l) := by
    apply max_eq_left
    calc 2 = 2 ^ 1 := by norm_num
      _ ≤ 2 ^ (t + l) := Nat.pow_le_pow_right (by omega) (by omega)
  have hlogk : Nat.log 2 (max (2 ^ (t + l)) 2) = t + l := by
    rw [hmaxk, Nat.log_pow (by omega)]
  have hlogt2 : 2 ≤ Nat.log 2 t := by
    exact (Nat.le_log_iff_pow_le (by omega) (by omega)).mpr (by omega)
  have hfactor : Nat.log 2 (max N 2) + 4 ≤ 4 * Nat.log 2 t + 1 := by omega
  have hnat : encBitLen N (redSyntax m t l ψ) (2 ^ (t + l)) ≤ 6 * t * (4 * Nat.log 2 t + 1) + (2 * t + 2) := by
    unfold encBitLen
    have hm1 : (redSyntax m t l ψ).nodeCount * (Nat.log 2 (max N 2) + 4) ≤
        6 * t * (4 * Nat.log 2 t + 1) := Nat.mul_le_mul hnode_le hfactor
    omega
  have hreal_log : (Nat.log 2 t : ℝ) ≤ Real.logb 2 (t : ℝ) := nat_log2_le_real_logb2 (by omega)
  have hreal_log2 : (2 : ℝ) ≤ Real.logb 2 (t : ℝ) := le_trans (by exact_mod_cast hlogt2) hreal_log
  have hnat_r : (encBitLen N (redSyntax m t l ψ) (2 ^ (t + l)) : ℝ) ≤
      6 * (t : ℝ) * (4 * (Nat.log 2 t : ℝ) + 1) + (2 * (t : ℝ) + 2) := by exact_mod_cast hnat
  have ht_r : (4 : ℝ) ≤ (t : ℝ) := by exact_mod_cast ht4
  nlinarith

/-- `L_bit ≤ 30 * s * log₂ s` for the fixed NO gadget (`s ≥ 4`). -/
lemma noGadget_encBitLen_le {s : ℕ} (hs : 4 ≤ s) :
    (encBitLen s (noGadgetFormula s) (2 ^ s) : ℝ) ≤ 30 * (s : ℝ) * Real.logb 2 (s : ℝ) := by
  have hnnf : (noGadgetFormula s).IsConstFreeNNF := by
    apply allNegList_constFreeNNF
    intro hemp; have := congrArg List.length hemp; simp at this; omega
  have hnode : (noGadgetFormula s).nodeCount ≤ 3 * s := by
    have := (noGadgetFormula s).nodeCount_le_of_constFreeNNF hnnf
    rw [noGadgetFormula_litCount] at this; omega
  have hmaxs : max s 2 = s := max_eq_left (by omega)
  have hmaxk : max (2 ^ s) 2 = 2 ^ s := max_eq_left (by
    calc 2 = 2 ^ 1 := by norm_num
      _ ≤ 2 ^ s := Nat.pow_le_pow_right (by omega) (by omega))
  have hlogs2 : 2 ≤ Nat.log 2 s := (Nat.le_log_iff_pow_le (by omega) (by omega)).mpr (by omega)
  have hnat : encBitLen s (noGadgetFormula s) (2 ^ s) ≤ 3 * s * (Nat.log 2 s + 4) + (s + 2) := by
    unfold encBitLen
    rw [hmaxs, hmaxk, Nat.log_pow (by omega)]
    exact Nat.add_le_add_right (Nat.mul_le_mul_right _ hnode) _
  have hreal_log : (Nat.log 2 s : ℝ) ≤ Real.logb 2 (s : ℝ) := nat_log2_le_real_logb2 (by omega)
  have hreal_log2 : (2 : ℝ) ≤ Real.logb 2 (s : ℝ) := le_trans (by exact_mod_cast hlogs2) hreal_log
  have hnat_r : (encBitLen s (noGadgetFormula s) (2 ^ s) : ℝ) ≤
      3 * (s : ℝ) * ((Nat.log 2 s : ℝ) + 4) + ((s : ℝ) + 2) := by exact_mod_cast hnat
  have hs_r : (4 : ℝ) ≤ (s : ℝ) := by exact_mod_cast hs
  nlinarith

/-- Asymptotic threshold and `L_bit / log₂ L_bit` dominance (`PROOF.md` §3.4 Theorem 1(2)). -/
theorem theorem_lbit_gap {ε C : ℝ} (hε0 : 0 < ε) (hε1 : ε < 1) (hC : 1 ≤ C) :
    (∃ t₀ : ℕ, 8 ≤ t₀ ∧ ∀ (t : ℕ) (L : ℝ), t₀ ≤ t → 0 ≤ L → L ≤ C * (t : ℝ) * Real.logb 2 (t : ℝ) →
      L ^ (1 - ε) < (t : ℝ)) ∧
    (∃ c : ℝ, 0 < c ∧ ∀ (t : ℕ) (L : ℝ), 8 ≤ t → 2 ≤ L → L ≤ C * (t : ℝ) * Real.logb 2 (t : ℝ) →
      c * (L / Real.logb 2 L) < (t : ℝ)) := by
  constructor
  · have hlog2_pos : 0 < Real.log 2 := Real.log_pos (by norm_num)
    let A : ℝ := 2 * C / (ε * Real.log 2) + 1
    have hA_pos : 0 < A := by positivity
    let t₀ : ℕ := max 8 (Nat.ceil (A ^ (2 / ε)))
    refine ⟨t₀, le_max_left _ _, fun t L htt₀ hL0 hLle => ?_⟩
    have ht8 : 8 ≤ t := le_trans (le_max_left _ _) htt₀
    have ht_pos : (0 : ℝ) < (t : ℝ) := by exact_mod_cast (by omega : 0 < t)
    have ht_gt1 : (1 : ℝ) < (t : ℝ) := by exact_mod_cast (by omega : 1 < t)
    have hlogt_ge : (3 : ℝ) ≤ Real.logb 2 (t : ℝ) := logb2_ge_three ht8
    have hlog_sub : Real.log ((t : ℝ) ^ (ε / 2)) < (t : ℝ) ^ (ε / 2) := by
      have := Real.log_le_sub_one_of_pos (Real.rpow_pos_of_pos ht_pos (ε / 2))
      linarith
    rw [Real.log_rpow ht_pos] at hlog_sub
    have hlogt_lt : Real.log (t : ℝ) < (2 / ε) * (t : ℝ) ^ (ε / 2) := by
      have h1 := (lt_div_iff₀' (by linarith : 0 < ε / 2)).mpr hlog_sub
      convert h1 using 1; ring
    have ht_rpow_ge : A ≤ (t : ℝ) ^ (ε / 2) := by
      have hceil : A ^ (2 / ε) ≤ (t : ℝ) :=
        le_trans (Nat.le_ceil _) (by exact_mod_cast le_trans (le_max_right _ _) htt₀)
      have hmono := Real.rpow_le_rpow (Real.rpow_nonneg (le_of_lt hA_pos) _) hceil (by linarith : 0 ≤ ε / 2)
      rwa [← Real.rpow_mul (le_of_lt hA_pos), show (2 / ε) * (ε / 2) = 1 by field_simp,
        Real.rpow_one] at hmono
    have hClog_lt : C * Real.logb 2 (t : ℝ) < (t : ℝ) ^ ε := by
      have hpos_half : 0 < (t : ℝ) ^ (ε / 2) := Real.rpow_pos_of_pos ht_pos (ε / 2)
      have h1 : C * Real.logb 2 (t : ℝ) = (C / Real.log 2) * Real.log (t : ℝ) := by
        rw [Real.logb]; ring
      rw [h1]
      calc (C / Real.log 2) * Real.log (t : ℝ)
          < (C / Real.log 2) * ((2 / ε) * (t : ℝ) ^ (ε / 2)) :=
            mul_lt_mul_of_pos_left hlogt_lt (by positivity)
        _ = (2 * C / (ε * Real.log 2)) * (t : ℝ) ^ (ε / 2) := by ring
        _ < A * (t : ℝ) ^ (ε / 2) := mul_lt_mul_of_pos_right (by dsimp [A]; linarith) hpos_half
        _ ≤ (t : ℝ) ^ (ε / 2) * (t : ℝ) ^ (ε / 2) :=
            mul_le_mul_of_nonneg_right ht_rpow_ge (le_of_lt hpos_half)
        _ = (t : ℝ) ^ ε := by rw [← Real.rpow_add ht_pos]; congr 1; ring
    have hL_lt : L < (t : ℝ) ^ (1 + ε) := by
      calc L ≤ C * (t : ℝ) * Real.logb 2 (t : ℝ) := hLle
        _ = (t : ℝ) * (C * Real.logb 2 (t : ℝ)) := by ring
        _ < (t : ℝ) * (t : ℝ) ^ ε := mul_lt_mul_of_pos_left hClog_lt ht_pos
        _ = (t : ℝ) ^ (1 + ε) := by rw [Real.rpow_add ht_pos, Real.rpow_one]
    calc L ^ (1 - ε)
        < ((t : ℝ) ^ (1 + ε)) ^ (1 - ε) := Real.rpow_lt_rpow hL0 hL_lt (by linarith)
      _ = (t : ℝ) ^ ((1 + ε) * (1 - ε)) := (Real.rpow_mul (le_of_lt ht_pos) _ _).symm
      _ < (t : ℝ) ^ (1 : ℝ) := Real.rpow_lt_rpow_of_exponent_lt ht_gt1 (by nlinarith)
      _ = (t : ℝ) := Real.rpow_one _
  · refine ⟨1 / (2 * C), by positivity, fun t L ht8 hL2 hLle => ?_⟩
    have ht_pos : (0 : ℝ) < (t : ℝ) := by exact_mod_cast (by omega : 0 < t)
    have hlogL_ge1 : (1 : ℝ) ≤ Real.logb 2 L := by
      have := Real.logb_le_logb_of_le (b := 2) (by norm_num) (by norm_num) hL2
      rwa [Real.logb_self_eq_one (by norm_num)] at this
    by_cases hLt : L < (t : ℝ)
    · have hdiv : L / Real.logb 2 L ≤ L := div_le_self (by linarith) hlogL_ge1
      have hdiv_nn : 0 ≤ L / Real.logb 2 L := by positivity
      have hc_le : 1 / (2 * C) ≤ 1 := by
        rw [div_le_one (by linarith)]; linarith
      nlinarith
    · push Not at hLt
      have hlog_le : Real.logb 2 (t : ℝ) ≤ Real.logb 2 L :=
        Real.logb_le_logb_of_le (b := 2) (by norm_num) ht_pos hLt
      have hlogt_pos : 0 < Real.logb 2 (t : ℝ) := lt_of_lt_of_le (by norm_num) (logb2_ge_three ht8)
      have hdiv : L / Real.logb 2 L ≤ C * (t : ℝ) := by
        rw [div_le_iff₀ (by linarith)]
        calc L ≤ C * (t : ℝ) * Real.logb 2 (t : ℝ) := hLle
          _ ≤ C * (t : ℝ) * Real.logb 2 L :=
            mul_le_mul_of_nonneg_left hlog_le (by positivity)
      have hc_pos : 0 < 1 / (2 * C) := by positivity
      have hprod : 1 / (2 * C) * (C * (t : ℝ)) = (t : ℝ) / 2 := by field_simp
      nlinarith

/-- Explicit constant `s(ε) ≥ 8` for the fixed NO gadget satisfying `L_bit(φ_NO, 2^s)^(1 - ε) < s`. -/
theorem no_gadget_lbit_threshold {ε : ℝ} (hε0 : 0 < ε) (hε1 : ε < 1) :
    ∃ s : ℕ, 8 ≤ s ∧
      ((encBitLen s (noGadgetFormula s) (2 ^ s) : ℝ)) ^ (1 - ε) < (s : ℝ) := by
  rcases (theorem_lbit_gap hε0 hε1 (C := 30) (by norm_num)).1 with ⟨t₀, ht₀8, ht₀⟩
  exact ⟨t₀, ht₀8, ht₀ t₀ _ le_rfl (Nat.cast_nonneg _) (noGadget_encBitLen_le (by omega))⟩

end OpenMath.PhcomAn3BooleanComponentLength
