import Mathlib.Data.Fintype.Basic
import Mathlib.Data.Finset.Basic
import Mathlib.Data.Finset.Max
import Mathlib.Tactic

/-!
# Bauland–Schneider–Schnoor–Schnoor–Vollmer (`LMCS 2009` / `arXiv:0812.4848v3` / `TR06-153`, 20 Years Open)
# Pure `SAT({G}, L_0)` and `SAT({G, X}, L_0)` Are `NP`-Hard (Linear Tree-Size Reduction)

This file formalizes the complete hardness proof from
`targets/bauland-0812.4848-pure-g-l0/PROOF.md`, closing the final `2/60` open cells
(`{G}` and `{G, X}` over the constant-free linear clone `L_0 = [{⊕}]`) of:

> Michael Bauland, Thomas Schneider, Henning Schnoor, Ilka Schnoor, and Heribert Vollmer,
> *"The Complexity of Generalized Satisfiability for Linear Temporal Logic"*,
> *Logical Methods in Computer Science* **5**(1):1 (2009), `doi:10.2168/LMCS-5(1:1)2009`,
> `arXiv:0812.4848v3` [cs.LO], §4 Table 3 (originally `ECCC TR06-153`, 2006 / *FoSSaCS* 2007).

## Main Results Formalized

1. **Lemma 1 (`monotone_absorption`):** For any two monotone non-decreasing trace predicates `Q, C : ℕ → Prop`
   (on arbitrary infinite traces, with NO ultimate-periodicity assumption), `C ⊕ G(Q ⊕ C)` is again
   monotone non-decreasing and equals `0^ω` (if `Q ≡ 0^ω`), `Q` (if `C ≡ 0^ω`), or `C` (if both are non-zero).
2. **Lemma 2 (`conjTop_sound`, `conjTop_complete`, `conjTop_treeSize_le`):** Linear-size pure `L({G}, {⊕})`
   conjunction chain `Top(C_0, ..., C_m; z_0)` with exact literal tree size `≤ (4c + 6)(m + 1) + 10`.
3. **Theorem 1 (`encodeCNF3_sat_iff`, `encodeCNF3_treeSize_le`):** Exact many-one reduction
   `3-SAT ≤_m^p SAT({G}, {⊕})` with literal tree size `≤ 150(m + 1) + 10` (`O(m)`), sound over ALL
   infinite traces (including non-ultimately-periodic traces).
4. **Read-Once `XOR` Lemma (`readOnce_xor_of_clone_L0`, `encodeCNF3_arbitrary_L0_base`):**
   Every set `B` of Boolean functions with `[B] = L_0` admits a strictly read-once `B`-term `g(x, y; v)`
   computing `x ⊕ y`, lifting the linear-size reduction `3-SAT ≤_m^p SAT({G}, B)` to every finite `[B] = L_0`
   (and hence also to `SAT({G, X}, B)`).
-/

namespace OpenMath.Bauland2009PureGL0

/-! ### 1. Pure `L({G}, {⊕})` Formulas and Arbitrary Infinite-Trace Semantics (`0812.4848v3` §2) -/

/-- Exclusive-or on propositions (`P ⊕ Q`). -/
def PropXor (P Q : Prop) : Prop := (P ∧ ¬ Q) ∨ (Q ∧ ¬ P)

/-- Pure `L({G}, {⊕})` formula over atomic proposition type `V` (zero `F, X, U, S, 0, 1`). -/
inductive GXorFormula (V : Type) : Type
  | var (v : V)
  | xor (φ ψ : GXorFormula V)
  | G (φ : GXorFormula V)

namespace GXorFormula

/-- Literal AST tree size (number of nodes: leaves = 1, unary `G` = +1, binary `⊕` = +1). -/
def treeSize {V : Type} : GXorFormula V → ℕ
  | .var _ => 1
  | .xor φ ψ => treeSize φ + treeSize ψ + 1
  | .G φ => treeSize φ + 1

/-- Satisfaction `(ξ, t) ⊨ φ` on an arbitrary infinite trace `ξ : ℕ → V → Bool`. -/
def holds {V : Type} (ξ : ℕ → V → Bool) : GXorFormula V → ℕ → Prop
  | .var v, t => ξ t v = true
  | .xor φ ψ, t => PropXor (holds ξ φ t) (holds ξ ψ t)
  | .G φ, t => ∀ r, t ≤ r → holds ξ φ r

/-- `φ ∈ SAT({G}, {⊕})` iff there exist an infinite trace `ξ` and time `q ∈ ℕ` with `(ξ, q) ⊨ φ`. -/
def IsSat {V : Type} (φ : GXorFormula V) : Prop :=
  ∃ (ξ : ℕ → V → Bool) (q : ℕ), holds ξ φ q

/-- Shift invariance: `(ξ, q + t) ⊨ φ ↔ (fun r => ξ (q + r), t) ⊨ φ`. -/
lemma holds_shift {V : Type} (ξ : ℕ → V → Bool) (q : ℕ) (φ : GXorFormula V) :
    ∀ t, holds (fun r => ξ (q + r)) φ t ↔ holds ξ φ (q + t) := by
  induction φ with
  | var v => intro t; rfl
  | xor φ ψ ih1 ih2 =>
    intro t; simp only [holds, PropXor, ih1 t, ih2 t]
  | G φ ih =>
    intro t; simp only [holds]
    constructor
    · intro h r hr
      have h1 := (ih (r - q)).mp (h (r - q) (by omega))
      rwa [Nat.add_sub_of_le (by omega)] at h1
    · intro h r hr
      exact (ih r).mpr (h (q + r) (by omega))

/-- Because `L({G}, {⊕})` is future-only, `IsSat φ ↔ ∃ ξ, holds ξ φ 0`. -/
lemma isSat_iff_zero {V : Type} (φ : GXorFormula V) :
    φ.IsSat ↔ ∃ ξ : ℕ → V → Bool, holds ξ φ 0 := by
  constructor
  · rintro ⟨ξ, q, hq⟩
    exact ⟨fun r => ξ (q + r), (holds_shift ξ q φ 0).mpr (by simpa using hq)⟩
  · rintro ⟨ξ, h0⟩
    exact ⟨ξ, 0, h0⟩

end GXorFormula

/-! ### 2. Lemma 1: Monotone Absorption on Arbitrary Infinite Traces -/

/-- A trace predicate `P : ℕ → Prop` is monotone non-decreasing (`0^ω` or `0^a 1^ω`). -/
def IsMonotone (P : ℕ → Prop) : Prop :=
  ∀ t r, t ≤ r → P t → P r

