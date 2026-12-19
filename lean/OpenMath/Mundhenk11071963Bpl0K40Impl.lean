import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Sum
import Mathlib.Tactic

/-!
# `P`-Completeness Reduction for `FE(BPL_0^⇒)` and `FE(K4_0^→)` (`arXiv:1107.1963v3`)

Formalization of the main reduction in `targets/mundhenk-1107.1963-bpl0-k40-impl/PROOF.md`,
resolving the two 15-year-old open problems of Martin Mundhenk and Felix Weiss
(*"Intuitionistic implication makes model checking hard"*, `arXiv:1107.1963v3` / *LMCS* 8(2:3),
2012, §§3.1 & 5, Figs. 2 & 3):
- `FE(BPL_0^⇒)` (model checking for variable-free implicational formulas over finite transitive
  Kripke frames, with `φ ::= ⊥ | (φ ⇒ φ)`), and
- `FE(K4_0^→)` (model checking for variable-free modal formulas `φ ::= ⊥ | □(φ → φ)` over finite
  transitive Kripke frames, under standard Kripke semantics of `K4`).

## Main Theorems

1. **`frameRel_transitive`:** For any `ASAGAP` instance `G` on `V`, the extended frame
   `(V ⊕ Gadget, frameRel G)` has `|V| + 5` states, is nonempty, and is transitive.
2. **`theorem_bpl0_imp_reduction`:** For every valid `ASAGAP` instance `G`,
   `psi G.m` lies in `Bpl0Imp`, has syntax-tree size `≤ 2 * G.m^2 + 12 * G.m + 15`
   (matching the explicit left-nested formula `(((β₁ ⇒ θ_m) ⇒ θ_{m-1}) ⋯ ⇒ θ_2)`), and satisfies
   `Bpl0Imp.eval (frameRel G) (psi G.m) (Sum.inl G.s) ↔ ¬ G.apath G.s`.
3. **`theorem_k40_imp_reduction`:** Under the Gödel–Tarski translation `gtTrans` (embedding into standard
   full modal Kripke semantics `Modal0.eval` as well as the `K4_0^→` grammar `K40Imp`),
   `Modal0.eval (frameRel G) (K40Imp.toModal (gtTrans (psi G.m))) (Sum.inl G.s) ↔ ¬ G.apath G.s`,
   with identical size bound.

*Scope note:* Logspace TM computability, `P`-completeness of `ASAGAP` (Mundhenk–Weiss
`arXiv:1107.1963v3`), and `P`-membership of `FE(K)` (Fisher–Ladner) stay outside the Lean kernel.
-/

namespace OpenMath.Mundhenk11071963Bpl0K40Impl

/-! ## Section 1: Syntax and Semantics of `BPL_0^⇒`, `K4_0^→`, and Standard Modal Logic `K4_0` -/

/-- Variable-free implicational formulas of `BPL_0^⇒`: `φ ::= ⊥ | (φ ⇒ φ)`. -/
inductive Bpl0Imp : Type
  | bot : Bpl0Imp
  | imp : Bpl0Imp → Bpl0Imp → Bpl0Imp
  deriving DecidableEq, Repr

/-- Abbreviation `⊤ := (⊥ ⇒ ⊥)`. -/
def Bpl0Imp.top : Bpl0Imp := .imp .bot .bot

/-- Syntax-tree node count of a `BPL_0^⇒` formula. -/
def Bpl0Imp.size : Bpl0Imp → ℕ
  | .bot => 1
  | .imp α β => 1 + α.size + β.size

/-- Standard Kripke semantics of `BPL_0^⇒` on a frame `(U, R)` (empty valuation). -/
def Bpl0Imp.eval {U : Type*} (R : U → U → Prop) : Bpl0Imp → U → Prop
  | .bot, _ => False
  | .imp α β, u => ∀ v, R u v → α.eval R v → β.eval R v

/-- Variable-free `K4_0^→` fragment: `φ ::= ⊥ | □(φ → φ)`. -/
inductive K40Imp : Type
  | bot : K40Imp
  | boxImp : K40Imp → K40Imp → K40Imp
  deriving DecidableEq, Repr

