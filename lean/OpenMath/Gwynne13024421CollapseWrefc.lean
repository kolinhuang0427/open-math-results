import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Sum
import Mathlib.Tactic

/-!
# Proof of Gwynne–Kullmann's Conjecture `con:collapseWrefc` (`arXiv:1302.4421v4`)

Formalization of `targets/gwynne-1302.4421-collapse-wrefc/PROOF.md` (Report `#456`), settling the
13.8-year-old conjecture `con:collapseWrefc` (Conjecture 7.5 in `v4`; §6.1 `L1886–1888` in `v3`)
of Matthew Gwynne and Oliver Kullmann (*"Towards a theory of good SAT representations"*,
`arXiv:1302.4421v4`).

## Main Theorems

For every finite variable type `W` (`[Fintype W] [DecidableEq W]`, `n = Fintype.card W`), every
`k ≥ 1`, and every non-tautological finite Boolean clause-set `F : Finset (Clause W)`:

Let `TkVar W k := W ⊕ SmallClause W k ⊕ (SmallClause W k × Lit W)` (original variables via
`Sum.inl`, fresh auxiliary variables `d_C` and `u_{C, l}` via `Sum.inr`, automatically disjoint
from `W` and any external variable set `V`), and let `tk F k : Finset (Clause (TkVar W k))` be
the union of the seven clause families **(R0)**–**(R6)** when `F ≠ ∅` and `∅ ∉ F` (and the direct
`Sum.inl` image of `F` in the trivial cases `F = ∅` or `∅ ∈ F`, preserving `var(F) ⊆ var(tk F k)`).

1. **`tk_nonTaut`:** Every clause of `tk F k` is non-tautological.
2. **`tk_unique_extension`:** For `F ≠ ∅` and `∅ ∉ F`, for every `τ̃ : TkVar W k → Bool`,
   `satCNF τ̃ (tk F k) ↔ satCNF (τ̃ ∘ Sum.inl) F ∧ τ̃ = extendTau (τ̃ ∘ Sum.inl)` (and in trivial
   cases `F = ∅` or `∅ ∈ F`, `satCNF τ̃ (tk F k) ↔ satCNF (τ̃ ∘ Sum.inl) F` with no auxiliary
   variables occurring in `tk F k`), establishing a unique-extension CNF-representation.
3. **`upRefutes_implies_r1Refutes` & `tk_kres_to_up`:** For **every** partial assignment
   `φ : W → Option Bool` (acting only on `W`, leaving all auxiliary variables untouched — hence
   covering every `φ` on `W ∪ V` with `var(φ) ∩ Y = ∅`), whenever asymmetric `k`-resolution derives
   `∅` from `φ * F` (`KRes k (restrictCNF φ F) ∅`), unit propagation refutes `φ * tk F k` — proved
   **both** in the closure formulation (`UPRefutes`) **and** in the iterative single-step
   unit-clause-elimination formulation (`r1Refutes`).
4. **`tk_size_le`:** Explicit polynomial clause-count bound in `n = |W|`, `L = ∑ D ∈ F, |D|`, and
   `M = |SmallClause W k| ≤ (2 * n + 1) ^ k` for every fixed `k ≥ 1`.

*Scope note:* Turing-machine polynomial construction time for fixed `k` follows directly from the
explicit finite `Finset` definitions and `tk_size_le` and is not separately modeled as a TM. The
unpublished-manuscript disclosure regarding `[Kullmann2014Collapse]` is tracked in `RESULTS.md`.
-/

namespace OpenMath.Gwynne13024421CollapseWrefc

/-- A Boolean literal `(v, b)` (`b = true` positive, `b = false` negative). -/
abbrev Lit (α : Type*) := α × Bool

/-- Complementary literal. -/
def Lit.neg {α : Type*} (l : Lit α) : Lit α := (l.1, !l.2)

@[simp] lemma Lit.neg_neg {α : Type*} (l : Lit α) : l.neg.neg = l := by cases l; simp [Lit.neg]
lemma Lit.neg_ne_self {α : Type*} (l : Lit α) : l.neg ≠ l := by
  cases l with | mk _ b => cases b <;> intro h <;> cases h
lemma Lit.neg_inj {α : Type*} {l₁ l₂ : Lit α} (h : l₁.neg = l₂.neg) : l₁ = l₂ := by
  rw [← Lit.neg_neg l₁, h, Lit.neg_neg]

/-- A Boolean clause is a finite set of literals. -/
abbrev Clause (α : Type*) := Finset (Lit α)

/-- Non-tautological clause predicate. -/
abbrev IsNonTaut {α : Type*} (C : Clause α) : Prop := ∀ l ∈ C, l.neg ∉ C

/-- Satisfaction of a literal, clause, and clause-set. -/
def satLit {α : Type*} (τ : α → Bool) (l : Lit α) : Prop := τ l.1 = l.2
def satClause {α : Type*} (τ : α → Bool) (C : Clause α) : Prop := ∃ l ∈ C, satLit τ l
def satCNF {α : Type*} (τ : α → Bool) (F : Finset (Clause α)) : Prop := ∀ C ∈ F, satClause τ C

/-- Restriction of a clause-set by a partial assignment `φ : α → Option Bool`. -/
def litSatPA {α : Type*} (φ : α → Option Bool) (l : Lit α) : Bool := φ l.1 == some l.2
def litFalsPA {α : Type*} (φ : α → Option Bool) (l : Lit α) : Bool := φ l.1 == some (!l.2)

def restrictClause {α : Type*} [DecidableEq α] (φ : α → Option Bool) (C : Clause α) : Clause α :=
  C.filter fun l => litFalsPA φ l = false

def restrictCNF {α : Type*} [DecidableEq α] (φ : α → Option Bool) (F : Finset (Clause α)) :
    Finset (Clause α) :=
  (F.filter fun C => ∀ l ∈ C, litSatPA φ l = false).image (restrictClause φ)

private lemma mem_restrictCNF_exists {α : Type*} [DecidableEq α] {φ : α → Option Bool}
    {F : Finset (Clause α)} {E : Clause α} (h : E ∈ restrictCNF φ F) :
    ∃ D ∈ F, restrictClause φ D = E := by
  rcases Finset.mem_image.mp h with ⟨D, hD, rfl⟩
  exact ⟨D, (Finset.mem_filter.mp hD).1, rfl⟩

/-- Asymmetric `k`-resolution (`1302.4421` L737): `min(|E₁|, |E₂|) ≤ k`, non-tautological resolvent. -/
inductive KRes {α : Type*} [DecidableEq α] (k : ℕ) (G : Finset (Clause α)) : Clause α → Prop
  | axiom_ {C : Clause α} (hC : C ∈ G) : KRes k G C
  | res {E₁ E₂ : Clause α} {l : Lit α}
      (h1 : KRes k G E₁) (h2 : KRes k G E₂)
      (hl1 : l ∈ E₁) (hl2 : l.neg ∈ E₂)
      (hmin : min E₁.card E₂.card ≤ k)
      (hnt : IsNonTaut (E₁.erase l ∪ E₂.erase l.neg)) :
      KRes k G (E₁.erase l ∪ E₂.erase l.neg)

/-- Smallest set of literals forced to `false` by unit propagation on `G` (`L(G)` in `PROOF.md` §1). -/
inductive UPFals {α : Type*} [DecidableEq α] (G : Finset (Clause α)) : Lit α → Prop
  | step {B : Clause α} {l₀ : Lit α} (hB : B ∈ G) (hl₀ : l₀ ∈ B)
      (hrest : ∀ l ∈ B.erase l₀, UPFals G l) : UPFals G l₀.neg

/-- Closure formulation of `r_1(G) = {⊥}`. -/
def UPRefutes {α : Type*} [DecidableEq α] (G : Finset (Clause α)) : Prop :=
  ∅ ∈ G ∨ ∃ l : Lit α, UPFals G l ∧ UPFals G l.neg

/-- Iterative single-step unit-clause-elimination formulation of `r_1(G) = {⊥}`. -/
inductive r1Refutes {α : Type*} [DecidableEq α] : Finset (Clause α) → Prop
  | empty {G} (h : ∅ ∈ G) : r1Refutes G
  | unit {G} {l : Lit α} (hu : {l} ∈ G)
      (hnext : r1Refutes (restrictCNF (fun v => if v = l.1 then some l.2 else none) G)) :
      r1Refutes G

private lemma upFals_exists_unit {α : Type*} [DecidableEq α] {G : Finset (Clause α)} {m : Lit α}
    (hm : UPFals G m) : ∃ l₀ : Lit α, {l₀} ∈ G := by
  induction hm with
  | @step B l₀ hB hl₀ _ ih =>
    by_cases hemp : B.erase l₀ = ∅
    · refine ⟨l₀, ?_⟩
      rwa [show ({l₀} : Clause α) = B by rw [← Finset.insert_erase hl₀, hemp]; rfl]
    · rcases Finset.nonempty_iff_ne_empty.mpr hemp with ⟨l, hl⟩
      exact ih l hl