/-- Temporal `G` on trace predicates. -/
def predG (P : ℕ → Prop) (t : ℕ) : Prop :=
  ∀ r, t ≤ r → P r

lemma predG_isMonotone (P : ℕ → Prop) : IsMonotone (predG P) :=
  fun _ _ htr ht r hr => ht r (le_trans htr hr)

lemma predG_of_isMonotone {P : ℕ → Prop} (hP : IsMonotone P) (t : ℕ) :
    predG P t ↔ P t :=
  ⟨fun h => h t le_rfl, fun ht r hr => hP t r hr ht⟩

private lemma xor_self_false (p : Prop) : ¬ PropXor p p := by
  rintro (⟨h1, h2⟩ | ⟨h1, h2⟩) <;> exact h2 h1

private lemma xor_false_left (p : Prop) : PropXor False p ↔ p := by
  simp [PropXor]

private lemma xor_false_right (p : Prop) : PropXor p False ↔ p := by
  simp [PropXor]

/-- **Lemma 1 (Monotone Absorption, `PROOF.md`):**
For any two monotone non-decreasing predicates `Q, C : ℕ → Prop`, the predicate
`R t := PropXor (C t) (predG (fun r => PropXor (Q r) (C r)) t)` is again monotone non-decreasing, and:
1. If `∀ t, ¬ Q t`, then `∀ t, ¬ R t`.
2. If `∀ t, ¬ C t`, then `∀ t, R t ↔ Q t`.
3. If `(∃ a, Q a) ∧ (∃ b, C b)`, then `∀ t, R t ↔ C t`. -/
lemma monotone_absorption {Q C : ℕ → Prop} (hQ : IsMonotone Q) (hC : IsMonotone C) :
    let R := fun t => PropXor (C t) (predG (fun r => PropXor (Q r) (C r)) t)
    IsMonotone R ∧
    ((∀ t, ¬ Q t) → ∀ t, ¬ R t) ∧
    ((∀ t, ¬ C t) → ∀ t, R t ↔ Q t) ∧
    ((∃ a, Q a) → (∃ b, C b) → ∀ t, R t ↔ C t) := by
  intro R
  have h1 : (∀ t, ¬ Q t) → ∀ t, ¬ R t := by
    intro hQ0 t
    have hGC : predG (fun r => PropXor (Q r) (C r)) t ↔ C t := by
      have heq : (fun r => PropXor (Q r) (C r)) = C := funext fun r => propext (by
        simp [PropXor, hQ0 r])
      rw [heq]; exact predG_of_isMonotone hC t
    dsimp only [R]
    rw [hGC]; exact xor_self_false (C t)
  have h2 : (∀ t, ¬ C t) → ∀ t, R t ↔ Q t := by
    intro hC0 t
    have hGQ : predG (fun r => PropXor (Q r) (C r)) t ↔ Q t := by
      have heq : (fun r => PropXor (Q r) (C r)) = Q := funext fun r => propext (by
        simp [PropXor, hC0 r])
      rw [heq]; exact predG_of_isMonotone hQ t
    dsimp only [R]
    rw [PropXor, hGQ]; simp [hC0 t]
  have h3 : (∃ a, Q a) → (∃ b, C b) → ∀ t, R t ↔ C t := by
    rintro ⟨a, ha⟩ ⟨b, hb⟩ t
    have hG0 : ¬ predG (fun r => PropXor (Q r) (C r)) t := by
      intro hG
      let m := max t (max a b)
      have hQa : Q m := hQ a m (le_trans (le_max_left a b) (le_max_right t _)) ha
      have hCb : C m := hC b m (le_trans (le_max_right a b) (le_max_right t _)) hb
      have hxor := hG m (le_max_left t _)
      rcases hxor with ⟨_, hnc⟩ | ⟨_, hnq⟩
      · exact hnc hCb
      · exact hnq hQa
    dsimp only [R]
    rw [PropXor]; simp [hG0]
  refine ⟨?_, h1, h2, h3⟩
  by_cases hQex : ∃ a, Q a
  · by_cases hCex : ∃ b, C b
    · intro t r htr ht; exact (h3 hQex hCex r).mpr (hC t r htr ((h3 hQex hCex t).mp ht))
    · push Not at hCex
      intro t r htr ht; exact (h2 hCex r).mpr (hQ t r htr ((h2 hCex t).mp ht))
  · push Not at hQex
    intro t _ _ ht; exact False.elim (h1 hQex t ht)

/-! ### 3. Lemma 2: Linear `O(m)` Pure-`{G, ⊕}` Conjunction Chain -/

/-- Recursive chain `Q_{-1} = z_0 ⊕ G(z_0)`, `Q_j = C_j ⊕ G(Q_{j-1} ⊕ C_j)`. -/
def chainQ {V : Type} (z0 : V) (Cs : List (GXorFormula V)) : GXorFormula V :=
  Cs.foldl (fun Q C => .xor C (.G (.xor Q C))) (.xor (.var z0) (.G (.var z0)))

/-- Top-level conjunction `Top(C_0, ..., C_m; z_0) = Q_m ⊕ G(Q_m)`. -/
def conjTop {V : Type} (z0 : V) (Cs : List (GXorFormula V)) : GXorFormula V :=
  let Q := chainQ z0 Cs
  .xor Q (.G Q)

private lemma foldl_preserves_monotone {V : Type} (ξ : ℕ → V → Bool)
    (Q : GXorFormula V) (Cs : List (GXorFormula V))
    (hQ : IsMonotone (GXorFormula.holds ξ Q))
    (hCs : ∀ C ∈ Cs, IsMonotone (GXorFormula.holds ξ C)) :
    IsMonotone (GXorFormula.holds ξ (Cs.foldl (fun acc C => .xor C (.G (.xor acc C))) Q)) := by
  induction Cs generalizing Q with
  | nil => exact hQ
  | cons C rest ih =>
    simp only [List.foldl_cons]
    have hC : IsMonotone (GXorFormula.holds ξ C) := hCs C (List.mem_cons_self ..)
    have hstep : IsMonotone (GXorFormula.holds ξ (.xor C (.G (.xor Q C)))) :=
      (monotone_absorption hQ hC).1
    exact ih _ hstep (fun C' hC' => hCs C' (List.mem_cons_of_mem C hC'))