/-- Full variable-free modal logic `K_0` (`⊥`, `→`, `□`) with standard Kripke semantics. -/
inductive Modal0 : Type
  | bot : Modal0
  | imp : Modal0 → Modal0 → Modal0
  | box : Modal0 → Modal0
  deriving DecidableEq, Repr

/-- Standard Kripke semantics of `K_0` / `K4_0` on a frame `(U, R)`. -/
def Modal0.eval {U : Type*} (R : U → U → Prop) : Modal0 → U → Prop
  | .bot, _ => False
  | .imp α β, u => α.eval R u → β.eval R u
  | .box α, u => ∀ v, R u v → α.eval R v

/-- Embedding of `K4_0^→` into full modal syntax `K_0`. -/
def K40Imp.toModal : K40Imp → Modal0
  | .bot => .bot
  | .boxImp α β => .box (.imp α.toModal β.toModal)

/-- Syntax-tree node count of a `K4_0^→` formula. -/
def K40Imp.size : K40Imp → ℕ
  | .bot => 1
  | .boxImp α β => 1 + α.size + β.size

/-- Gödel–Tarski translation `GT' : BPL_0^⇒ → K4_0^→`. -/
def gtTrans : Bpl0Imp → K40Imp
  | .bot => .bot
  | .imp α β => .boxImp (gtTrans α) (gtTrans β)

lemma gtTrans_size (φ : Bpl0Imp) : (gtTrans φ).size = φ.size := by
  induction φ with
  | bot => rfl
  | imp α β ihα ihβ => simp [gtTrans, K40Imp.size, Bpl0Imp.size, ihα, ihβ]

lemma gtTrans_eval {U : Type*} (R : U → U → Prop) (φ : Bpl0Imp) (u : U) :
    Modal0.eval R (gtTrans φ).toModal u ↔ Bpl0Imp.eval R φ u := by
  induction φ generalizing u with
  | bot => rfl
  | imp α β ihα ihβ =>
    simp only [gtTrans, K40Imp.toModal, Modal0.eval, Bpl0Imp.eval]
    exact forall_congr' fun v => imp_congr_right fun _ => imp_congr (ihα v) (ihβ v)

lemma bpl_eval_top {U : Type*} (R : U → U → Prop) (u : U) :
    Bpl0Imp.eval R .top u :=
  fun _ _ h => h

/-! ## Section 2: Alternating Slice Graph Accessibility (`ASAGAP`) -/

/-- An instance of `ASAGAP` (Mundhenk–Weiss `arXiv:1107.1963v3`, §2):
    `m ≥ 2` even slices `1..m`, edges strictly from slice `i` to `i + 1`,
    every vertex in slices `1..m-1` having out-degree `≥ 1`, `s ∈ V_1`, `t ∈ V_m`. -/
structure ASAGAP (V : Type*) where
  m : ℕ
  hm : 2 ≤ m
  heven : m % 2 = 0
  sl : V → ℕ
  sl_ge : ∀ v, 1 ≤ sl v
  sl_le : ∀ v, sl v ≤ m
  edge : V → V → Prop
  edge_sl : ∀ u v, edge u v → sl v = sl u + 1
  out_pos : ∀ u, sl u < m → ∃ v, edge u v
  s : V
  t : V
  hs : sl s = 1
  ht : sl t = m

/-- Auxiliary recursion for `apath_G(w, t)` indexed by remaining distance `d = m - sl(w)`. -/
def ASAGAP.apathAt {V : Type*} (G : ASAGAP V) : ℕ → V → Prop
  | 0, w => w = G.t
  | d + 1, w =>
    if (G.m - (d + 1)) % 2 = 1 then
      ∃ v, G.edge w v ∧ G.apathAt d v
    else
      ∀ v, G.edge w v → G.apathAt d v

/-- Alternating accessibility predicate `apath_G(w, t)`. -/
def ASAGAP.apath {V : Type*} (G : ASAGAP V) (w : V) : Prop :=
  G.apathAt (G.m - G.sl w) w