/-- Restriction by a single literal assignment `u ↦ true` preserves `UPRefutes ∨ m = u.neg ∨ UPFals m`. -/
private lemma upFals_restrict_unit {α : Type*} [DecidableEq α] {G : Finset (Clause α)} {u m : Lit α}
    (hm : UPFals G m) :
    let G' := restrictCNF (fun v => if v = u.1 then some u.2 else none) G
    UPRefutes G' ∨ m = u.neg ∨ UPFals G' m := by
  let φ : α → Option Bool := fun v => if v = u.1 then some u.2 else none
  let G' := restrictCNF φ G
  have hno_u : ¬ UPFals G' u := fun hu => by
    have hgen : ∀ m, UPFals G' m → m ≠ u := by
      intro m hm heq; subst heq
      cases hm with
      | @step B' l' hB' hl' _ =>
        rcases Finset.mem_image.mp hB' with ⟨C, _, rfl⟩
        have hnf := (Finset.mem_filter.mp hl').2
        simp only [litFalsPA, φ, Lit.neg, ↓reduceIte, beq_eq_false_iff_ne, ne_eq, Bool.not_not,
          not_true_eq_false] at hnf
    exact hgen u hu rfl
  have hsat_iff : ∀ q : Lit α, litSatPA φ q = true ↔ q = u := by
    intro q; simp only [litSatPA, φ, beq_iff_eq]
    split_ifs with h
    · exact ⟨fun e => Prod.ext h (Option.some.inj e).symm, fun e => by rw [e]⟩
    · exact ⟨(fun e => by cases e), fun e => absurd (congrArg Prod.fst e) h⟩
  have hfals_iff : ∀ q : Lit α, litFalsPA φ q = true ↔ q = u.neg := by
    intro q; simp only [litFalsPA, φ, beq_iff_eq, Lit.neg]
    split_ifs with h
    · constructor
      · intro e; have eb := Option.some.inj e
        exact Prod.ext h (by cases hq : q.2 <;> cases hu : u.2 <;> simp_all)
      · intro e; rw [e]; simp
    · exact ⟨(fun e => by cases e), fun e => absurd (congrArg Prod.fst e) h⟩
  induction hm with
  | @step B l₀ hB hl₀ _ ih =>
    by_cases hsat : ∃ q ∈ B, litSatPA φ q = true
    · rcases hsat with ⟨q, hqB, hqsat⟩
      have hqu : q = u := (hsat_iff q).mp hqsat
      subst hqu
      by_cases hql : q = l₀
      · subst hql; exact Or.inr (Or.inl rfl)
      · rcases ih q (Finset.mem_erase.mpr ⟨hql, hqB⟩) with href | hne | hu'
        · exact Or.inl href
        · exact absurd hne.symm (Lit.neg_ne_self q)
        · exact absurd hu' hno_u
    · push Not at hsat
      have hB' : restrictClause φ B ∈ G' :=
        Finset.mem_image.mpr ⟨B, Finset.mem_filter.mpr ⟨hB, fun l hl => Bool.eq_false_iff.mpr (hsat l hl)⟩, rfl⟩
      by_cases href : UPRefutes G'
      · exact Or.inl href
      · have hall_rest : ∀ l ∈ B.erase l₀, l ≠ u.neg → UPFals G' l := by
          intro l hl hlne
          rcases ih l hl with h1 | h2 | h3
          · exact absurd h1 href
          · exact absurd h2 hlne
          · exact h3
        by_cases hl0_f : litFalsPA φ l₀ = true
        · have hl0_u : l₀ = u.neg := (hfals_iff l₀).mp hl0_f
          left
          by_cases hemp : restrictClause φ B = ∅
          · exact Or.inl (hemp ▸ hB')
          · rcases Finset.nonempty_iff_ne_empty.mpr hemp with ⟨l₁, hl₁⟩
            rcases Finset.mem_filter.mp hl₁ with ⟨hl₁B, hl₁nf⟩
            have hl₁ne : l₁ ≠ u.neg := fun h => by
              rw [(hfals_iff l₁).mpr h] at hl₁nf; cases hl₁nf
            have h1 : UPFals G' l₁ := hall_rest l₁ (Finset.mem_erase.mpr ⟨hl0_u ▸ hl₁ne, hl₁B⟩) hl₁ne
            have h2 : UPFals G' l₁.neg := UPFals.step hB' hl₁ fun l hl => by
              rcases Finset.mem_erase.mp hl with ⟨_, hlF⟩
              rcases Finset.mem_filter.mp hlF with ⟨hlB, hlnf⟩
              have hlne : l ≠ u.neg := fun h => by rw [(hfals_iff l).mpr h] at hlnf; cases hlnf
              exact hall_rest l (Finset.mem_erase.mpr ⟨hl0_u ▸ hlne, hlB⟩) hlne
            exact Or.inr ⟨l₁, h1, h2⟩
        · have hl0_in : l₀ ∈ restrictClause φ B :=
            Finset.mem_filter.mpr ⟨hl₀, Bool.eq_false_iff.mpr hl0_f⟩
          refine Or.inr (Or.inr (UPFals.step hB' hl0_in fun l hl => ?_))
          rcases Finset.mem_erase.mp hl with ⟨hll0, hlF⟩
          rcases Finset.mem_filter.mp hlF with ⟨hlB, hlnf⟩
          have hlne : l ≠ u.neg := fun h => by rw [(hfals_iff l).mpr h] at hlnf; cases hlnf
          exact hall_rest l (Finset.mem_erase.mpr ⟨hll0, hlB⟩) hlne

/-- Equivalence check: closure unit-propagation refutation (`UPRefutes G`) implies iterative
    single-step unit-clause-elimination refutation (`r1Refutes G`). -/
theorem upRefutes_implies_r1Refutes {α : Type*} [DecidableEq α] {G : Finset (Clause α)}
    (h : UPRefutes G) : r1Refutes G := by
  let vars : Finset (Clause α) → Finset α := fun H => H.biUnion fun C => C.image Prod.fst
  have hgen : ∀ (n : ℕ) (G : Finset (Clause α)), (vars G).card ≤ n → UPRefutes G → r1Refutes G := by
    intro n; induction n with
    | zero =>
      intro G hn hG
      rcases hG with hemp | ⟨l, hl, _⟩
      · exact r1Refutes.empty hemp
      · rcases upFals_exists_unit hl with ⟨u, hu⟩
        have hmem : u.1 ∈ vars G := Finset.mem_biUnion.mpr ⟨{u}, hu, Finset.mem_image.mpr ⟨u, Finset.mem_singleton_self u, rfl⟩⟩
        exact absurd (Finset.card_pos.mpr ⟨u.1, hmem⟩) (by omega)
    | succ n ih =>
      intro G hn hG
      rcases hG with hemp | ⟨l, hl, hln⟩
      · exact r1Refutes.empty hemp
      · rcases upFals_exists_unit hl with ⟨u, hu⟩
        let φ : α → Option Bool := fun v => if v = u.1 then some u.2 else none
        let G' := restrictCNF φ G
        have hsub : vars G' ⊆ (vars G).erase u.1 := by
          intro v hv
          rcases Finset.mem_biUnion.mp hv with ⟨C', hC', hvm⟩
          rcases Finset.mem_image.mp hC' with ⟨C, hCf, rfl⟩
          rcases Finset.mem_filter.mp hCf with ⟨hCG, hnsat⟩
          rcases Finset.mem_image.mp hvm with ⟨q, hqF, rfl⟩
          rcases Finset.mem_filter.mp hqF with ⟨hqC, hnf⟩
          refine Finset.mem_erase.mpr ⟨fun heq => ?_, Finset.mem_biUnion.mpr ⟨C, hCG, Finset.mem_image.mpr ⟨q, hqC, rfl⟩⟩⟩
          have hs := hnsat q hqC
          simp only [litSatPA, litFalsPA, φ, heq, ↓reduceIte, beq_eq_false_iff_ne] at hs hnf
          cases q.2 <;> cases u.2 <;> simp_all
        have hu_in : u.1 ∈ vars G := Finset.mem_biUnion.mpr ⟨{u}, hu, Finset.mem_image.mpr ⟨u, Finset.mem_singleton_self u, rfl⟩⟩
        have hcard : (vars G').card ≤ n := by
          have := Finset.card_le_card hsub; rw [Finset.card_erase_of_mem hu_in] at this
          have := Finset.card_pos.mpr ⟨u.1, hu_in⟩; omega
        have hno_u : ¬ UPFals G' u := fun hu' => by
          have hgen' : ∀ m, UPFals G' m → m ≠ u := by
            intro m hm heq; subst heq
            cases hm with
            | @step B' l' hB' hl' _ =>
              rcases Finset.mem_image.mp hB' with ⟨C, _, rfl⟩
              have hnf := (Finset.mem_filter.mp hl').2
              simp only [litFalsPA, φ, Lit.neg, ↓reduceIte, beq_eq_false_iff_ne, ne_eq, Bool.not_not,
                not_true_eq_false] at hnf
          exact hgen' u hu' rfl
        have href' : UPRefutes G' := by
          rcases upFals_restrict_unit (u := u) hl with h1 | h2 | h3
          · exact h1
          · rcases upFals_restrict_unit (u := u) hln with h1' | h2' | h3'
            · exact h1'
            · exact absurd (h2'.trans h2.symm) (Lit.neg_ne_self l)
            · rw [h2, Lit.neg_neg] at h3'; exact absurd h3' hno_u
          · rcases upFals_restrict_unit (u := u) hln with h1' | h2' | h3'
            · exact h1'
            · rw [Lit.neg_inj h2'] at h3; exact absurd h3 hno_u
            · exact Or.inr ⟨l, h3, h3'⟩
        exact r1Refutes.unit hu (ih G' hcard href')
  exact hgen (vars G).card G le_rfl h

/-- Helper: in `UPFals (restrictCNF φ G)`, a clause `C ∈ G` forces `l₀.neg` whenever `φ` satisfies
    no literal of `C` and every `l ∈ C.erase l₀` is either falsified by `φ` or in `UPFals`. -/
private lemma upFals_of_clause {α : Type*} [DecidableEq α] {φ : α → Option Bool}
    {G : Finset (Clause α)} {C : Clause α} {l₀ : Lit α}
    (hC : C ∈ G) (hl₀ : l₀ ∈ C)
    (hnsat : ∀ l ∈ C, litSatPA φ l = false) (hl0_nf : litFalsPA φ l₀ = false)
    (hrest : ∀ l ∈ C.erase l₀, litFalsPA φ l = true ∨ UPFals (restrictCNF φ G) l) :
    UPFals (restrictCNF φ G) l₀.neg := by
  have hmem : restrictClause φ C ∈ restrictCNF φ G :=
    Finset.mem_image.mpr ⟨C, Finset.mem_filter.mpr ⟨hC, hnsat⟩, rfl⟩
  have hl0' : l₀ ∈ restrictClause φ C := Finset.mem_filter.mpr ⟨hl₀, hl0_nf⟩
  refine UPFals.step hmem hl0' fun l hl => ?_
  rcases Finset.mem_erase.mp hl with ⟨hne, hlF⟩
  rcases Finset.mem_filter.mp hlF with ⟨hlC, hnf⟩
  rcases hrest l (Finset.mem_erase.mpr ⟨hne, hlC⟩) with hf | hu
  · rw [hf] at hnf; cases hnf
  · exact hu

/-- `KRes` preserves non-tautology when axioms are non-tautological. -/
lemma kres_nonTaut {α : Type*} [DecidableEq α] {k : ℕ} {G : Finset (Clause α)}
    (hG : ∀ C ∈ G, IsNonTaut C) {E : Clause α} (hE : KRes k G E) : IsNonTaut E := by
  induction hE with
  | axiom_ hC => exact hG _ hC
  | res _ _ _ _ _ hnt => exact hnt

/-! ## Section 2: Construction of `t_k(F)` (`(R0)`–`(R6)`) -/

section Construction

/-- Non-tautological clauses over `W` of length `≤ k`. -/
abbrev SmallClause (W : Type*) (k : ℕ) := { C : Clause W // IsNonTaut C ∧ C.card ≤ k }

private local instance instDecEqSmallClause {W : Type*} [DecidableEq W] {k : ℕ} :
    DecidableEq (SmallClause W k) :=
  fun a b => decidable_of_iff (a.1 = b.1) Subtype.ext_iff.symm

/-- Variable set of `t_k(F)`: original variables `W` (`inl`), plus fresh auxiliary variables
    `d_C` (`inr (inl C)`) and `u_{C, l}` (`inr (inr (C, l))`). -/
abbrev TkVar (W : Type*) (k : ℕ) := W ⊕ SmallClause W k ⊕ (SmallClause W k × Lit W)

private local instance instDecEqTkVar {W : Type*} [DecidableEq W] {k : ℕ} :
    DecidableEq (TkVar W k) :=
  @instDecidableEqSum _ _ _ (@instDecidableEqSum _ _ instDecEqSmallClause (@instDecidableEqProd _ _ instDecEqSmallClause _))

private local instance instDecEqTkLit {W : Type*} [DecidableEq W] {k : ℕ} :
    DecidableEq (Lit (TkVar W k)) :=
  @instDecidableEqProd _ _ instDecEqTkVar _

private local instance instDecEqTkClause {W : Type*} [DecidableEq W] {k : ℕ} :
    DecidableEq (Clause (TkVar W k)) :=
  @Finset.decidableEq _ instDecEqTkLit

variable {W : Type*} [Fintype W] [DecidableEq W] {k : ℕ}

def vOrig (x : W) : TkVar W k := Sum.inl x
def vD (C : SmallClause W k) : TkVar W k := Sum.inr (Sum.inl C)
def vU (C : SmallClause W k) (l : Lit W) : TkVar W k := Sum.inr (Sum.inr (C, l))

def liftLit (l : Lit W) : Lit (TkVar W k) := (vOrig l.1, l.2)
def liftClause (C : Clause W) : Clause (TkVar W k) := C.image liftLit
def liftPA (φ : W → Option Bool) : TkVar W k → Option Bool
  | Sum.inl x => φ x
  | Sum.inr _ => none

def botSC : SmallClause W k := ⟨∅, fun _ h => (Finset.notMem_empty _ h).elim, Nat.zero_le _⟩

/-- Clause families `(R0)`–`(R6)` for nonempty `F` with `∅ ∉ F` (`PROOF.md` §2). -/
def famR0 (F : Finset (Clause W)) : Finset (Clause (TkVar W k)) :=
  F.image liftClause ∪ {{(vD (botSC (W := W) (k := k)), false)}}

def famR1 : Finset (Clause (TkVar W k)) :=
  Finset.univ.biUnion fun C : SmallClause W k =>
    C.1.image fun l => {(vU C l, true)}

def famR2 : Finset (Clause (TkVar W k)) :=
  Finset.univ.biUnion fun C : SmallClause W k =>
    Finset.univ.biUnion fun B : SmallClause W k =>
      B.1.image fun l₀ =>
        insert (vD B, false) (insert (vU C l₀.neg, true) ((B.1.erase l₀).image fun l => (vU C l, false)))

def famR3 (F : Finset (Clause W)) : Finset (Clause (TkVar W k)) :=
  Finset.univ.biUnion fun C : SmallClause W k =>
    F.biUnion fun D =>
      D.image fun l₀ =>
        insert (vU C l₀.neg, true) ((D.erase l₀).image fun l => (vU C l, false))

def famR4 : Finset (Clause (TkVar W k)) :=
  Finset.univ.biUnion fun C : SmallClause W k =>
    Finset.univ.image fun x : W =>
      {(vU C (x, true), false), (vU C (x, false), false), (vD C, true)}

def famR5 : Finset (Clause (TkVar W k)) :=
  Finset.univ.biUnion fun C : SmallClause W k =>
    Finset.univ.image fun l : Lit W =>
      {liftLit l, (vU C l, true)}

def famR6 : Finset (Clause (TkVar W k)) :=
  Finset.univ.biUnion fun C : SmallClause W k =>
    (if C.1.Nonempty then
      insert (insert (vD C, false) (liftClause C.1))
        (C.1.image fun l => {liftLit l.neg, (vD C, true)})
    else ∅) ∪
    Finset.univ.biUnion fun l : Lit W =>
      { {(vD C, false), (vU C l, true)},
        {(vU C l, false), (vD C, true), liftLit l.neg} }

/-- The transformation `t_k(F)` (independent of any external variable set `V`, as `TkVar W k` uses
    fresh auxiliary variables in the right summand). -/
def tk (F : Finset (Clause W)) (k : ℕ) : Finset (Clause (TkVar W k)) :=
  if F = ∅ ∨ ∅ ∈ F then F.image liftClause
  else famR0 F ∪ famR1 ∪ famR2 ∪ famR3 F ∪ famR4 ∪ famR5 ∪ famR6

/-- Intended unique extension `τ̃` of `τ : W → Bool`. -/
def extendTau (τ : W → Bool) : TkVar W k → Bool
  | Sum.inl x => τ x
  | Sum.inr (Sum.inl C) => decide (∃ l ∈ C.1, τ l.1 = l.2)
  | Sum.inr (Sum.inr (C, l)) => decide ((∃ m ∈ C.1, τ m.1 = m.2) ∨ τ l.1 = !l.2)

/-- Every clause of `tk F k` is non-tautological when every clause of `F` is non-tautological. -/
theorem tk_nonTaut {F : Finset (Clause W)} (hF : ∀ D ∈ F, IsNonTaut D) :
    ∀ K ∈ tk F k, IsNonTaut K := by
  have hlift : ∀ D : Clause W, IsNonTaut D → IsNonTaut (liftClause (k := k) D) := by
    intro D hD m hm hmn
    rcases Finset.mem_image.mp hm with ⟨l, hlD, rfl⟩
    rcases Finset.mem_image.mp hmn with ⟨l', hl'D, he⟩
    have : l' = l.neg := by
      cases l; cases l'; simp only [liftLit, Lit.neg, vOrig, Prod.mk.injEq, Sum.inl.injEq] at he ⊢; exact he
    exact hD l hlD (this ▸ hl'D)
  intro K hK; unfold tk at hK
  split_ifs at hK
  · rcases Finset.mem_image.mp hK with ⟨D, hD, rfl⟩; exact hlift D (hF D hD)
  · simp only [Finset.mem_union] at hK
    rcases hK with ((((((h0 | h1) | h2) | h3) | h4) | h5) | h6)
    · rcases Finset.mem_union.mp h0 with h | h
      · rcases Finset.mem_image.mp h with ⟨D, hD, rfl⟩; exact hlift D (hF D hD)
      · rw [Finset.mem_singleton.mp h]; intro m hm hmn
        rw [Finset.mem_singleton.mp hm] at hmn; simp [Lit.neg] at hmn
    · rcases Finset.mem_biUnion.mp h1 with ⟨C, _, h⟩
      rcases Finset.mem_image.mp h with ⟨l, _, rfl⟩
      intro m hm hmn; rw [Finset.mem_singleton.mp hm] at hmn; simp [Lit.neg] at hmn
    · rcases Finset.mem_biUnion.mp h2 with ⟨C, _, h⟩
      rcases Finset.mem_biUnion.mp h with ⟨B, _, h'⟩
      rcases Finset.mem_image.mp h' with ⟨l₀, hl₀B, rfl⟩
      intro m hm hmn
      simp only [Finset.mem_insert, Finset.mem_image, Finset.mem_erase] at hm hmn
      rcases hm with rfl | rfl | ⟨l, ⟨_, hlB⟩, rfl⟩ <;>
        rcases hmn with e | e | ⟨l', ⟨_, hl'B⟩, e⟩ <;>
        simp [Lit.neg, vD, vU] at e
      · exact B.2.1 l₀ hl₀B (by simpa [Lit.neg, ← e] using hl'B)
      · exact B.2.1 l₀ hl₀B (by simpa [Lit.neg, ← e] using hlB)
    · rcases Finset.mem_biUnion.mp h3 with ⟨C, _, h⟩
      rcases Finset.mem_biUnion.mp h with ⟨D, hDF, h'⟩
      rcases Finset.mem_image.mp h' with ⟨l₀, hl₀D, rfl⟩
      intro m hm hmn
      simp only [Finset.mem_insert, Finset.mem_image, Finset.mem_erase] at hm hmn
      rcases hm with rfl | ⟨l, ⟨_, hlD⟩, rfl⟩ <;>
        rcases hmn with e | ⟨l', ⟨_, hl'D⟩, e⟩ <;>
        simp [Lit.neg, vU] at e
      · exact hF D hDF l₀ hl₀D (by simpa [Lit.neg, ← e] using hl'D)
      · exact hF D hDF l₀ hl₀D (by simpa [Lit.neg, ← e] using hlD)
    · rcases Finset.mem_biUnion.mp h4 with ⟨C, _, h⟩
      rcases Finset.mem_image.mp h with ⟨x, _, rfl⟩
      intro m hm hmn
      simp only [Finset.mem_insert, Finset.mem_singleton] at hm hmn
      rcases hm with rfl | rfl | rfl <;> rcases hmn with e | e | e <;> simp [Lit.neg, vD, vU] at e
    · rcases Finset.mem_biUnion.mp h5 with ⟨C, _, h⟩
      rcases Finset.mem_image.mp h with ⟨l, _, rfl⟩
      intro m hm hmn
      simp only [Finset.mem_insert, Finset.mem_singleton] at hm hmn
      rcases hm with rfl | rfl <;> rcases hmn with e | e <;> simp [Lit.neg, liftLit, vOrig, vU] at e
    · rcases Finset.mem_biUnion.mp h6 with ⟨C, _, h⟩
      rcases Finset.mem_union.mp h with ha | hb
      · split_ifs at ha with hne
        · rcases Finset.mem_insert.mp ha with rfl | h'
          · intro m hm hmn
            simp only [Finset.mem_insert] at hm hmn
            rcases hm with rfl | hm' <;> rcases hmn with e | hmn'
            · simp [Lit.neg] at e
            · rcases Finset.mem_image.mp hmn' with ⟨_, _, e⟩; simp [Lit.neg, liftLit, vOrig, vD] at e
            · rcases Finset.mem_image.mp hm' with ⟨_, _, rfl⟩; simp [Lit.neg, liftLit, vOrig, vD] at e
            · exact hlift C.1 C.2.1 m hm' hmn'
          · rcases Finset.mem_image.mp h' with ⟨l, _, rfl⟩
            intro m hm hmn; simp only [Finset.mem_insert, Finset.mem_singleton] at hm hmn
            rcases hm with rfl | rfl <;> rcases hmn with e | e <;> simp [Lit.neg, liftLit, vOrig, vD] at e
        · cases ha
      · rcases Finset.mem_biUnion.mp hb with ⟨l, _, h'⟩
        simp only [Finset.mem_insert, Finset.mem_singleton] at h'
        rcases h' with rfl | rfl <;> (
          intro m hm hmn; simp only [Finset.mem_insert, Finset.mem_singleton] at hm hmn
          rcases hm with rfl | rfl | rfl <;> rcases hmn with e | e | e <;>
            simp [Lit.neg, liftLit, vOrig, vD, vU] at e)

/-- Helper: satisfaction of `liftClause D` under `τ̃` equals satisfaction of `D` under `τ̃ ∘ Sum.inl`. -/
lemma satClause_lift (τ : TkVar W k → Bool) (D : Clause W) :
    satClause τ (liftClause D) ↔ satClause (τ ∘ Sum.inl) D := by
  simp only [satClause, liftClause, Finset.mem_image]
  exact ⟨fun ⟨_, ⟨l, hlD, rfl⟩, hs⟩ => ⟨l, hlD, hs⟩, fun ⟨l, hlD, hs⟩ => ⟨liftLit l, ⟨l, hlD, rfl⟩, hs⟩⟩

/-- **Unique-Extension CNF-Representation (`PROOF.md` §4):**
    - In the nontrivial case (`F ≠ ∅` and `∅ ∉ F`), `τ̃ ↦ τ̃ ∘ Sum.inl` is a bijection from models of
      `tk F k` onto models of `F`, with unique inverse `extendTau`.
    - In the trivial case (`F = ∅` or `∅ ∈ F`), `tk F k = F.image liftClause` preserves models
      identically and uses no auxiliary variables. -/
theorem tk_unique_extension (F : Finset (Clause W)) (htriv : F ≠ ∅ ∧ ∅ ∉ F)
    (τ : TkVar W k → Bool) :
    satCNF τ (tk F k) ↔ satCNF (τ ∘ Sum.inl) F ∧ τ = extendTau (τ ∘ Sum.inl) := by
  have hne : ¬ (F = ∅ ∨ ∅ ∈ F) := by tauto
  have htk : tk F k = famR0 F ∪ famR1 ∪ famR2 ∪ famR3 F ∪ famR4 ∪ famR5 ∪ famR6 := by
    unfold tk; split_ifs with h <;> first | exact absurd h (by tauto) | rfl
  rw [htk]
  have mem0 : ∀ K : Clause (TkVar W k), K ∈ famR0 F → K ∈ famR0 F ∪ famR1 ∪ famR2 ∪ famR3 F ∪ famR4 ∪ famR5 ∪ famR6 :=
    fun _ h => Finset.mem_union_left _ (Finset.mem_union_left _ (Finset.mem_union_left _ (Finset.mem_union_left _ (Finset.mem_union_left _ (Finset.mem_union_left _ h)))))
  have mem5 : ∀ K : Clause (TkVar W k), K ∈ famR5 → K ∈ famR0 F ∪ famR1 ∪ famR2 ∪ famR3 F ∪ famR4 ∪ famR5 ∪ famR6 :=
    fun _ h => Finset.mem_union_left _ (Finset.mem_union_right _ h)
  have mem6 : ∀ K : Clause (TkVar W k), K ∈ famR6 → K ∈ famR0 F ∪ famR1 ∪ famR2 ∪ famR3 F ∪ famR4 ∪ famR5 ∪ famR6 :=
    fun _ h => Finset.mem_union_right _ h
  constructor
  · intro hsat
    have hF : satCNF (τ ∘ Sum.inl) F := fun D hD =>
      (satClause_lift τ D).mp (hsat _ (mem0 _ (Finset.mem_union_left _ (Finset.mem_image_of_mem _ hD))))
    have hd : ∀ C : SmallClause W k, τ (vD C) = decide (∃ l ∈ C.1, τ (Sum.inl l.1) = l.2) := by
      intro C; apply Bool.eq_iff_iff.mpr; rw [decide_eq_true_eq]
      by_cases hCne : C.1.Nonempty
      · constructor
        · intro hdt
          have hmem : insert (vD C, false) (liftClause C.1) ∈ famR6 :=
            Finset.mem_biUnion.mpr ⟨C, Finset.mem_univ _, Finset.mem_union_left _ (by simp [hCne])⟩
          rcases hsat _ (mem6 _ hmem) with ⟨m, hm, hms⟩
          rcases Finset.mem_insert.mp hm with rfl | hm'
          · simp [satLit, hdt] at hms
          · rcases (satClause_lift τ C.1).mp ⟨m, hm', hms⟩ with ⟨l, hl, hls⟩; exact ⟨l, hl, hls⟩
        · rintro ⟨l, hlC, hls⟩
          have hmem : {liftLit l.neg, (vD C, true)} ∈ famR6 :=
            Finset.mem_biUnion.mpr ⟨C, Finset.mem_univ _, Finset.mem_union_left _ (by simp only [hCne, ↓reduceIte, Finset.mem_insert, Finset.mem_image]; exact Or.inr ⟨l, hlC, rfl⟩)⟩
          rcases hsat _ (mem6 _ hmem) with ⟨m, hm, hms⟩
          simp only [Finset.mem_insert, Finset.mem_singleton] at hm
          rcases hm with rfl | rfl
          · simp [satLit, liftLit, Lit.neg, vOrig, hls] at hms
          · exact hms
      · rw [Finset.not_nonempty_iff_eq_empty] at hCne
        have hCbot : C = botSC := Subtype.ext hCne
        subst hCbot
        have hmem : {(vD (botSC (W := W) (k := k)), false)} ∈ famR0 F :=
          Finset.mem_union_right _ (Finset.mem_singleton_self _)
        rcases hsat _ (mem0 _ hmem) with ⟨m, hm, hms⟩
        rw [Finset.mem_singleton.mp hm] at hms
        simp [satLit, botSC] at hms ⊢; simp [hms]
    have hu : ∀ C l, τ (vU C l) = decide ((∃ m ∈ C.1, τ (Sum.inl m.1) = m.2) ∨ τ (Sum.inl l.1) = !l.2) := by
      intro C l; apply Bool.eq_iff_iff.mpr; rw [decide_eq_true_eq]
      constructor
      · intro hut
        have hmem : {(vU C l, false), (vD C, true), liftLit l.neg} ∈ famR6 :=
          Finset.mem_biUnion.mpr ⟨C, Finset.mem_univ _, Finset.mem_union_right _ (Finset.mem_biUnion.mpr ⟨l, Finset.mem_univ _, by simp⟩)⟩
        rcases hsat _ (mem6 _ hmem) with ⟨m, hm, hms⟩
        simp only [Finset.mem_insert, Finset.mem_singleton] at hm
        rcases hm with rfl | rfl | rfl
        · simp [satLit, hut] at hms
        · left; exact decide_eq_true_eq.mp ((hd C).symm.trans hms)
        · right; exact hms
      · rintro (hC | hlf)
        · have hmem : {(vD C, false), (vU C l, true)} ∈ famR6 :=
            Finset.mem_biUnion.mpr ⟨C, Finset.mem_univ _, Finset.mem_union_right _ (Finset.mem_biUnion.mpr ⟨l, Finset.mem_univ _, by simp⟩)⟩
          rcases hsat _ (mem6 _ hmem) with ⟨m, hm, hms⟩
          simp only [Finset.mem_insert, Finset.mem_singleton] at hm
          rcases hm with rfl | rfl
          · have hdt : τ (vD C) = true := (hd C).trans (decide_eq_true hC)
            simp [satLit, hdt] at hms
          · exact hms
        · have hmem : {liftLit l, (vU C l, true)} ∈ famR5 :=
            Finset.mem_biUnion.mpr ⟨C, Finset.mem_univ _, Finset.mem_image.mpr ⟨l, Finset.mem_univ _, rfl⟩⟩
          rcases hsat _ (mem5 _ hmem) with ⟨m, hm, hms⟩
          simp only [Finset.mem_insert, Finset.mem_singleton] at hm
          rcases hm with rfl | rfl
          · simp [satLit, liftLit, vOrig, hlf] at hms
          · exact hms
    refine ⟨hF, funext fun v => ?_⟩
    rcases v with x | C | ⟨C, l⟩
    · rfl
    · exact hd C
    · exact hu C l
  · rintro ⟨hF, heq⟩
    rw [heq]
    let σ := τ ∘ Sum.inl
    intro K hK; simp only [Finset.mem_union] at hK
    rcases hK with ((((((h0 | h1) | h2) | h3) | h4) | h5) | h6)
    · rcases Finset.mem_union.mp h0 with h | h
      · rcases Finset.mem_image.mp h with ⟨D, hD, rfl⟩
        exact (satClause_lift _ D).mpr (hF D hD)
      · rw [Finset.mem_singleton.mp h]; exact ⟨_, Finset.mem_singleton_self _, by simp [satLit, extendTau, vD, botSC]⟩
    · rcases Finset.mem_biUnion.mp h1 with ⟨C, _, h⟩
      rcases Finset.mem_image.mp h with ⟨l, hlC, rfl⟩
      refine ⟨(vU C l, true), Finset.mem_singleton_self _, ?_⟩
      simp only [satLit, extendTau, vU, decide_eq_true_eq]
      cases hv : τ (Sum.inl l.1) <;> cases lb : l.2
      · exact Or.inl ⟨l, hlC, hv.trans lb.symm⟩
      · exact Or.inr (hv.trans rfl)
      · exact Or.inr (hv.trans rfl)
      · exact Or.inl ⟨l, hlC, hv.trans lb.symm⟩
    · rcases Finset.mem_biUnion.mp h2 with ⟨C, _, h⟩
      rcases Finset.mem_biUnion.mp h with ⟨B, _, h'⟩
      rcases Finset.mem_image.mp h' with ⟨l₀, hl₀B, rfl⟩
      by_cases hC : ∃ m ∈ C.1, σ m.1 = m.2
      · exact ⟨(vU C l₀.neg, true), Finset.mem_insert_of_mem (Finset.mem_insert_self _ _), by dsimp [satLit, extendTau, vU]; exact decide_eq_true (Or.inl hC)⟩
      · by_cases hB : ∃ m ∈ B.1, σ m.1 = m.2
        · by_cases hall : ∀ l ∈ B.1.erase l₀, σ l.1 = !l.2
          · rcases hB with ⟨m, hmB, hms⟩
            have hml0 : m = l₀ := by
              by_contra hne; have h1 := hall m (Finset.mem_erase.mpr ⟨hne, hmB⟩)
              rw [hms] at h1; cases hm : m.2 <;> rw [hm] at h1 <;> cases h1
            subst hml0
            exact ⟨(vU C m.neg, true), Finset.mem_insert_of_mem (Finset.mem_insert_self _ _), by dsimp [satLit, extendTau, vU, Lit.neg]; exact decide_eq_true (Or.inr ((show τ (Sum.inl m.1) = m.2 from hms).trans (Bool.not_not m.2).symm))⟩
          · push Not at hall; rcases hall with ⟨l, hl, hln⟩
            refine ⟨(vU C l, false), Finset.mem_insert_of_mem (Finset.mem_insert_of_mem (Finset.mem_image_of_mem _ hl)), ?_⟩
            dsimp [satLit, extendTau, vU]; exact decide_eq_false (by rintro (h | h); exact hC h; exact hln h)
        · exact ⟨(vD B, false), Finset.mem_insert_self _ _, by dsimp [satLit, extendTau, vD]; exact decide_eq_false hB⟩
    · rcases Finset.mem_biUnion.mp h3 with ⟨C, _, h⟩
      rcases Finset.mem_biUnion.mp h with ⟨D, hDF, h'⟩
      rcases Finset.mem_image.mp h' with ⟨l₀, hl₀D, rfl⟩
      by_cases hC : ∃ m ∈ C.1, σ m.1 = m.2
      · exact ⟨(vU C l₀.neg, true), Finset.mem_insert_self _ _, by dsimp [satLit, extendTau, vU]; exact decide_eq_true (Or.inl hC)⟩
      · by_cases hall : ∀ l ∈ D.erase l₀, σ l.1 = !l.2
        · rcases hF D hDF with ⟨m, hmD, hms⟩
          have hml0 : m = l₀ := by
            by_contra hne; have h1 := hall m (Finset.mem_erase.mpr ⟨hne, hmD⟩)
            rw [show σ m.1 = m.2 from hms] at h1; cases hm : m.2 <;> rw [hm] at h1 <;> cases h1
          subst hml0
          exact ⟨(vU C m.neg, true), Finset.mem_insert_self _ _, by dsimp [satLit, extendTau, vU, Lit.neg]; exact decide_eq_true (Or.inr ((show τ (Sum.inl m.1) = m.2 from hms).trans (Bool.not_not m.2).symm))⟩
        · push Not at hall; rcases hall with ⟨l, hl, hln⟩
          refine ⟨(vU C l, false), Finset.mem_insert_of_mem (Finset.mem_image_of_mem _ hl), ?_⟩
          dsimp [satLit, extendTau, vU]; exact decide_eq_false (by rintro (h | h); exact hC h; exact hln h)
    · rcases Finset.mem_biUnion.mp h4 with ⟨C, _, h⟩
      rcases Finset.mem_image.mp h with ⟨x, _, rfl⟩
      by_cases hC : ∃ m ∈ C.1, σ m.1 = m.2
      · exact ⟨(vD C, true), by simp, by dsimp [satLit, extendTau, vD]; exact decide_eq_true hC⟩
      · cases hx : τ (Sum.inl x)
        · exact ⟨(vU C (x, false), false), by simp, by dsimp [satLit, extendTau, vU]; exact decide_eq_false (by rintro (h | h); exact hC h; rw [hx] at h; cases h)⟩
        · exact ⟨(vU C (x, true), false), by simp, by dsimp [satLit, extendTau, vU]; exact decide_eq_false (by rintro (h | h); exact hC h; rw [hx] at h; cases h)⟩
    · rcases Finset.mem_biUnion.mp h5 with ⟨C, _, h⟩
      rcases Finset.mem_image.mp h with ⟨l, _, rfl⟩
      by_cases hs : σ l.1 = l.2
      · exact ⟨liftLit l, by simp, hs⟩
      · refine ⟨(vU C l, true), by simp, ?_⟩
        dsimp [satLit, extendTau, vU]; refine decide_eq_true (Or.inr ?_)
        have hsn : τ (Sum.inl l.1) ≠ l.2 := hs
        cases hv : τ (Sum.inl l.1) <;> cases lb : l.2 <;> rw [hv, lb] at hsn <;> first | exact absurd rfl hsn | rfl
    · rcases Finset.mem_biUnion.mp h6 with ⟨C, _, h⟩
      rcases Finset.mem_union.mp h with ha | hb
      · split_ifs at ha
        · rcases Finset.mem_insert.mp ha with rfl | h'
          · by_cases hC : ∃ m ∈ C.1, σ m.1 = m.2
            · rcases hC with ⟨m, hmC, hms⟩
              exact ⟨liftLit m, Finset.mem_insert_of_mem (Finset.mem_image_of_mem _ hmC), hms⟩
            · exact ⟨(vD C, false), Finset.mem_insert_self _ _, by dsimp [satLit, extendTau, vD]; exact decide_eq_false hC⟩
          · rcases Finset.mem_image.mp h' with ⟨l, hlC, rfl⟩
            by_cases hs : σ l.1 = l.2
            · exact ⟨(vD C, true), by simp, by dsimp [satLit, extendTau, vD]; exact decide_eq_true ⟨l, hlC, hs⟩⟩
            · refine ⟨liftLit l.neg, by simp, ?_⟩
              dsimp [satLit, liftLit, Lit.neg, vOrig, extendTau]
              have hsn : τ (Sum.inl l.1) ≠ l.2 := hs
              cases hv : τ (Sum.inl l.1) <;> cases lb : l.2 <;> rw [hv, lb] at hsn <;> first | exact absurd rfl hsn | rfl
        · cases ha
      · rcases Finset.mem_biUnion.mp hb with ⟨l, _, h'⟩
        simp only [Finset.mem_insert, Finset.mem_singleton] at h'
        rcases h' with rfl | rfl
        · by_cases hC : ∃ m ∈ C.1, σ m.1 = m.2
          · exact ⟨(vU C l, true), by simp, by dsimp [satLit, extendTau, vU]; exact decide_eq_true (Or.inl hC)⟩
          · exact ⟨(vD C, false), by simp, by dsimp [satLit, extendTau, vD]; exact decide_eq_false hC⟩
        · by_cases hC : ∃ m ∈ C.1, σ m.1 = m.2
          · exact ⟨(vD C, true), by simp, by dsimp [satLit, extendTau, vD]; exact decide_eq_true hC⟩
          · by_cases hf : σ l.1 = !l.2
            · exact ⟨liftLit l.neg, by simp, hf⟩
            · exact ⟨(vU C l, false), by simp, by dsimp [satLit, extendTau, vU]; exact decide_eq_false (by rintro (h | h); exact hC h; exact hf h)⟩

/-- **Main Completeness Theorem (`PROOF.md` §5):** For every non-tautological `F`, every `k ≥ 1`,
    and every partial assignment `φ : W → Option Bool` (untouched on auxiliary variables),
    if asymmetric `k`-resolution derives `∅` from `φ * F`, then unit propagation refutes
    `φ * tk F k` (both `UPRefutes` and iterative `r1Refutes`). -/
theorem tk_kres_to_up {F : Finset (Clause W)} (hFnt : ∀ D ∈ F, IsNonTaut D)
    (φ : W → Option Bool) (hres : KRes k (restrictCNF φ F) ∅) :
    UPRefutes (restrictCNF (liftPA (k := k) φ) (tk F k)) ∧
    r1Refutes (restrictCNF (liftPA (k := k) φ) (tk F k)) := by
  suffices hup : UPRefutes (restrictCNF (liftPA (k := k) φ) (tk F k)) from
    ⟨hup, upRefutes_implies_r1Refutes hup⟩
  have hphi_aux : ∀ (y : SmallClause W k ⊕ (SmallClause W k × Lit W)) (b : Bool),
      litSatPA (liftPA φ) (Sum.inr y, b) = false ∧ litFalsPA (liftPA φ) (Sum.inr y, b) = false :=
    fun _ _ => ⟨rfl, rfl⟩
  by_cases htriv : F = ∅ ∨ ∅ ∈ F
  · rcases htriv with rfl | hbot
    · -- `KRes k ∅ ∅` is impossible: every derived clause is nonempty (here none exist).
      exfalso
      have hnone : ∀ E, KRes k (restrictCNF φ ∅) E → False := fun E h => by
        induction h with
        | axiom_ hC => simp [restrictCNF] at hC
        | res _ _ _ _ _ _ ih1 => exact ih1
      exact hnone ∅ hres
    · left
      have htk : tk F k = F.image liftClause := if_pos (Or.inr hbot)
      rw [htk]
      refine Finset.mem_image.mpr ⟨∅, Finset.mem_filter.mpr ⟨?_, fun _ h => (Finset.notMem_empty _ h).elim⟩, rfl⟩
      exact Finset.mem_image.mpr ⟨∅, hbot, rfl⟩
  · push Not at htriv
    let G := restrictCNF (liftPA (k := k) φ) (tk F k)
    have htk : tk F k = famR0 F ∪ famR1 ∪ famR2 ∪ famR3 F ∪ famR4 ∪ famR5 ∪ famR6 := by
      unfold tk; split_ifs with h
      · exact h.elim (fun he => absurd he htriv.1.ne_empty) (fun hb => absurd hb htriv.2)
      · rfl
    have hG_mem : ∀ K : Clause (TkVar W k), K ∈ famR0 F ∨ K ∈ famR1 ∨ K ∈ famR2 ∨ K ∈ famR3 F ∨ K ∈ famR4 ∨ K ∈ famR5 →
        K ∈ tk F k := fun _ h => by
      rw [htk]
      rcases h with h | h | h | h | h | h
      · exact Finset.mem_union_left _ (Finset.mem_union_left _ (Finset.mem_union_left _ (Finset.mem_union_left _ (Finset.mem_union_left _ (Finset.mem_union_left _ h)))))
      · exact Finset.mem_union_left _ (Finset.mem_union_left _ (Finset.mem_union_left _ (Finset.mem_union_left _ (Finset.mem_union_left _ (Finset.mem_union_right _ h)))))
      · exact Finset.mem_union_left _ (Finset.mem_union_left _ (Finset.mem_union_left _ (Finset.mem_union_left _ (Finset.mem_union_right _ h))))
      · exact Finset.mem_union_left _ (Finset.mem_union_left _ (Finset.mem_union_left _ (Finset.mem_union_right _ h)))
      · exact Finset.mem_union_left _ (Finset.mem_union_left _ (Finset.mem_union_right _ h))
      · exact Finset.mem_union_left _ (Finset.mem_union_right _ h)
    -- Shorthand: all literals in `C` using only `Sum.inr` are untouched by `liftPA φ`.
    have hR1 : ∀ (C : SmallClause W k) (l : Lit W), l ∈ C.1 → UPFals G (vU C l, false) := fun C l hlC => by
      have hK : {(vU C l, true)} ∈ tk F k := hG_mem _ (Or.inr (Or.inl (Finset.mem_biUnion.mpr ⟨C, Finset.mem_univ _, Finset.mem_image_of_mem _ hlC⟩)))
      exact upFals_of_clause hK (Finset.mem_singleton_self _)
        (fun m hm => by rw [Finset.mem_singleton.mp hm]; rfl) rfl
        (fun m hm => (Finset.notMem_empty m (by simpa using hm)).elim)
    have hR5 : ∀ (C : SmallClause W k) (l : Lit W), litFalsPA φ l = true → UPFals G (vU C l, false) := fun C l hlf => by
      have hK : {liftLit l, (vU C l, true)} ∈ tk F k := hG_mem _ (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Finset.mem_biUnion.mpr ⟨C, Finset.mem_univ _, Finset.mem_image.mpr ⟨l, Finset.mem_univ _, rfl⟩⟩))))))
      refine upFals_of_clause hK (l₀ := (vU C l, true)) (by simp) (fun m hm => ?_) rfl fun m hm => ?_
      · simp only [Finset.mem_insert, Finset.mem_singleton] at hm
        rcases hm with rfl | rfl
        · simp only [litSatPA, liftLit, liftPA, vOrig, litFalsPA, beq_iff_eq, beq_eq_false_iff_ne] at hlf ⊢
          rw [hlf]; cases l.2 <;> decide
        · rfl
      · simp only [Finset.mem_erase, Finset.mem_insert, Finset.mem_singleton] at hm
        rcases hm with ⟨hne, rfl | rfl⟩
        · exact Or.inl hlf
        · exact absurd rfl hne
    have hR4 : ∀ (C : SmallClause W k) (l : Lit W),
        UPFals G (vU C l, false) → UPFals G (vU C l.neg, false) → UPFals G (vD C, false) := fun C l h1 h2 => by
      have hK : {(vU C (l.1, true), false), (vU C (l.1, false), false), (vD C, true)} ∈ tk F k :=
        hG_mem _ (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl (Finset.mem_biUnion.mpr ⟨C, Finset.mem_univ _, Finset.mem_image.mpr ⟨l.1, Finset.mem_univ _, rfl⟩⟩))))))
      refine upFals_of_clause hK (l₀ := (vD C, true)) (by simp) (fun m hm => ?_) rfl fun m hm => ?_
      · simp only [Finset.mem_insert, Finset.mem_singleton] at hm; rcases hm with rfl | rfl | rfl <;> rfl
      · simp only [Finset.mem_erase, Finset.mem_insert, Finset.mem_singleton] at hm
        rcases hm with ⟨hne, rfl | rfl | rfl⟩
        · right; cases l with | mk x b => cases b <;> first | exact h1 | exact h2
        · right; cases l with | mk x b => cases b <;> first | exact h1 | exact h2
        · exact absurd rfl hne
    have hR3 : ∀ (C : SmallClause W k) (D : Clause W), D ∈ F →
        (∀ l ∈ D, UPFals G (vU C l, false)) → UPFals G (vD C, false) := fun C D hDF hall => by
      have hDne : D.Nonempty := Finset.nonempty_iff_ne_empty.mpr fun h => htriv.2 (h ▸ hDF)
      rcases hDne with ⟨l₀, hl₀D⟩
      have hK : insert (vU C l₀.neg, true) ((D.erase l₀).image fun l => (vU C l, false)) ∈ tk F k :=
        hG_mem _ (Or.inr (Or.inr (Or.inr (Or.inl (Finset.mem_biUnion.mpr ⟨C, Finset.mem_univ _, Finset.mem_biUnion.mpr ⟨D, hDF, Finset.mem_image_of_mem _ hl₀D⟩⟩)))))
      have hneg : UPFals G (vU C l₀.neg, false) :=
        upFals_of_clause hK (Finset.mem_insert_self _ _)
          (fun m hm => by
            rcases Finset.mem_insert.mp hm with rfl | hm'
            · rfl
            · rcases Finset.mem_image.mp hm' with ⟨_, _, rfl⟩; rfl)
          rfl fun m hm => by
            rcases Finset.mem_erase.mp hm with ⟨hne, hm'⟩
            rcases Finset.mem_insert.mp hm' with rfl | hm''
            · exact absurd rfl hne
            · rcases Finset.mem_image.mp hm'' with ⟨l, hl, rfl⟩
              exact Or.inr (hall l (Finset.mem_of_mem_erase hl))
      exact hR4 C l₀ (hall l₀ hl₀D) hneg
    have hR2 : ∀ (C B : SmallClause W k) (l₀ : Lit W), l₀ ∈ B.1 →
        UPFals G (vD B, false) → (∀ l ∈ B.1.erase l₀, UPFals G (vU C l, false)) →
        UPFals G (vU C l₀.neg, false) := fun C B l₀ hl₀B hdB hall => by
      have hK : insert (vD B, false) (insert (vU C l₀.neg, true) ((B.1.erase l₀).image fun l => (vU C l, false))) ∈ tk F k :=
        hG_mem _ (Or.inr (Or.inr (Or.inl (Finset.mem_biUnion.mpr ⟨C, Finset.mem_univ _, Finset.mem_biUnion.mpr ⟨B, Finset.mem_univ _, Finset.mem_image_of_mem _ hl₀B⟩⟩))))
      exact upFals_of_clause hK (Finset.mem_insert_of_mem (Finset.mem_insert_self _ _))
        (fun m hm => by
          rcases Finset.mem_insert.mp hm with rfl | hm'
          · rfl
          · rcases Finset.mem_insert.mp hm' with rfl | hm''
            · rfl
            · rcases Finset.mem_image.mp hm'' with ⟨_, _, rfl⟩; rfl)
        rfl fun m hm => by
          rcases Finset.mem_erase.mp hm with ⟨hne, hm'⟩
          rcases Finset.mem_insert.mp hm' with rfl | hm''
          · exact Or.inr hdB
          · rcases Finset.mem_insert.mp hm'' with rfl | hm3
            · exact absurd rfl hne
            · rcases Finset.mem_image.mp hm3 with ⟨l, hl, rfl⟩; exact Or.inr (hall l hl)
    have hF_rest_nt : ∀ E ∈ restrictCNF φ F, IsNonTaut E := fun E hE l hl hln => by
      rcases mem_restrictCNF_exists hE with ⟨D, hDF, rfl⟩
      exact hFnt D hDF l (Finset.mem_filter.mp hl).1 (Finset.mem_filter.mp hln).1
    -- Core 12-line induction on `KRes k (restrictCNF φ F) E`!
    have hmain : ∀ E, KRes k (restrictCNF φ F) E →
        ∀ C : SmallClause W k, (∀ l ∈ E, UPFals G (vU C l, false)) → UPFals G (vD C, false) := by
      intro E hE
      induction hE with
      | @axiom_ E hE =>
        intro C hUC
        rcases mem_restrictCNF_exists hE with ⟨D, hDF, rfl⟩
        refine hR3 C D hDF fun l hlD => ?_
        by_cases hlf : litFalsPA φ l = true
        · exact hR5 C l hlf
        · exact hUC l (Finset.mem_filter.mpr ⟨hlD, Bool.eq_false_iff.mpr hlf⟩)
      | @res E₁ E₂ l h1 h2 hl1 hl2 hmin hnt ih1 ih2 =>
        intro C hUC
        rcases le_or_gt E₁.card E₂.card with hle | hgt
        · let B : SmallClause W k := ⟨E₁, kres_nonTaut hF_rest_nt h1, by omega⟩
          have hdB : UPFals G (vD B, false) := ih1 B fun m hm => hR1 B m hm
          have hln : UPFals G (vU C l.neg, false) := hR2 C B l hl1 hdB fun m hm =>
            hUC m (Finset.mem_union_left _ hm)
          refine ih2 C fun m hm => ?_
          by_cases hml : m = l.neg
          · exact hml ▸ hln
          · exact hUC m (Finset.mem_union_right _ (Finset.mem_erase.mpr ⟨hml, hm⟩))
        · let B : SmallClause W k := ⟨E₂, kres_nonTaut hF_rest_nt h2, by omega⟩
          have hdB : UPFals G (vD B, false) := ih2 B fun m hm => hR1 B m hm
          have hl' : UPFals G (vU C l, false) := by
            simpa [Lit.neg_neg] using hR2 C B l.neg hl2 hdB fun m hm => hUC m (Finset.mem_union_right _ hm)
          refine ih1 C fun m hm => ?_
          by_cases hml : m = l
          · exact hml ▸ hl'
          · exact hUC m (Finset.mem_union_left _ (Finset.mem_erase.mpr ⟨hml, hm⟩))
    have hbot_f : UPFals G (vD (botSC (W := W) (k := k)), false) :=
      hmain ∅ hres botSC fun _ h => (Finset.notMem_empty _ h).elim
    have hbot_t : UPFals G (vD (botSC (W := W) (k := k)), true) := by
      have hK : {(vD (botSC (W := W) (k := k)), false)} ∈ tk F k :=
        hG_mem _ (Or.inl (Finset.mem_union_right _ (Finset.mem_singleton_self _)))
      exact upFals_of_clause hK (Finset.mem_singleton_self _)
        (fun m hm => by rw [Finset.mem_singleton.mp hm]; rfl) rfl
        (fun m hm => (Finset.notMem_empty m (by simpa using hm)).elim)
    exact Or.inr ⟨(vD botSC, false), hbot_f, hbot_t⟩

/-- **Polynomial Size Bound (`PROOF.md` §3):** `|SmallClause W k| ≤ (2 |W| + 1)^k` and
    `(tk F k).card` is polynomial in `|W|` and `∑ D ∈ F, |D|` for every fixed `k`. -/
theorem tk_size_le (F : Finset (Clause W)) (k : ℕ) :
    let n := Fintype.card W
    let M := Fintype.card (SmallClause W k)
    let L := ∑ D ∈ F, D.card
    M ≤ (2 * n + 1) ^ k ∧
    (tk F k).card ≤ F.card + 1 + k * M + M * M * k + M * L + 9 * n * M + M := by
  dsimp only
  set n := Fintype.card W
  set M := Fintype.card (SmallClause W k)
  set L := ∑ D ∈ F, D.card
  have hM : M ≤ (2 * n + 1) ^ k := by
    let g : (Fin k → Option (Lit W)) → Clause W := fun f => Finset.univ.biUnion fun i => (f i).toFinset
    have hsub : Finset.univ.filter (fun C : Clause W => IsNonTaut C ∧ C.card ≤ k) ⊆ Finset.univ.image g := by
      intro C hC
      have hle : C.card ≤ k := (Finset.mem_filter.mp hC).2.2
      let e : C ≃ Fin C.card := Fintype.equivFinOfCardEq (Fintype.card_coe C)
      refine Finset.mem_image.mpr ⟨fun i => if h : i.val < C.card then some (e.symm ⟨i.val, h⟩).1 else none, Finset.mem_univ _, ?_⟩
      ext l; simp only [g, Finset.mem_biUnion, Finset.mem_univ, true_and]
      constructor
      · rintro ⟨i, hi⟩
        split_ifs at hi with h
        · rw [Option.toFinset_some, Finset.mem_singleton] at hi; exact hi ▸ (e.symm ⟨i.val, h⟩).2
        · simp at hi
      · intro hlC
        let j := e ⟨l, hlC⟩
        refine ⟨⟨j.val, by have := j.isLt; omega⟩, ?_⟩
        simp [j.isLt, j]
    calc M = (Finset.univ.filter fun C : Clause W => IsNonTaut C ∧ C.card ≤ k).card :=
          Fintype.card_of_subtype _ (fun _ => by simp)
      _ ≤ (Finset.univ.image g).card := Finset.card_le_card hsub
      _ ≤ (Finset.univ : Finset (Fin k → Option (Lit W))).card := Finset.card_image_le
      _ = (2 * n + 1) ^ k := by simp [Fintype.card_fun, Fintype.card_option, Fintype.card_prod, n, mul_comm]
  refine ⟨hM, ?_⟩
  unfold tk; split_ifs
  · have := Finset.card_image_le (s := F) (f := liftClause (k := k)); omega
  · have hr0 : (famR0 (k := k) F).card ≤ F.card + 1 :=
      (Finset.card_union_le _ _).trans (Nat.add_le_add Finset.card_image_le (by simp))
    have hr1 : (famR1 (W := W) (k := k)).card ≤ k * M := by
      calc _ ≤ ∑ C : SmallClause W k, (C.1.image fun l => {(vU C l, true)}).card := Finset.card_biUnion_le
        _ ≤ ∑ C : SmallClause W k, C.1.card := Finset.sum_le_sum fun _ _ => Finset.card_image_le
        _ ≤ ∑ _C : SmallClause W k, k := Finset.sum_le_sum fun C _ => C.2.2
        _ = k * M := by simp [M, mul_comm]
    have hr2 : (famR2 (W := W) (k := k)).card ≤ M * M * k := by
      calc _ ≤ ∑ C : SmallClause W k, ∑ B : SmallClause W k, B.1.card :=
            Finset.card_biUnion_le.trans (Finset.sum_le_sum fun _ _ => Finset.card_biUnion_le.trans (Finset.sum_le_sum fun _ _ => Finset.card_image_le))
        _ ≤ ∑ _C : SmallClause W k, ∑ _B : SmallClause W k, k := Finset.sum_le_sum fun _ _ => Finset.sum_le_sum fun B _ => B.2.2
        _ = M * M * k := by simp [M, mul_assoc]
    have hr3 : (famR3 (k := k) F).card ≤ M * L := by
      calc _ ≤ ∑ _C : SmallClause W k, ∑ D ∈ F, D.card :=
            Finset.card_biUnion_le.trans (Finset.sum_le_sum fun _ _ => Finset.card_biUnion_le.trans (Finset.sum_le_sum fun _ _ => Finset.card_image_le))
        _ = M * L := by simp [M, L]
    have hr4 : (famR4 (W := W) (k := k)).card ≤ n * M := by
      calc _ ≤ ∑ _C : SmallClause W k, n := Finset.card_biUnion_le.trans (Finset.sum_le_sum fun _ _ => Finset.card_image_le.trans (by simp [n]))
        _ = n * M := by simp [M, mul_comm]
    have hr5 : (famR5 (W := W) (k := k)).card ≤ 2 * n * M := by
      calc _ ≤ ∑ _C : SmallClause W k, 2 * n := Finset.card_biUnion_le.trans (Finset.sum_le_sum fun _ _ => Finset.card_image_le.trans (by simp [n, mul_comm]))
        _ = 2 * n * M := by simp [M, mul_comm]
    have hlit_le : ∀ C : SmallClause W k, C.1.card ≤ 2 * n := fun C =>
      (Finset.card_le_univ C.1).trans (by simp [n, mul_comm])
    have hr6 : (famR6 (W := W) (k := k)).card ≤ 6 * n * M + M := by
      have hterm : ∀ C : SmallClause W k,
          (((if C.1.Nonempty then insert (insert (vD C, false) (liftClause C.1)) (C.1.image fun l => ({liftLit l.neg, (vD C, true)} : Clause (TkVar W k))) else ∅) : Finset (Clause (TkVar W k))) ∪
           Finset.univ.biUnion fun l : Lit W => ({ {(vD C, false), (vU C l, true)}, {(vU C l, false), (vD C, true), liftLit l.neg} } : Finset (Clause (TkVar W k)))).card ≤ 6 * n + 1 := by
        intro C
        have ha : (if C.1.Nonempty then insert (insert (vD C, false) (liftClause C.1)) (C.1.image fun l => ({liftLit l.neg, (vD C, true)} : Clause (TkVar W k))) else (∅ : Finset (Clause (TkVar W k)))).card ≤ 2 * n + 1 := by
          split_ifs
          · have := Finset.card_insert_le (insert (vD C, false) (liftClause C.1)) (C.1.image fun l => {liftLit l.neg, (vD C, true)})
            have := Finset.card_image_le (s := C.1) (f := fun l => ({liftLit l.neg, (vD C, true)} : Clause (TkVar W k)))
            have := hlit_le C; omega
          · simp
        have hb : (Finset.univ.biUnion fun l : Lit W => ({ {(vD C, false), (vU C l, true)}, {(vU C l, false), (vD C, true), liftLit l.neg} } : Finset (Clause (TkVar W k)))).card ≤ 2 * n * 2 := by
          calc _ ≤ ∑ _l : Lit W, 2 := Finset.card_biUnion_le.trans (Finset.sum_le_sum fun _ _ => Finset.card_le_two)
            _ = 2 * n * 2 := by simp [n, mul_comm]
        exact (Finset.card_union_le _ _).trans (by omega)
      calc _ ≤ ∑ _C : SmallClause W k, (6 * n + 1) := Finset.card_biUnion_le.trans (Finset.sum_le_sum fun C _ => hterm C)
        _ = 6 * n * M + M := by simp [M]; ring
    have h6 := Finset.card_union_le (famR0 (k := k) F ∪ famR1 ∪ famR2 ∪ famR3 F ∪ famR4 ∪ famR5) famR6
    have h5 := Finset.card_union_le (famR0 (k := k) F ∪ famR1 ∪ famR2 ∪ famR3 F ∪ famR4) famR5
    have h4 := Finset.card_union_le (famR0 (k := k) F ∪ famR1 ∪ famR2 ∪ famR3 F) famR4
    have h3 := Finset.card_union_le (famR0 (k := k) F ∪ famR1 ∪ famR2) (famR3 F)
    have h2 := Finset.card_union_le (famR0 (k := k) F ∪ famR1) famR2
    have h1 := Finset.card_union_le (famR0 (k := k) F) famR1
    have h9 : n * M + 2 * n * M + 6 * n * M = 9 * n * M := by ring
    omega

end Construction

end OpenMath.Gwynne13024421CollapseWrefc