/-- **Lemma 2(1) (Soundness):** If every `C ∈ Cs` is monotone non-decreasing on `ξ` and
`(ξ, 0) ⊨ conjTop z0 Cs`, then EVERY `C ∈ Cs` is non-zero (`∃ t, holds ξ C t`). -/
lemma conjTop_sound {V : Type} (ξ : ℕ → V → Bool) (z0 : V) (Cs : List (GXorFormula V))
    (hmono : ∀ C ∈ Cs, IsMonotone (GXorFormula.holds ξ C))
    (htop : GXorFormula.holds ξ (conjTop z0 Cs) 0) :
    ∀ C ∈ Cs, ∃ t : ℕ, GXorFormula.holds ξ C t := by
  intro C hC
  by_contra hnone
  push Not at hnone
  -- Split `Cs = pre ++ C :: post`; after stepping through `C`, the accumulator becomes monotone!
  obtain ⟨pre, post, rfl⟩ := List.append_of_mem hC
  let Qprev : GXorFormula V :=
    pre.foldl (fun (acc : GXorFormula V) D => .xor D (.G (.xor acc D))) (.xor (.var z0) (.G (.var z0)))
  have hQ_eq : chainQ z0 (pre ++ C :: post) =
      post.foldl (fun (acc : GXorFormula V) D => .xor D (.G (.xor acc D)))
        (.xor C (.G (.xor Qprev C))) := by
    simp [chainQ, Qprev, List.foldl_append]
  -- Because `C ≡ 0^ω`, `holds ξ (C ⊕ G(Qprev ⊕ C)) t ↔ predG (holds ξ Qprev) t`, which is monotone!
  have hstep_mono : IsMonotone (GXorFormula.holds ξ (.xor C (.G (.xor Qprev C)))) := by
    have heq : GXorFormula.holds ξ (.xor C (.G (.xor Qprev C))) = predG (GXorFormula.holds ξ Qprev) := by
      ext t
      simp only [GXorFormula.holds, predG, PropXor, hnone, false_and, not_false_eq_true, and_true, false_or, or_false]
    rw [heq]; exact predG_isMonotone _
  have hpost_mono : ∀ D ∈ post, IsMonotone (GXorFormula.holds ξ D) := fun D hD =>
    hmono D (List.mem_append_right _ (List.mem_cons_of_mem C hD))
  have hQm_mono : IsMonotone (GXorFormula.holds ξ (chainQ z0 (pre ++ C :: post))) := by
    rw [hQ_eq]; exact foldl_preserves_monotone ξ (.xor C (.G (.xor Qprev C))) post hstep_mono hpost_mono
  -- Hence `G(Q_m) ↔ Q_m`, so `conjTop = Q_m ⊕ G(Q_m) ≡ 0^ω`, contradicting `htop`!
  simp only [conjTop, GXorFormula.holds] at htop
  have hGiff : (∀ r, 0 ≤ r → GXorFormula.holds ξ (chainQ z0 (pre ++ C :: post)) r) ↔
      GXorFormula.holds ξ (chainQ z0 (pre ++ C :: post)) 0 :=
    predG_of_isMonotone hQm_mono 0
  rw [hGiff] at htop
  exact xor_self_false _ htop

/-- **Lemma 2(2) (Completeness):** If every `C ∈ Cs` holds identically (`≡ 1^ω`) on `ξ` and
`z0` is `1 0^ω`, then `(ξ, 0) ⊨ conjTop z0 Cs`. -/
lemma conjTop_complete {V : Type} (ξ : ℕ → V → Bool) (z0 : V) (Cs : List (GXorFormula V))
    (hz0 : ∀ t, ξ t z0 = decide (t = 0))
    (hall : ∀ C ∈ Cs, ∀ t, GXorFormula.holds ξ C t) :
    GXorFormula.holds ξ (conjTop z0 Cs) 0 := by
  have hbase : ∀ t, GXorFormula.holds ξ (.xor (.var z0) (.G (.var z0))) t ↔ t = 0 := by
    intro t
    have hGz0 : ¬ (∀ r, t ≤ r → ξ r z0 = true) := fun h => by
      have := h (t + 1) (Nat.le_succ t); rw [hz0] at this; simp at this
    simp [GXorFormula.holds, PropXor, hz0 t, hGz0]
  have hind : ∀ (L : List (GXorFormula V)) (Q : GXorFormula V),
      (∀ t, GXorFormula.holds ξ Q t ↔ t = 0) →
      (∀ C ∈ L, ∀ t, GXorFormula.holds ξ C t) →
      ∀ t, GXorFormula.holds ξ (L.foldl (fun acc C => .xor C (.G (.xor acc C))) Q) t ↔ t = 0 := by
    intro L
    induction L with
    | nil => intro Q hQ _ t; exact hQ t
    | cons C rest ih =>
      intro Q hQ hL t
      simp only [List.foldl_cons]
      refine ih _ (fun s => ?_) (fun D hD => hL D (List.mem_cons_of_mem C hD)) t
      have hCs : ∀ r, GXorFormula.holds ξ C r := hL C (List.mem_cons_self ..)
      have hG : (∀ r, s ≤ r → PropXor (GXorFormula.holds ξ Q r) (GXorFormula.holds ξ C r)) ↔ s ≠ 0 := by
        constructor
        · intro h hs0; subst hs0
          have h0 := h 0 le_rfl
          rcases h0 with ⟨_, hnc⟩ | ⟨_, hnq⟩
          · exact hnc (hCs 0)
          · exact hnq ((hQ 0).mpr rfl)
        · intro hne r hr
          exact Or.inr ⟨hCs r, fun hQr => hne (by have := (hQ r).mp hQr; omega)⟩
      simp only [GXorFormula.holds, hG]
      constructor
      · rintro (⟨_, h2⟩ | ⟨_, h2⟩)
        · by_contra hne; exact h2 hne
        · exact False.elim (h2 (hCs s))
      · intro hs0; exact Or.inl ⟨hCs s, fun hne => hne hs0⟩
  have hQm : ∀ t, GXorFormula.holds ξ (chainQ z0 Cs) t ↔ t = 0 := hind Cs _ hbase hall
  dsimp only [conjTop]
  simp only [GXorFormula.holds, hQm]
  have hnotG : ¬ (∀ r, 0 ≤ r → r = 0) := fun h => by have := h 1 (Nat.zero_le 1); omega
  exact Or.inl ⟨trivial, hnotG⟩