lemma ASAGAP.apath_top {V : Type*} (G : ASAGAP V) {w : V} (hw : G.sl w = G.m) :
    G.apath w ↔ w = G.t := by
  simp [ASAGAP.apath, hw, ASAGAP.apathAt]

lemma ASAGAP.apath_odd {V : Type*} (G : ASAGAP V) {w : V}
    (hlt : G.sl w < G.m) (hodd : G.sl w % 2 = 1) :
    G.apath w ↔ ∃ v, G.edge w v ∧ G.apath v := by
  set d := G.m - G.sl w - 1
  have hd : G.m - G.sl w = d + 1 := by omega
  have hsub : G.m - (d + 1) = G.sl w := by omega
  simp only [ASAGAP.apath, hd, ASAGAP.apathAt, hsub, hodd, ↓reduceIte]
  refine exists_congr fun v => and_congr_right fun huv => ?_
  have hdv : G.m - G.sl v = d := by have := G.edge_sl w v huv; omega
  rw [hdv]

lemma ASAGAP.apath_even {V : Type*} (G : ASAGAP V) {w : V}
    (hlt : G.sl w < G.m) (heven : G.sl w % 2 = 0) :
    G.apath w ↔ ∀ v, G.edge w v → G.apath v := by
  set d := G.m - G.sl w - 1
  have hd : G.m - G.sl w = d + 1 := by omega
  have hsub : G.m - (d + 1) = G.sl w := by omega
  have hne : (G.m - (d + 1)) % 2 ≠ 1 := by omega
  simp only [ASAGAP.apath, hd, ASAGAP.apathAt, hne, ↓reduceIte]
  refine forall_congr' fun v => imp_congr_right fun huv => ?_
  have hdv : G.m - G.sl v = d := by have := G.edge_sl w v huv; omega
  rw [hdv]

/-! ## Section 3: The 5-State Gadget and Transitive Frame `(V ⊕ Gadget, frameRel G)` -/

/-- The 5 fresh gadget states `W = {a₁, a₂, b, c₁, c₂}`. -/
inductive Gadget : Type
  | a1 | a2 | b | c1 | c2
  deriving DecidableEq, Repr

instance : Fintype Gadget where
  elems := {.a1, .a2, .b, .c1, .c2}
  complete x := by cases x <;> simp

lemma card_gadget : Fintype.card Gadget = 5 := by decide

/-- Internal 4-edge relation `R_W = {(a₂, a₁), (c₂, c₁), (c₂, b), (b, b)}`. -/
def gadgetRel : Gadget → Gadget → Prop
  | .a2, .a1 => True
  | .c2, .c1 => True
  | .c2, .b => True
  | .b, .b => True
  | _, _ => False

/-- Pseudo-transitive closure `E' = E ∪ {(u, v) | sl(u) + 2 ≤ sl(v)}`. -/
def pseudoEdge {V : Type*} (G : ASAGAP V) (u v : V) : Prop :=
  G.edge u v ∨ G.sl u + 2 ≤ G.sl v

lemma pseudoEdge_sl_lt {V : Type*} (G : ASAGAP V) {u v : V} (h : pseudoEdge G u v) :
    G.sl u < G.sl v := by
  rcases h with he | h2
  · have := G.edge_sl u v he; omega
  · omega

/-- Accessibility relation `R*` on `U = V ⊕ Gadget`. -/
def frameRel {V : Type*} (G : ASAGAP V) : V ⊕ Gadget → V ⊕ Gadget → Prop
  | .inl u, .inl v => pseudoEdge G u v
  | .inr _, .inl _ => False
  | .inr x, .inr y => gadgetRel x y
  | .inl u, .inr y =>
    match y with
    | .c1 | .c2 | .b => True
    | .a1 | .a2 => u ≠ G.t