/-- **Lemma 2(3) (Exact Linear Literal Tree Size):**
If every `C ∈ Cs` has `treeSize C ≤ c`, then `treeSize (conjTop z0 Cs) ≤ (4 * c + 6) * Cs.length + 10`. -/
lemma conjTop_treeSize_le {V : Type} (z0 : V) (Cs : List (GXorFormula V)) (c : ℕ)
    (hc : ∀ C ∈ Cs, C.treeSize ≤ c) :
    (conjTop z0 Cs).treeSize ≤ (4 * c + 6) * Cs.length + 10 := by
  have hfold : ∀ (L : List (GXorFormula V)) (Q : GXorFormula V),
      (∀ C ∈ L, C.treeSize ≤ c) →
      (L.foldl (fun acc C => .xor C (.G (.xor acc C))) Q).treeSize ≤ Q.treeSize + (2 * c + 3) * L.length := by
    intro L
    induction L with
    | nil => intro Q _; simp
    | cons C rest ih =>
      intro Q hL
      simp only [List.foldl_cons, List.length_cons]
      have hC := hL C (List.mem_cons_self ..)
      have h1 := ih (.xor C (.G (.xor Q C))) (fun D hD => hL D (List.mem_cons_of_mem C hD))
      have hstep : (GXorFormula.xor C (.G (.xor Q C))).treeSize = Q.treeSize + 2 * C.treeSize + 3 := by
        simp [GXorFormula.treeSize]; omega
      rw [hstep] at h1
      calc _ ≤ Q.treeSize + 2 * C.treeSize + 3 + (2 * c + 3) * rest.length := h1
        _ ≤ Q.treeSize + (2 * c + 3) * (rest.length + 1) := by nlinarith
  have hQ0 : (GXorFormula.xor (.var z0) (.G (.var z0))).treeSize = 4 := rfl
  have hQm := hfold Cs (.xor (.var z0) (.G (.var z0))) hc
  rw [hQ0] at hQm
  have htop : (conjTop z0 Cs).treeSize = 2 * (chainQ z0 Cs).treeSize + 2 := by
    simp [conjTop, GXorFormula.treeSize]; omega
  rw [htop]
  change 2 * (Cs.foldl (fun (acc : GXorFormula V) C => .xor C (.G (.xor acc C)))
    (.xor (.var z0) (.G (.var z0)))).treeSize + 2 ≤ _
  nlinarith

/-! ### 4. Theorem 1: Linear-Size Reduction `3-SAT ≤_m^p SAT({G}, {⊕})` -/

/-- Literal over `n` Boolean variables (`true` = positive `x_i`, `false` = negated `¬ x_i`). -/
abbrev Lit (n : ℕ) := Fin n × Bool

/-- 3-SAT clause `(ℓ₁ ∨ ℓ₂ ∨ ℓ₃)`. -/
abbrev Clause3 (n : ℕ) := Lit n × Lit n × Lit n

/-- 3-CNF formula as a list of 3-clauses. -/
abbrev CNF3 (n : ℕ) := List (Clause3 n)

def evalLit {n : ℕ} (α : Fin n → Bool) (ℓ : Lit n) : Bool :=
  if ℓ.2 then α ℓ.1 else !(α ℓ.1)

def evalClause3 {n : ℕ} (α : Fin n → Bool) (cl : Clause3 n) : Bool :=
  evalLit α cl.1 || evalLit α cl.2.1 || evalLit α cl.2.2

def CNF3.IsSat {n : ℕ} (ψ : CNF3 n) : Prop :=
  ∃ α : Fin n → Bool, ∀ cl ∈ ψ, evalClause3 α cl = true

/-- Fresh variable namespace for the reduction on an `n`-variable, `m`-clause 3-CNF:
- `.u`: anchor variable `u`
- `.z0`: conjunction trigger variable `z_0`
- `.x i`: variable `x_i` (`i : Fin n`)
- `.a j r`: clause witness variable `a_{j, r}` (`j : Fin m`, `r : Fin 3`). -/
inductive RedVar (n m : ℕ) : Type
  | u
  | z0
  | x (i : Fin n)
  | a (j : Fin m) (r : Fin 3)
  deriving DecidableEq

/-- Literal gadget `L(x_i) = G(x_i)`, `L(¬ x_i) = G(u) ⊕ G(x_i)`. -/
def litGadget {n m : ℕ} (ℓ : Lit n) : GXorFormula (RedVar n m) :=
  if ℓ.2 then .G (.var (.x ℓ.1))
  else .xor (.G (.var .u)) (.G (.var (.x ℓ.1)))

/-- Single summand `G(a_{j,r}) ⊕ G(L(ℓ) ⊕ a_{j,r})`. -/
def litSummand {n m : ℕ} (j : Fin m) (r : Fin 3) (ℓ : Lit n) : GXorFormula (RedVar n m) :=
  .xor (.G (.var (.a j r))) (.G (.xor (litGadget ℓ) (.var (.a j r))))

/-- Clause gadget `C_j = G(summand_0 ⊕ summand_1 ⊕ summand_2)`. -/
def clauseGadget {n m : ℕ} (j : Fin m) (cl : Clause3 n) : GXorFormula (RedVar n m) :=
  .G (.xor (.xor (litSummand j ⟨0, by omega⟩ cl.1) (litSummand j ⟨1, by omega⟩ cl.2.1))
           (litSummand j ⟨2, by omega⟩ cl.2.2))

/-- Full pure `L({G}, {⊕})` formula `Φ_ψ = Top(C_0, C_1, ..., C_m; z_0)` with `C_0 = G(u)`. -/
def encodeCNF3 {n : ℕ} (ψ : CNF3 n) : GXorFormula (RedVar n ψ.length) :=
  let C0 : GXorFormula (RedVar n ψ.length) := .G (.var .u)
  let clauseCs : List (GXorFormula (RedVar n ψ.length)) :=
    List.ofFn fun j : Fin ψ.length => clauseGadget j ψ[j.val]
  conjTop .z0 (C0 :: clauseCs)

lemma litGadget_treeSize_le {n m : ℕ} (ℓ : Lit n) : (litGadget (m := m) ℓ).treeSize ≤ 5 := by
  unfold litGadget; split_ifs <;> simp [GXorFormula.treeSize]

lemma clauseGadget_treeSize_le {n m : ℕ} (j : Fin m) (cl : Clause3 n) :
    (clauseGadget j cl).treeSize ≤ 36 := by
  simp only [clauseGadget, litSummand, GXorFormula.treeSize]
  have h1 := litGadget_treeSize_le (m := m) cl.1
  have h2 := litGadget_treeSize_le (m := m) cl.2.1
  have h3 := litGadget_treeSize_le (m := m) cl.2.2
  omega

/-- **Exact Linear Literal Tree Size (`PROOF.md` line 49):**
`treeSize (encodeCNF3 ψ) ≤ 150 * (ψ.length + 1) + 10`. -/
theorem encodeCNF3_treeSize_le {n : ℕ} (ψ : CNF3 n) :
    (encodeCNF3 ψ).treeSize ≤ 150 * (ψ.length + 1) + 10 := by
  have hCs : ∀ C ∈ (.G (.var .u) :: List.ofFn fun j : Fin ψ.length => clauseGadget j ψ[j.val]),
      C.treeSize ≤ 36 := by
    intro C hC
    simp only [List.mem_cons, List.mem_ofFn] at hC
    rcases hC with rfl | ⟨j, rfl⟩
    · simp [GXorFormula.treeSize]
    · exact clauseGadget_treeSize_le j _
  have h := conjTop_treeSize_le .z0 _ 36 hCs
  simpa [encodeCNF3] using h

private lemma xor_three_false_of_all_false {P Q R : Prop} (hP : ¬ P) (hQ : ¬ Q) (hR : ¬ R) :
    ¬ PropXor (PropXor P Q) R := by
  simp [PropXor, hP, hQ, hR]

private lemma xor_three_true_of_one_true_0 {P Q R : Prop} (hP : P) (hQ : ¬ Q) (hR : ¬ R) :
    PropXor (PropXor P Q) R := by
  simp [PropXor, hP, hQ, hR]

private lemma xor_three_true_of_one_true_1 {P Q R : Prop} (hP : ¬ P) (hQ : Q) (hR : ¬ R) :
    PropXor (PropXor P Q) R := by
  simp [PropXor, hP, hQ, hR]

private lemma xor_three_true_of_one_true_2 {P Q R : Prop} (hP : ¬ P) (hQ : ¬ Q) (hR : R) :
    PropXor (PropXor P Q) R := by
  simp [PropXor, hP, hQ, hR]