/-- **Lemma 1:** `(V ⊕ Gadget, frameRel G)` is transitive, nonempty, and has `|V| + 5` states. -/
theorem frameRel_transitive {V : Type*} (G : ASAGAP V) :
    ∀ x y z, frameRel G x y → frameRel G y z → frameRel G x z := by
  rintro (x | x) (y | y) (z | z) hxy hyz
  · have h1 := pseudoEdge_sl_lt G hxy
    have h2 := pseudoEdge_sl_lt G hyz
    exact Or.inr (by omega)
  · have h1 := pseudoEdge_sl_lt G hxy
    have hxt : x ≠ G.t := by
      intro h; subst h; have := G.ht; have := G.sl_le y; omega
    cases z <;> simp [frameRel, hxt]
  · exact hyz.elim
  · cases z <;> cases y <;> simp [frameRel, gadgetRel] at hxy hyz ⊢
    exact hxy
  · exact hxy.elim
  · exact hxy.elim
  · exact hyz.elim
  · cases x <;> cases y <;> cases z <;> simp [frameRel, gadgetRel] at hxy hyz ⊢

lemma card_frame_states {V : Type*} [Fintype V] :
    Fintype.card (V ⊕ Gadget) = Fintype.card V + 5 := by
  rw [Fintype.card_sum, card_gadget]

lemma frame_nonempty {V : Type*} : Nonempty (V ⊕ Gadget) :=
  ⟨.inr .a1⟩

/-! ## Section 4: The Variable-Free Implicational Formulas and Correctness -/

def gamma1 : Bpl0Imp := .imp .top .bot
def gamma2 : Bpl0Imp := .imp .top gamma1
def delta : Bpl0Imp := .imp gamma1 .bot
def beta1 : Bpl0Imp := .imp gamma2 gamma1
def beta2 : Bpl0Imp := .imp .top delta

/-- `thetaD d` represents `θ_{m - d}` (`thetaD 0 = θ_m = β₂`, `thetaD (d+1) = ⊤ ⇒ thetaD d`). -/
def thetaD : ℕ → Bpl0Imp
  | 0 => beta2
  | d + 1 => .imp .top (thetaD d)

/-- `psiD d` represents `ψ_{m - d}` (`psiD 0 = ψ_m = β₁`, `psiD (d+1) = psiD d ⇒ thetaD d`). -/
def psiD : ℕ → Bpl0Imp
  | 0 => beta1
  | d + 1 => .imp (psiD d) (thetaD d)

/-- Output `BPL_0^⇒` formula `ψ_1 = psiD (m - 1)` for an `m`-slice `ASAGAP` instance. -/
def psi (m : ℕ) : Bpl0Imp := psiD (m - 1)

/-- Explicit exact formula sizes (matching `O(m^2)` total size). -/
lemma thetaD_size (d : ℕ) : (thetaD d).size = 11 + 4 * d := by
  induction d with
  | zero => decide
  | succ d ih =>
    simp only [thetaD, Bpl0Imp.size, Bpl0Imp.top]
    omega

lemma psiD_size_le (d : ℕ) : (psiD d).size ≤ 2 * d * d + 12 * d + 15 := by
  induction d with
  | zero => decide
  | succ d ih =>
    simp only [psiD, Bpl0Imp.size, thetaD_size]
    nlinarith

lemma psi_size_le (m : ℕ) : (psi m).size ≤ 2 * m * m + 12 * m + 15 := by
  calc (psi m).size
      = (psiD (m - 1)).size := rfl
    _ ≤ 2 * (m - 1) * (m - 1) + 12 * (m - 1) + 15 := psiD_size_le (m - 1)
    _ ≤ 2 * m * m + 12 * m + 15 := by nlinarith [Nat.sub_le m 1]

/-- **Lemma 2:** Exact truth sets of `γ₁, γ₂, δ, β₂, β₁` in `(V ⊕ Gadget, frameRel G)`. -/
lemma eval_gamma1 {V : Type*} (G : ASAGAP V) (u : V ⊕ Gadget) :
    Bpl0Imp.eval (frameRel G) gamma1 u ↔ u = .inr .a1 ∨ u = .inr .c1 := by
  cases u with
  | inl v =>
    constructor
    · intro h; exact (h (.inr .c1) trivial (bpl_eval_top _ _)).elim
    · rintro (h | h) <;> cases h
  | inr w =>
    cases w
    · refine ⟨fun _ => Or.inl rfl, fun _ y hy _ => by cases y <;> cases hy⟩
    · exact ⟨fun h => (h (.inr .a1) trivial (bpl_eval_top _ _)).elim, fun h => by rcases h with h | h <;> cases h⟩
    · exact ⟨fun h => (h (.inr .b) trivial (bpl_eval_top _ _)).elim, fun h => by rcases h with h | h <;> cases h⟩
    · refine ⟨fun _ => Or.inr rfl, fun _ y hy _ => by cases y <;> cases hy⟩
    · exact ⟨fun h => (h (.inr .c1) trivial (bpl_eval_top _ _)).elim, fun h => by rcases h with h | h <;> cases h⟩