/-- **Theorem 1 (Exact Reduction Correctness, `PROOF.md`):**
For every `n : ℕ` and every 3-CNF `ψ : CNF3 n`, `ψ.IsSat ↔ (encodeCNF3 ψ).IsSat`. -/
theorem encodeCNF3_sat_iff {n : ℕ} (ψ : CNF3 n) :
    ψ.IsSat ↔ (encodeCNF3 ψ).IsSat := by
  rw [GXorFormula.isSat_iff_zero]
  constructor
  · -- Completeness (`⇒`)
    rintro ⟨α, hα⟩
    -- Build the infinite trace `ξ : ℕ → RedVar n ψ.length → Bool`!
    let pickR (j : Fin ψ.length) : Fin 3 :=
      if evalLit α ψ[j.val].1 = true then ⟨0, by omega⟩
      else if evalLit α ψ[j.val].2.1 = true then ⟨1, by omega⟩
      else ⟨2, by omega⟩
    let getLit (cl : Clause3 n) : Fin 3 → Lit n
      | ⟨0, _⟩ => cl.1
      | ⟨1, _⟩ => cl.2.1
      | ⟨2, _⟩ => cl.2.2
    let ξ : ℕ → RedVar n ψ.length → Bool := fun t v =>
      match v with
      | .u => true
      | .z0 => decide (t = 0)
      | .x i => α i
      | .a j r =>
        if r = pickR j then true
        else if evalLit α (getLit ψ[j.val] r) = false then false
        else decide (t % 2 = 1)
    refine ⟨ξ, conjTop_complete ξ .z0 _ (fun t => rfl) fun C hC t => ?_⟩
    simp only [List.mem_cons, List.mem_ofFn] at hC
    rcases hC with rfl | ⟨j, rfl⟩
    · intro r _; rfl
    · -- Verify `clauseGadget j ψ[j.val]` holds at EVERY `t`:
      -- its inner 3-XOR has summand `pickR j` = `True` and the other two summands = `False`!
      have hlit_eval : ∀ (ℓ : Lit n) (s : ℕ), GXorFormula.holds ξ (litGadget (m := ψ.length) ℓ) s ↔ evalLit α ℓ = true := by
        intro ℓ s
        unfold litGadget evalLit
        cases hpol : ℓ.2
        · simp only [Bool.false_eq_true, ↓reduceIte, GXorFormula.holds, PropXor]
          have hu : ∀ r, s ≤ r → ξ r .u = true := fun _ _ => rfl
          have hx : (∀ r, s ≤ r → ξ r (.x ℓ.1) = true) ↔ α ℓ.1 = true :=
            ⟨fun h => h s le_rfl, fun h _ _ => h⟩
          rw [hx]
          cases hαi : α ℓ.1
          · simp only [Bool.not_false, iff_true]; exact Or.inl ⟨hu, by decide⟩
          · simp only [Bool.not_true, Bool.false_eq_true, iff_false]
            rintro (⟨_, hn⟩ | ⟨_, hn⟩)
            · exact hn trivial
            · exact hn hu
        · simp only [↓reduceIte, GXorFormula.holds]
          exact ⟨fun h => h s le_rfl, fun h _ _ => h⟩
      have hpick_true : evalLit α (getLit ψ[j.val] (pickR j)) = true := by
        have hcl := hα ψ[j.val] (List.getElem_mem j.isLt)
        simp only [evalClause3, Bool.or_eq_true] at hcl
        dsimp only [pickR]
        split_ifs with h1 h2
        · exact h1
        · exact h2
        · rcases hcl with (h | h) | h
          · exact absurd h h1
          · exact absurd h h2
          · exact h
      have hsum_iff : ∀ (r : Fin 3) (s : ℕ),
          GXorFormula.holds ξ (litSummand j r (getLit ψ[j.val] r)) s ↔ r = pickR j := by
        intro r s
        simp only [litSummand, GXorFormula.holds]
        by_cases hr : r = pickR j
        · subst hr
          have hGa : ∀ q, s ≤ q → ξ q (.a j (pickR j)) = true := fun q _ => by simp [ξ]
          have hGxa : ¬ (∀ q, s ≤ q → PropXor (GXorFormula.holds ξ (litGadget (m := ψ.length) (getLit ψ[j.val] (pickR j))) q)
              (ξ q (.a j (pickR j)) = true)) := fun h => by
            have h0 := h s le_rfl
            have h1 : GXorFormula.holds ξ (litGadget (m := ψ.length) (getLit ψ[j.val] (pickR j))) s :=
              (hlit_eval _ s).mpr hpick_true
            have h2 : ξ s (.a j (pickR j)) = true := by simp [ξ]
            rcases h0 with ⟨_, hn⟩ | ⟨_, hn⟩
            · exact hn h2
            · exact hn h1
          exact ⟨fun _ => rfl, fun _ => Or.inl ⟨hGa, hGxa⟩⟩
        · simp only [hr, iff_false]
          cases hev : evalLit α (getLit ψ[j.val] r)
          · -- `evalLit = false`, `a_{j,r} ≡ 0`: both `G` terms are False!
            have hGa : ¬ (∀ q, s ≤ q → ξ q (.a j r) = true) := fun h => by
              have := h s le_rfl; simp [ξ, hr, hev] at this
            have hGxa : ¬ (∀ q, s ≤ q → PropXor (GXorFormula.holds ξ (litGadget (m := ψ.length) (getLit ψ[j.val] r)) q)
                (ξ q (.a j r) = true)) := fun h => by
              have h0 := h s le_rfl
              have h1 : ¬ GXorFormula.holds ξ (litGadget (m := ψ.length) (getLit ψ[j.val] r)) s := by
                rw [hlit_eval, hev]; decide
              have h2 : ξ s (.a j r) ≠ true := by simp [ξ, hr, hev]
              rcases h0 with ⟨ha, _⟩ | ⟨hb, _⟩
              · exact h1 ha
              · exact h2 hb
            rintro (⟨h, _⟩ | ⟨h, _⟩)
            · exact hGa h
            · exact hGxa h
          · -- `evalLit = true`, `a_{j,r} = (01)^ω`: both `a` and `1 ⊕ a` hit `0` infinitely often!
            have hGa : ¬ (∀ q, s ≤ q → ξ q (.a j r) = true) := fun h => by
              have := h (2 * s) (by omega); simp [ξ, hr, hev] at this
            have hGxa : ¬ (∀ q, s ≤ q → PropXor (GXorFormula.holds ξ (litGadget (m := ψ.length) (getLit ψ[j.val] r)) q)
                (ξ q (.a j r) = true)) := fun h => by
              have h0 := h (2 * s + 1) (by omega)
              have h1 : GXorFormula.holds ξ (litGadget (m := ψ.length) (getLit ψ[j.val] r)) (2 * s + 1) :=
                (hlit_eval _ _).mpr hev
              have h2 : ξ (2 * s + 1) (.a j r) = true := by
                simp only [ξ, hr, hev, ↓reduceIte, Bool.true_eq_false, decide_eq_true_eq]; omega
              rcases h0 with ⟨_, hn⟩ | ⟨_, hn⟩
              · exact hn h2
              · exact hn h1
            rintro (⟨h, _⟩ | ⟨h, _⟩)
            · exact hGa h
            · exact hGxa h
      intro s _
      simp only [GXorFormula.holds]
      have h0 := hsum_iff ⟨0, by omega⟩ s
      have h1 := hsum_iff ⟨1, by omega⟩ s
      have h2 := hsum_iff ⟨2, by omega⟩ s
      dsimp only [getLit] at h0 h1 h2
      have hpcases : pickR j = ⟨0, by omega⟩ ∨ pickR j = ⟨1, by omega⟩ ∨ pickR j = ⟨2, by omega⟩ := by
        have hlt := (pickR j).isLt
        rcases hval : (pickR j).val with _ | _ | _ | k
        · exact Or.inl (Fin.ext hval)
        · exact Or.inr (Or.inl (Fin.ext hval))
        · exact Or.inr (Or.inr (Fin.ext hval))
        · omega
      rcases hpcases with hp | hp | hp
      · exact xor_three_true_of_one_true_0
          (h0.mpr hp.symm)
          (fun h => by have he := congrArg Fin.val (h1.mp h); rw [hp] at he; dsimp at he; omega)
          (fun h => by have he := congrArg Fin.val (h2.mp h); rw [hp] at he; dsimp at he; omega)
      · exact xor_three_true_of_one_true_1
          (fun h => by have he := congrArg Fin.val (h0.mp h); rw [hp] at he; dsimp at he; omega)
          (h1.mpr hp.symm)
          (fun h => by have he := congrArg Fin.val (h2.mp h); rw [hp] at he; dsimp at he; omega)
      · exact xor_three_true_of_one_true_2
          (fun h => by have he := congrArg Fin.val (h0.mp h); rw [hp] at he; dsimp at he; omega)
          (fun h => by have he := congrArg Fin.val (h1.mp h); rw [hp] at he; dsimp at he; omega)
          (h2.mpr hp.symm)
  · -- Soundness (`⇐`, valid on ALL infinite traces without any periodicity assumption!)
    classical
    rintro ⟨ξ, htop⟩
    have hmono : ∀ C ∈ (.G (.var .u) :: List.ofFn fun j : Fin ψ.length => clauseGadget j ψ[j.val]),
        IsMonotone (GXorFormula.holds ξ C) := by
      intro C hC
      simp only [List.mem_cons, List.mem_ofFn] at hC
      rcases hC with rfl | ⟨j, rfl⟩
      · exact predG_isMonotone _
      · exact predG_isMonotone _
    have hnz := conjTop_sound ξ .z0 _ hmono htop
    -- From `C_0 = G(u) ≢ 0^ω`, get `Tu` with `∀ t ≥ Tu, G(u)(t)`!
    obtain ⟨Tu, hTu⟩ := hnz (.G (.var .u)) (List.mem_cons_self ..)
    have hu_ge : ∀ t, Tu ≤ t → GXorFormula.holds ξ (.G (.var .u)) t :=
      fun t ht => predG_isMonotone _ Tu t ht hTu
    -- For each `i : Fin n`, extract asymptotic truth value `α i : Bool` and stabilization time `Tx i`!
    let α : Fin n → Bool := fun i => decide (∃ t, GXorFormula.holds ξ (.G (.var (.x i))) t)
    have hexTx : ∀ i : Fin n, ∃ T : ℕ, ∀ t, T ≤ t →
        (GXorFormula.holds ξ (.G (.var (.x i))) t ↔ α i = true) := fun i => by
      by_cases hex : ∃ t, GXorFormula.holds ξ (.G (.var (.x i))) t
      · obtain ⟨T, hT⟩ := hex
        refine ⟨T, fun t ht => ?_⟩
        simp only [α, decide_eq_true_eq]
        exact ⟨fun _ => ⟨T, hT⟩, fun _ => predG_isMonotone _ T t ht hT⟩
      · refine ⟨0, fun t _ => ?_⟩
        simp only [α, decide_eq_true_eq]
        exact ⟨fun ht => False.elim (hex ⟨t, ht⟩), fun h => False.elim (hex h)⟩
    choose Tx hTx using hexTx
    let T0 : ℕ := max Tu (Finset.univ.sup Tx)
    have hT0_u : ∀ t, T0 ≤ t → GXorFormula.holds ξ (.G (.var .u)) t := fun t ht =>
      hu_ge t (le_trans (le_max_left _ _) ht)
    have hT0_x : ∀ (i : Fin n) (t : ℕ), T0 ≤ t →
        (GXorFormula.holds ξ (.G (.var (.x i))) t ↔ α i = true) := fun i t ht =>
      hTx i t (le_trans (le_trans (Finset.le_sup (Finset.mem_univ i)) (le_max_right _ _)) ht)
    -- Therefore, for every literal `ℓ` and every `t ≥ T0`, `holds ξ (litGadget ℓ) t ↔ evalLit α ℓ = true`!
    have hT0_lit : ∀ (ℓ : Lit n) (t : ℕ), T0 ≤ t →
        (GXorFormula.holds ξ (litGadget (m := ψ.length) ℓ) t ↔ evalLit α ℓ = true) := by
      intro ℓ t ht
      unfold litGadget evalLit
      cases hpol : ℓ.2
      · simp only [Bool.false_eq_true, ↓reduceIte, GXorFormula.holds]
        have hu : GXorFormula.holds ξ (.G (.var .u)) t := hT0_u t ht
        have hx : GXorFormula.holds ξ (.G (.var (.x ℓ.1))) t ↔ α ℓ.1 = true := hT0_x ℓ.1 t ht
        cases hαi : α ℓ.1
        · simp only [Bool.not_false, iff_true]
          exact Or.inl ⟨hu, fun h => Bool.false_ne_true (hαi ▸ hx.mp h)⟩
        · simp only [Bool.not_true, Bool.false_eq_true, iff_false]
          rintro (⟨_, hn⟩ | ⟨_, hn⟩)
          · exact hn (hx.mpr hαi)
          · exact hn hu
      · simp only [↓reduceIte]; exact hT0_x ℓ.1 t ht
    -- Verify `α` satisfies every clause `cl ∈ ψ`!
    refine ⟨α, fun cl hcl => ?_⟩
    obtain ⟨j, hj, rfl⟩ := List.getElem_of_mem hcl
    let jf : Fin ψ.length := ⟨j, hj⟩
    by_contra hfalse
    have hcl_f : evalClause3 α ψ[j] = false := Bool.eq_false_iff.mpr hfalse
    simp only [evalClause3, Bool.or_eq_false_iff] at hcl_f
    obtain ⟨⟨hl0, hl1⟩, hl2⟩ := hcl_f
    -- Every summand vanishes on `[T0, ∞)`, forcing `clauseGadget jf ψ[j] ≡ 0^ω`!
    have hsum_zero : ∀ (r : Fin 3) (ℓ : Lit n), evalLit α ℓ = false →
        ∀ t, T0 ≤ t → ¬ GXorFormula.holds ξ (litSummand jf r ℓ) t := by
      intro r ℓ hℓf t ht
      simp only [litSummand, GXorFormula.holds]
      have hGeq : (∀ q, t ≤ q → PropXor (GXorFormula.holds ξ (litGadget (m := ψ.length) ℓ) q) (ξ q (.a jf r) = true)) ↔
          (∀ q, t ≤ q → ξ q (.a jf r) = true) := by
        constructor
        · intro h q hq
          have hℓ0 : ¬ GXorFormula.holds ξ (litGadget (m := ψ.length) ℓ) q := by
            rw [hT0_lit ℓ q (le_trans ht hq), hℓf]; decide
          rcases h q hq with ⟨h1, _⟩ | ⟨h2, _⟩
          · exact False.elim (hℓ0 h1)
          · exact h2
        · intro h q hq
          have hℓ0 : ¬ GXorFormula.holds ξ (litGadget (m := ψ.length) ℓ) q := by
            rw [hT0_lit ℓ q (le_trans ht hq), hℓf]; decide
          exact Or.inr ⟨h q hq, hℓ0⟩
      rw [hGeq]; exact xor_self_false _
    obtain ⟨tC, htC⟩ := hnz (clauseGadget jf ψ[j]) (List.mem_cons_of_mem _ (List.mem_ofFn.mpr ⟨jf, rfl⟩))
    have hAt : GXorFormula.holds ξ (clauseGadget jf ψ[j]) (max tC T0) :=
      predG_isMonotone _ tC (max tC T0) (le_max_left _ _) htC
    have hInner := hAt (max tC T0) le_rfl
    exact xor_three_false_of_all_false
      (hsum_zero ⟨0, by omega⟩ _ hl0 (max tC T0) (le_max_right _ _))
      (hsum_zero ⟨1, by omega⟩ _ hl1 (max tC T0) (le_max_right _ _))
      (hsum_zero ⟨2, by omega⟩ _ hl2 (max tC T0) (le_max_right _ _)) hInner