lemma eval_gamma2 {V : Type*} (G : ASAGAP V) (u : V ⊕ Gadget) :
    Bpl0Imp.eval (frameRel G) gamma2 u ↔ u = .inr .a1 ∨ u = .inr .a2 ∨ u = .inr .c1 := by
  cases u with
  | inl v =>
    constructor
    · intro h
      have hc2 := (eval_gamma1 G (.inr .c2)).mp (h (.inr .c2) trivial (bpl_eval_top _ _))
      rcases hc2 with h1 | h1 <;> cases h1
    · rintro (h | h | h) <;> cases h
  | inr w =>
    cases w
    · exact ⟨fun _ => Or.inl rfl, fun _ y hy _ => by cases y <;> cases hy⟩
    · refine ⟨fun _ => Or.inr (Or.inl rfl), fun _ y hy _ => ?_⟩
      rcases y with v | z
      · exact hy.elim
      · cases z <;> simp [frameRel, gadgetRel] at hy
        exact (eval_gamma1 G (.inr .a1)).mpr (Or.inl rfl)
    · refine ⟨fun h => ?_, fun h => by rcases h with h | h | h <;> cases h⟩
      have hb := (eval_gamma1 G (.inr .b)).mp (h (.inr .b) trivial (bpl_eval_top _ _))
      rcases hb with h1 | h1 <;> cases h1
    · exact ⟨fun _ => Or.inr (Or.inr rfl), fun _ y hy _ => by cases y <;> cases hy⟩
    · refine ⟨fun h => ?_, fun h => by rcases h with h | h | h <;> cases h⟩
      have hb := (eval_gamma1 G (.inr .b)).mp (h (.inr .b) trivial (bpl_eval_top _ _))
      rcases hb with h1 | h1 <;> cases h1

lemma eval_delta {V : Type*} (G : ASAGAP V) (u : V ⊕ Gadget) :
    Bpl0Imp.eval (frameRel G) delta u ↔ u = .inr .a1 ∨ u = .inr .c1 ∨ u = .inr .b := by
  cases u with
  | inl v =>
    constructor
    · intro h
      exact (h (.inr .c1) trivial ((eval_gamma1 G (.inr .c1)).mpr (Or.inr rfl))).elim
    · rintro (h | h | h) <;> cases h
  | inr w =>
    cases w
    · exact ⟨fun _ => Or.inl rfl, fun _ y hy _ => by cases y <;> cases hy⟩
    · exact ⟨fun h => (h (.inr .a1) trivial ((eval_gamma1 G (.inr .a1)).mpr (Or.inl rfl))).elim,
        fun h => by rcases h with h | h | h <;> cases h⟩
    · refine ⟨fun _ => Or.inr (Or.inr rfl), fun _ y hy hg => ?_⟩
      rcases y with v | z
      · exact hy.elim
      · cases z <;> simp [frameRel, gadgetRel] at hy
        rcases (eval_gamma1 G (.inr .b)).mp hg with h1 | h1 <;> cases h1
    · exact ⟨fun _ => Or.inr (Or.inl rfl), fun _ y hy _ => by cases y <;> cases hy⟩
    · exact ⟨fun h => (h (.inr .c1) trivial ((eval_gamma1 G (.inr .c1)).mpr (Or.inr rfl))).elim,
        fun h => by rcases h with h | h | h <;> cases h⟩