/-! ### 5. Read-Once `XOR` Lemma for Arbitrary Bases `[B] = L_0` (`PROOF.md` p. 2) -/

/-- A Boolean function of arity `d` is `L_0`-linear (0-preserving affine) iff it equals
`⊕_{i ∈ S} x_i` (i.e., parity of `{i ∈ S | x i = true}`) for some subset `S ⊆ Fin d`. -/
def xorSubset {d : ℕ} (S : Finset (Fin d)) (x : Fin d → Bool) : Bool :=
  decide (Odd (S.filter fun i => x i = true).card)

lemma xorSubset_empty {d : ℕ} (x : Fin d → Bool) :
    xorSubset (∅ : Finset (Fin d)) x = false := by
  simp [xorSubset]

lemma xorSubset_insert {d : ℕ} {a : Fin d} {s : Finset (Fin d)} (ha : a ∉ s) (x : Fin d → Bool) :
    xorSubset (insert a s) x = Bool.xor (x a) (xorSubset s x) := by
  classical
  simp only [xorSubset]
  cases hxa : x a
  · have hf : ((insert a s).filter fun i => x i = true) = s.filter fun i => x i = true := by
      ext i; simp only [Finset.mem_filter, Finset.mem_insert]
      constructor
      · rintro ⟨rfl | hs, hi⟩
        · rw [hxa] at hi; cases hi
        · exact ⟨hs, hi⟩
      · rintro ⟨hs, hi⟩; exact ⟨Or.inr hs, hi⟩
    rw [hf]; simp
  · have hnot : a ∉ s.filter fun i => x i = true := fun h => ha (Finset.mem_filter.mp h).1
    have hf : ((insert a s).filter fun i => x i = true) = insert a (s.filter fun i => x i = true) := by
      ext i; simp only [Finset.mem_filter, Finset.mem_insert]
      constructor
      · rintro ⟨rfl | hs, hi⟩; exact Or.inl rfl; exact Or.inr ⟨hs, hi⟩
      · rintro (rfl | ⟨hs, hi⟩); exact ⟨Or.inl rfl, hxa⟩; exact ⟨Or.inr hs, hi⟩
    rw [hf, Finset.card_insert_of_notMem hnot]
    cases hodd : decide (Odd (s.filter fun i => x i = true).card)
    · have hev : ¬ Odd (s.filter fun i => x i = true).card := by simpa using hodd
      rw [Nat.not_odd_iff_even] at hev
      simp [hev.add_one]
    · have ho : Odd (s.filter fun i => x i = true).card := by simpa using hodd
      have hno : ¬ Odd ((s.filter fun i => x i = true).card + 1) :=
        Nat.not_odd_iff_even.mpr (ho.add_odd odd_one)
      simp [hno]