lemma eval_beta2 {V : Type*} (G : ASAGAP V) (u : V ⊕ Gadget) :
    Bpl0Imp.eval (frameRel G) beta2 u ↔ ∃ w : Gadget, u = .inr w := by
  cases u with
  | inl v =>
    constructor
    · intro h
      have hc2 := (eval_delta G (.inr .c2)).mp (h (.inr .c2) trivial (bpl_eval_top _ _))
      rcases hc2 with h1 | h1 | h1 <;> cases h1
    · rintro ⟨_, h⟩; cases h
  | inr w =>
    refine ⟨fun _ => ⟨w, rfl⟩, fun _ y hy _ => ?_⟩
    rcases y with v | z
    · exact hy.elim
    · rw [eval_delta]
      cases w <;> cases z <;> simp [frameRel, gadgetRel] at hy ⊢

lemma eval_beta1 {V : Type*} (G : ASAGAP V) (u : V ⊕ Gadget) :
    Bpl0Imp.eval (frameRel G) beta1 u ↔ (u = .inl G.t ∨ ∃ w : Gadget, u = .inr w) := by
  cases u with
  | inl v =>
    constructor
    · intro h
      left; congr 1
      by_contra hne
      have hg2 : Bpl0Imp.eval (frameRel G) gamma2 (.inr .a2) :=
        (eval_gamma2 G (.inr .a2)).mpr (Or.inr (Or.inl rfl))
      have hg1 := (eval_gamma1 G (.inr .a2)).mp (h (.inr .a2) hne hg2)
      rcases hg1 with h1 | h1 <;> cases h1
    · rintro (h | ⟨_, h⟩)
      · cases h
        intro y hy hg2
        rw [eval_gamma2] at hg2
        rw [eval_gamma1]
        rcases hg2 with rfl | rfl | rfl
        · exact Or.inl rfl
        · exact absurd rfl hy
        · exact Or.inr rfl
      · cases h
  | inr w =>
    refine ⟨fun _ => Or.inr ⟨w, rfl⟩, fun _ y hy hg2 => ?_⟩
    rw [eval_gamma2] at hg2
    rw [eval_gamma1]
    rcases hg2 with rfl | rfl | rfl
    · exact Or.inl rfl
    · cases w <;> cases hy
    · exact Or.inr rfl