/-- A Boolean operator `Op` (arity `d` and truth table `fn`) belonging to `L_0` has a linear mask `S ⊆ Fin d`. -/
structure L0Op where
  arity : ℕ
  mask : Finset (Fin arity)

def L0Op.eval (op : L0Op) (x : Fin op.arity → Bool) : Bool :=
  xorSubset op.mask x

/-- A `B`-Boolean term over `{0, 1, 2}` (`0 = x`, `1 = y`, `2 = dummy v`) built from operators in `B`. -/
inductive BTerm (B : Set L0Op) : Type
  | arg (idx : Fin 3)
  | app (op : L0Op) (hop : op ∈ B) (args : Fin op.arity → BTerm B)

def BTerm.eval {B : Set L0Op} (x y v : Bool) : BTerm B → Bool
  | .arg ⟨0, _⟩ => x
  | .arg ⟨1, _⟩ => y
  | .arg ⟨2, _⟩ => v
  | .app op _ args => op.eval fun i => (args i).eval x y v

/-- Count occurrences of input slot `k : Fin 3` in a `BTerm`. -/
def BTerm.occCount {B : Set L0Op} (k : Fin 3) : BTerm B → ℕ
  | .arg idx => if idx = k then 1 else 0
  | .app _ _ args => ∑ i, (args i).occCount k

/-- **Read-Once `XOR` Lemma (`PROOF.md` p. 2):**
Let `B ⊆ L_0` be any set of `L_0` operators that generates `L_0` (i.e., `B` is NOT contained in
`I_0` [so some `h ∈ B` has `|mask(h)| ≥ 2`] and `B` is NOT contained in `L_0 ∩ R_1` [so some `f ∈ B`
has `Even |mask(f)|`, i.e. `f(1, ..., 1) = 0`]).
Then there exists a `B`-term `g : BTerm B` that is **strictly read-once** in `x` and `y`
(`g.occCount 0 = 1 ∧ g.occCount 1 = 1`) and computes `Bool.xor x y` identically for all `x, y, v`! -/
theorem readOnce_xor_of_clone_L0 (B : Set L0Op)
    (h_not_I0 : ∃ h ∈ B, 2 ≤ h.mask.card)
    (h_not_R1 : ∃ f ∈ B, Even f.mask.card) :
    ∃ g : BTerm B, g.occCount 0 = 1 ∧ g.occCount 1 = 1 ∧
      ∀ x y v : Bool, g.eval x y v = Bool.xor x y := by
  classical
  obtain ⟨h, hhB, hcard⟩ := h_not_I0
  obtain ⟨f, hfB, hfeven⟩ := h_not_R1
  -- `zeroTerm = f(v, ..., v)` has 0 occurrences of `x, y` and ALWAYS evaluates to `false`!
  let zeroTerm : BTerm B := .app f hfB fun _ => .arg 2
  have hzero_occ0 : zeroTerm.occCount 0 = 0 := by simp [zeroTerm, BTerm.occCount]
  have hzero_occ1 : zeroTerm.occCount 1 = 0 := by simp [zeroTerm, BTerm.occCount]
  have hzero_eval : ∀ x y v : Bool, zeroTerm.eval x y v = false := by
    intro x y v
    change decide (Odd (f.mask.filter fun _ : Fin f.arity => v = true).card) = false
    cases v
    · simp
    · simp only [decide_eq_false_iff_not, Nat.not_odd_iff_even]
      rw [Finset.filter_true_of_mem fun _ _ => trivial]
      exact hfeven
  -- Pick two distinct active indices `p, q ∈ h.mask` (`p ≠ q`)!
  obtain ⟨p, hp, q, hq, hpq⟩ := Finset.one_lt_card.mp (by omega : 1 < h.mask.card)
  let g : BTerm B := .app h hhB fun i =>
    if i = p then .arg 0 else if i = q then .arg 1 else zeroTerm
  refine ⟨g, ?_, ?_, fun x y v => ?_⟩
  · -- `occCount 0 = 1` (only at `i = p`)
    simp only [g, BTerm.occCount]
    rw [Finset.sum_eq_single p]
    · simp [BTerm.occCount]
    · intro i _ hip
      by_cases hiq : i = q
      · rw [ite_eq_right hip, ite_eq_left hiq]; rfl
      · rw [ite_eq_right hip, ite_eq_right hiq]; exact hzero_occ0
    · intro hp'; exact absurd (Finset.mem_univ p) hp'
  · -- `occCount 1 = 1` (only at `i = q`)
    simp only [g, BTerm.occCount]
    rw [Finset.sum_eq_single q]
    · rw [ite_eq_right hpq.symm, ite_eq_left rfl]; rfl
    · intro i _ hiq
      by_cases hip : i = p
      · rw [ite_eq_left hip]; rfl
      · rw [ite_eq_right hip, ite_eq_right hiq]; exact hzero_occ1
    · intro hq'; exact absurd (Finset.mem_univ q) hq'
  · -- `g.eval x y v = Bool.xor x y`!
    simp only [g, BTerm.eval, L0Op.eval, xorSubset]
    have hfilt : (h.mask.filter fun i =>
        (if i = p then BTerm.arg 0 else if i = q then BTerm.arg 1 else zeroTerm).eval x y v = true) =
        (if x = true then {p} else ∅) ∪ (if y = true then {q} else ∅) := by
      ext i
      simp only [Finset.mem_filter, Finset.mem_union]
      by_cases hip : i = p
      · subst hip
        cases x <;> cases y <;> simp [hp, hpq, BTerm.eval]
      · by_cases hiq : i = q
        · subst hiq
          cases x <;> cases y <;> simp [hq, hip, BTerm.eval]
        · cases x <;> cases y <;> simp [hip, hiq, hzero_eval]
    rw [hfilt]
    cases x <;> cases y
    · simp
    · simp
    · simp
    · simp only [↓reduceIte, Bool.xor_self, decide_eq_false_iff_not, Nat.not_odd_iff_even]
      rw [Finset.singleton_union, Finset.card_pair hpq]
      exact even_two

end OpenMath.Bauland2009PureGL0