/-- **Lemma 3 (Slice yardsticks):** `u ⊨ θ_{m - d}` iff `u ∈ W` or `u ∈ V` with `m - d < sl(u)`. -/
lemma eval_thetaD {V : Type*} (G : ASAGAP V) (d : ℕ) (hd : d < G.m) (u : V ⊕ Gadget) :
    Bpl0Imp.eval (frameRel G) (thetaD d) u ↔
      match u with
      | .inr _ => True
      | .inl v => G.m - d < G.sl v := by
  induction d generalizing u with
  | zero =>
    rw [thetaD, eval_beta2]
    cases u with
    | inl v =>
      have := G.sl_le v
      simp [show ¬ G.m < G.sl v by omega]
    | inr w => simp
  | succ d ih =>
    simp only [thetaD, Bpl0Imp.eval]
    cases u with
    | inr w =>
      simp only [iff_true]
      intro y hy _
      rcases y with v | z
      · exact hy.elim
      · exact (ih (by omega) (.inr z)).mpr trivial
    | inl v =>
      constructor
      · intro h
        by_contra hle
        have hvlt : G.sl v < G.m := by omega
        rcases G.out_pos v hvlt with ⟨v', hv'⟩
        have hrel : frameRel G (.inl v) (.inl v') := Or.inl hv'
        have hsat := (ih (by omega) (.inl v')).mp (h (.inl v') hrel (bpl_eval_top _ _))
        have hsl' := G.edge_sl v v' hv'
        omega
      · intro hgt y hy _
        rw [ih (by omega) y]
        rcases y with v' | z
        · have hlt := pseudoEdge_sl_lt G hy
          omega
        · trivial

/-- **Lemma 4 (Alternating path equivalence):** For `w ∈ V` with `d = m - sl(w)`:
    `w ⊨ ψ_{m - d} ↔ apath(w)` if `sl(w)` is even, and `↔ ¬ apath(w)` if `sl(w)` is odd. -/
lemma eval_psiD_iff {V : Type*} (G : ASAGAP V) (d : ℕ) (hd : d < G.m) :
    ∀ w : V, G.sl w = G.m - d →
      ((G.m - d) % 2 = 0 → (Bpl0Imp.eval (frameRel G) (psiD d) (.inl w) ↔ G.apath w)) ∧
      ((G.m - d) % 2 = 1 → (Bpl0Imp.eval (frameRel G) (psiD d) (.inl w) ↔ ¬ G.apath w)) := by
  induction d with
  | zero =>
    intro w hw
    have hwm : G.sl w = G.m := by omega
    refine ⟨fun _ => ?_, fun hodd => by have := G.heven; omega⟩
    rw [psiD, eval_beta1, G.apath_top hwm]
    simp
  | succ d ih =>
    intro w hw
    have hwlt : G.sl w < G.m := by omega
    have hnot_psi : ¬ Bpl0Imp.eval (frameRel G) (psiD (d + 1)) (.inl w) ↔
        ∃ v : V, G.edge w v ∧ Bpl0Imp.eval (frameRel G) (psiD d) (.inl v) := by
      simp only [psiD, Bpl0Imp.eval, not_forall]
      constructor
      · rintro ⟨y, hrel, hpsi, hntheta⟩
        rw [eval_thetaD G d (by omega) y] at hntheta
        rcases y with v | z
        · rcases hrel with hedge | hskip
          · exact ⟨v, hedge, hpsi⟩
          · omega
        · exact absurd trivial hntheta
      · rintro ⟨v, hedge, hpsi⟩
        refine ⟨.inl v, Or.inl hedge, hpsi, ?_⟩
        rw [eval_thetaD G d (by omega) (.inl v)]
        have := G.edge_sl w v hedge
        omega
    constructor
    · intro hev
      have hodd' : (G.m - d) % 2 = 1 := by omega
      rw [G.apath_even hwlt (by omega), ← not_iff_not, hnot_psi]
      push Not
      constructor
      · rintro ⟨v, hedge, hpsi⟩
        have hvsl : G.sl v = G.m - d := by have := G.edge_sl w v hedge; omega
        exact ⟨v, hedge, ((ih (by omega) v hvsl).2 hodd').mp hpsi⟩
      · rintro ⟨v, hedge, hna⟩
        have hvsl : G.sl v = G.m - d := by have := G.edge_sl w v hedge; omega
        exact ⟨v, hedge, ((ih (by omega) v hvsl).2 hodd').mpr hna⟩
    · intro hodd
      have hev' : (G.m - d) % 2 = 0 := by omega
      rw [G.apath_odd hwlt (by omega)]
      rw [← not_iff_not, hnot_psi, not_not]
      constructor
      · rintro ⟨v, hedge, hpsi⟩
        have hvsl : G.sl v = G.m - d := by have := G.edge_sl w v hedge; omega
        exact ⟨v, hedge, ((ih (by omega) v hvsl).1 hev').mp hpsi⟩
      · rintro ⟨v, hedge, hap⟩
        have hvsl : G.sl v = G.m - d := by have := G.edge_sl w v hedge; omega
        exact ⟨v, hedge, ((ih (by omega) v hvsl).1 hev').mpr hap⟩

/-! ## Section 5: Main Theorems (`FE(BPL_0^⇒)` and `FE(K4_0^→)`) -/

/-- **Main Theorem 1 (`FE(BPL_0^⇒)` reduction correctness & quadratic formula size):**
    For every `ASAGAP` instance `G` over a finite vertex type `V`, the frame
    `(V ⊕ Gadget, frameRel G)` is nonempty, finite of size `|V| + 5`, and transitive;
    the variable-free implicational formula `psi G.m` has size `≤ 2 m^2 + 12 m + 15`;
    and `s ⊨_{BPL} psi G.m ↔ ¬ apath_G(s, t)`. -/
theorem theorem_bpl0_imp_reduction {V : Type*} [Fintype V] (G : ASAGAP V) :
    (∀ x y z, frameRel G x y → frameRel G y z → frameRel G x z) ∧
    Fintype.card (V ⊕ Gadget) = Fintype.card V + 5 ∧
    (psi G.m).size ≤ 2 * G.m * G.m + 12 * G.m + 15 ∧
    (Bpl0Imp.eval (frameRel G) (psi G.m) (.inl G.s) ↔ ¬ G.apath G.s) := by
  have hm := G.hm
  refine ⟨frameRel_transitive G, card_frame_states, psi_size_le G.m, ?_⟩
  exact (eval_psiD_iff G (G.m - 1) (by omega) G.s (by rw [G.hs]; omega)).2 (by omega)

/-- **Main Theorem 2 (`FE(K4_0^→)` reduction correctness & quadratic formula size):**
    Applying the Gödel–Tarski translation `gtTrans` yields a `K4_0^→` formula
    `gtTrans (psi G.m)` of identical size `≤ 2 m^2 + 12 m + 15` such that under
    standard Kripke semantics of `K4`, `s ⊨_{K4} GT'(psi G.m) ↔ ¬ apath_G(s, t)`. -/
theorem theorem_k40_imp_reduction {V : Type*} [Fintype V] (G : ASAGAP V) :
    (∀ x y z, frameRel G x y → frameRel G y z → frameRel G x z) ∧
    Fintype.card (V ⊕ Gadget) = Fintype.card V + 5 ∧
    (gtTrans (psi G.m)).size ≤ 2 * G.m * G.m + 12 * G.m + 15 ∧
    (Modal0.eval (frameRel G) (gtTrans (psi G.m)).toModal (.inl G.s) ↔ ¬ G.apath G.s) := by
  have ⟨htr, hcard, hsize, hbpl⟩ := theorem_bpl0_imp_reduction G
  exact ⟨htr, hcard, by rwa [gtTrans_size], (gtTrans_eval _ _ _).trans hbpl⟩

/-- Computable decidability witness for `FE(BPL_0^⇒)` and `FE(K4_0^→)` on any finite frame. -/
instance instDecidableBplEval {U : Type*} [Fintype U] (R : U → U → Prop) [DecidableRel R] :
    ∀ (φ : Bpl0Imp) (u : U), Decidable (Bpl0Imp.eval R φ u)
  | .bot, _ => inferInstanceAs (Decidable False)
  | .imp α β, u => by
    letI : ∀ v, Decidable (Bpl0Imp.eval R α v) := instDecidableBplEval R α
    letI : ∀ v, Decidable (Bpl0Imp.eval R β v) := instDecidableBplEval R β
    exact inferInstanceAs (Decidable (∀ v, R u v → Bpl0Imp.eval R α v → Bpl0Imp.eval R β v))

/-- Non-vacuity witnesses: minimal `m = 2` YES and NO instances of `ASAGAP`. -/
lemma asagap_nonvacuous :
    (∃ G : ASAGAP (Fin 2), G.apath G.s) ∧ (∃ G : ASAGAP (Fin 3), ¬ G.apath G.s) := by
  refine ⟨⟨⟨2, le_rfl, rfl, fun i => if i = 0 then 1 else 2,
      fun i => by fin_cases i <;> decide,
      fun i => by fin_cases i <;> decide,
      fun i j => i = 0 ∧ j = 1,
      fun i j ⟨hi, hj⟩ => by subst hi; subst hj; rfl,
      fun i hi => by fin_cases i <;> first | exact ⟨1, rfl, rfl⟩ | simp at hi,
      0, 1, rfl, rfl⟩, ?_⟩,
    ⟨⟨2, le_rfl, rfl, fun i => if i = 0 then 1 else 2,
      fun i => by fin_cases i <;> decide,
      fun i => by fin_cases i <;> decide,
      fun i j => i = 0 ∧ j = 2,
      fun i j ⟨hi, hj⟩ => by subst hi; subst hj; rfl,
      fun i hi => by fin_cases i <;> first | exact ⟨2, rfl, rfl⟩ | simp at hi,
      0, 1, rfl, rfl⟩, ?_⟩⟩
  · simp [ASAGAP.apath, ASAGAP.apathAt]
  · simp [ASAGAP.apath, ASAGAP.apathAt]

end OpenMath.Mundhenk11071963Bpl0K40Impl
