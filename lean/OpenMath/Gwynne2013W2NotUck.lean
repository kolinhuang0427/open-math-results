import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Image
import Mathlib.Data.Finset.Lattice.Fold
import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Gwynne–Kullmann (2013): Proof of Conjecture `con:diffw2u2` (`W_2 ∩ USAT ⊈ U_k`)

100% unconditional Lean 4 formalization of the proof in
`targets/gwynne-1310.5746-w2-not-uck/PROOF.md`, resolving the 13-year-old open conjecture from:

> Matthew Gwynne and Oliver Kullmann,
> *"Trading inference effort versus size in CNF Knowledge Compilation"*,
> `arXiv:1310.5746v2` (`main.tex`), Section 3.3, Conjecture `con:diffw2u2` (`L2094–2096`).

## Structure of this formalization
- **Section 1:** Exact CNF definitions (`Lit`, `Clause`, `CNF`, `NonTaut`, `Satisfiable`, `USAT`,
  partial-assignment restriction `CNF.restrict`), tree resolution (`ResTree`, `ResTree.clause`,
  `ResTree.Valid`, `ResTree.NonTautValid`, soundness `usat_of_refutation`), Horton–Strahler number
  `ResTree.hts` (`Def. def:hthts`), asymmetric `k`-resolution `ResTree.IsKRes` (`Def. def:whd`),
  general classes `InU k F` (`Def. def:hardness`/`def:UC`) & `InW k F` (`Def. def:whd`),
  `Lemma 4` (`restrict_resTree`: tree-resolution restriction preserving `NonTautValid`, `hts`,
  and `IsKRes k`), exact `USAT` equivalences `inU_iff_usat_refutes` / `inW_iff_usat_kres`, and
  variable-shift invariance `refutation_unshift`.
- **Section 2:** Explicit recursive family `buildG_aux` / `F_family d` (`PROOF.md` §2), proving
  `F_1_eq_exp_diffw2u2` (verbatim clause-for-clause match with `Example exp:diffw2u2`, `L2088–2090`),
  `buildF_nonTaut`, `buildF_unitFree`, exact clause count `F_family_card = 3 * 2 ^ (d + 1)`,
  and exact variable count `F_family_vars_card = 3 * 2 ^ (d + 1) - 1`.
- **Section 3:** `Lemma 1` (`buildTreeG_aux` / `buildTreeF_aux` / `buildTreeF_spec`): explicit tree
  `2`-resolution refutation `T_d` of `F_family d` with `NonTautValid` (exact unique-clash resolution
  per `main.tex L1931`), `IsKRes 2`, and `hts = d + 2`, proving `F_family_inW2`, `F_family_not_inW1`
  (exact `whd = 2`), `F_family_usat`, and `F_family_inU_d2`.
- **Section 4:** `Lemma 2` (`buildG_flexibility`), `Lemma 3` (`F_single_restrict_reduces`: every
  single-variable restriction extends to a shift-isomorphic copy of `F_{d-1}`), base-case `d = 1`
  lower bound (`F1_hts_ge_3` via `no_hts1_of_unitFree` and all 22 explicit unit-free restrictions),
  and `Theorem 2` (`F_family_hts_lower_bound`: every refutation of `F_family d` has `hts ≥ d + 2`,
  giving `F_family_not_inU_d1`).
- **Section 5:** Main theorem `settle_con_diffw2u2` (`∀ k, ∃ F, F.NonTaut ∧ InW 2 F ∧ USAT F ∧ ¬ InU k F`),
  anti-vacuity sanity checks (`sanity_F1_exact_U3_not_U2`, `sanity_F_exact_hardness_and_whardness`,
  `sanity_inU_zero_iff`), and `#print axioms` audit on every main theorem.
-/

namespace OpenMath.Gwynne2013W2NotUck

/-! ## Section 1: CNF, Partial Assignments, Tree Resolution, `hts`, `U_k`, `W_k`, & Lemma 4 -/

section CNFAndResolution

/-- Propositional literal: variable index `var : ℕ` and polarity `pol : Bool`. -/
structure Lit where
  var : ℕ
  pol : Bool
  deriving DecidableEq, Repr

def Lit.neg (l : Lit) : Lit := ⟨l.var, !l.pol⟩
def posLit (v : ℕ) : Lit := ⟨v, true⟩
def negLit (v : ℕ) : Lit := ⟨v, false⟩

@[simp] lemma Lit.neg_var (l : Lit) : l.neg.var = l.var := rfl
@[simp] lemma Lit.neg_pol (l : Lit) : l.neg.pol = !l.pol := rfl
@[simp] lemma Lit.neg_neg (l : Lit) : l.neg.neg = l := by cases l; simp [Lit.neg]
lemma Lit.neg_ne_self (l : Lit) : l.neg ≠ l := by
  cases l with | mk v p => cases p <;> simp [Lit.neg]
lemma Lit.neg_inj {l₁ l₂ : Lit} : l₁.neg = l₂.neg ↔ l₁ = l₂ := by
  constructor
  · intro h; have := congrArg Lit.neg h; simpa using this
  · intro h; rw [h]

abbrev Clause := Finset Lit
abbrev CNF := Finset Clause

/-- Complement-free clause (standard clause-set condition in `1310.5746v2`). -/
def Clause.NonTaut (C : Clause) : Prop := ∀ l ∈ C, l.neg ∉ C

lemma Clause.NonTaut.subset {C₁ C₂ : Clause} (hsub : C₁ ⊆ C₂) (h : C₂.NonTaut) : C₁.NonTaut :=
  fun l hl hln => h l (hsub hl) (hsub hln)

def CNF.NonTaut (F : CNF) : Prop := ∀ C ∈ F, C.NonTaut

/-- Every clause has cardinality at least `2` (no empty clause and no unit clauses). -/
def IsUnitFree (F : CNF) : Prop := ∀ C ∈ F, 2 ≤ C.card

instance decidableIsUnitFree (F : CNF) : Decidable (IsUnitFree F) := by
  unfold IsUnitFree; infer_instance

def Clause.vars (C : Clause) : Finset ℕ := C.image Lit.var
def CNF.vars (F : CNF) : Finset ℕ := F.biUnion Clause.vars

lemma CNF.vars_union (F₁ F₂ : CNF) : (F₁ ∪ F₂).vars = F₁.vars ∪ F₂.vars := by
  ext v
  simp only [CNF.vars, Finset.mem_biUnion, Finset.mem_union]
  exact ⟨fun ⟨C, hC, hv⟩ => hC.elim (fun h1 => Or.inl ⟨C, h1, hv⟩) (fun h2 => Or.inr ⟨C, h2, hv⟩),
         fun h => h.elim (fun ⟨C, h1, hv⟩ => ⟨C, Or.inl h1, hv⟩) (fun ⟨C, h2, hv⟩ => ⟨C, Or.inr h2, hv⟩)⟩

/-- Satisfaction of a clause and CNF under a total assignment `α : ℕ → Bool`. -/
def Clause.Sat (α : ℕ → Bool) (C : Clause) : Prop := ∃ l ∈ C, α l.var = l.pol
def CNF.Sat (α : ℕ → Bool) (F : CNF) : Prop := ∀ C ∈ F, C.Sat α
def Satisfiable (F : CNF) : Prop := ∃ α : ℕ → Bool, F.Sat α
def USAT (F : CNF) : Prop := ¬ Satisfiable F

lemma CNF.sat_congr_vars {F : CNF} {α β : ℕ → Bool}
    (h : ∀ v ∈ F.vars, α v = β v) : F.Sat α ↔ F.Sat β := by
  have hc : ∀ C ∈ F, C.Sat α ↔ C.Sat β := by
    intro C hC
    constructor <;> rintro ⟨l, hlC, hl⟩ <;> refine ⟨l, hlC, ?_⟩
    · rw [← h l.var (Finset.mem_biUnion.mpr ⟨C, hC, Finset.mem_image_of_mem _ hlC⟩)]; exact hl
    · rw [h l.var (Finset.mem_biUnion.mpr ⟨C, hC, Finset.mem_image_of_mem _ hlC⟩)]; exact hl
  exact forall₂_congr hc

/-- Partial assignment `ρ : ℕ → Option Bool`. -/
def singlePart (v : ℕ) (b : Bool) : ℕ → Option Bool :=
  fun x => if x = v then some b else none

def emptyPart : ℕ → Option Bool := fun _ => none

def Clause.isSatBy (ρ : ℕ → Option Bool) (C : Clause) : Prop :=
  ∃ l ∈ C, ρ l.var = some l.pol

instance decidableClauseIsSatBy (ρ : ℕ → Option Bool) (C : Clause) : Decidable (C.isSatBy ρ) := by
  unfold Clause.isSatBy; infer_instance

def Clause.restrict (ρ : ℕ → Option Bool) (C : Clause) : Clause :=
  C.filter (fun l => ρ l.var ≠ some (!l.pol))

def CNF.restrict (ρ : ℕ → Option Bool) (F : CNF) : CNF :=
  (F.filter (fun C => ¬ C.isSatBy ρ)).image (Clause.restrict ρ)

lemma clause_restrict_subset (ρ : ℕ → Option Bool) (C : Clause) : C.restrict ρ ⊆ C :=
  Finset.filter_subset _ _

lemma clause_restrict_emptyPart (C : Clause) : C.restrict emptyPart = C := by
  ext l; simp [Clause.restrict, emptyPart]

lemma cnf_restrict_emptyPart (F : CNF) : F.restrict emptyPart = F := by
  ext C
  simp only [CNF.restrict, Finset.mem_image, Finset.mem_filter]
  constructor
  · rintro ⟨C', ⟨hC', _⟩, rfl⟩; rwa [clause_restrict_emptyPart]
  · intro hC
    refine ⟨C, ⟨hC, ?_⟩, clause_restrict_emptyPart C⟩
    rintro ⟨l, _, h⟩; simp [emptyPart] at h

lemma cnf_restrict_union (ρ : ℕ → Option Bool) (F₁ F₂ : CNF) :
    (F₁ ∪ F₂).restrict ρ = F₁.restrict ρ ∪ F₂.restrict ρ := by
  simp [CNF.restrict, Finset.filter_union, Finset.image_union]

lemma cnf_restrict_congr {F : CNF} {ρ₁ ρ₂ : ℕ → Option Bool}
    (h : ∀ v ∈ F.vars, ρ₁ v = ρ₂ v) : F.restrict ρ₁ = F.restrict ρ₂ := by
  have hsat : ∀ C ∈ F, C.isSatBy ρ₁ ↔ C.isSatBy ρ₂ := fun C hC => by
    constructor <;> rintro ⟨l, hlC, hl⟩ <;> refine ⟨l, hlC, ?_⟩
    · rw [← h l.var (Finset.mem_biUnion.mpr ⟨C, hC, Finset.mem_image_of_mem _ hlC⟩)]; exact hl
    · rw [h l.var (Finset.mem_biUnion.mpr ⟨C, hC, Finset.mem_image_of_mem _ hlC⟩)]; exact hl
  have hres : ∀ C ∈ F, C.restrict ρ₁ = C.restrict ρ₂ := fun C hC => by
    ext l
    simp only [Clause.restrict, Finset.mem_filter]
    constructor <;> rintro ⟨hlC, hne⟩ <;> refine ⟨hlC, ?_⟩
    · rw [← h l.var (Finset.mem_biUnion.mpr ⟨C, hC, Finset.mem_image_of_mem _ hlC⟩)]; exact hne
    · rw [h l.var (Finset.mem_biUnion.mpr ⟨C, hC, Finset.mem_image_of_mem _ hlC⟩)]; exact hne
  ext D
  simp only [CNF.restrict, Finset.mem_image, Finset.mem_filter]
  constructor
  · rintro ⟨C, ⟨hCF, hns⟩, rfl⟩
    exact ⟨C, ⟨hCF, fun hs => hns ((hsat C hCF).mpr hs)⟩, (hres C hCF).symm⟩
  · rintro ⟨C, ⟨hCF, hns⟩, rfl⟩
    exact ⟨C, ⟨hCF, fun hs => hns ((hsat C hCF).mp hs)⟩, hres C hCF⟩

lemma cnf_restrict_eq_empty_of_sat {F : CNF} {ρ : ℕ → Option Bool} {α : ℕ → Bool}
    (hsat : F.Sat α) (hagree : ∀ v ∈ F.vars, ρ v = some (α v)) :
    F.restrict ρ = ∅ := by
  ext D
  simp only [CNF.restrict, Finset.mem_image, Finset.mem_filter, Finset.notMem_empty, iff_false]
  rintro ⟨C, ⟨hCF, hns⟩, _⟩
  rcases hsat C hCF with ⟨l, hlC, hl⟩
  apply hns
  refine ⟨l, hlC, ?_⟩
  rw [hagree l.var (Finset.mem_biUnion.mpr ⟨C, hCF, Finset.mem_image_of_mem _ hlC⟩), hl]

/-! ### Tree Resolution, Horton–Strahler Number (`Def. def:hthts`), `U_k`, and `W_k` -/

/-- Binary resolution tree (`main.tex` §3). -/
inductive ResTree : Type
  | leaf (C : Clause)
  | res (l : Lit) (T₁ T₂ : ResTree)

/-- Clause derived at the root of a resolution tree. -/
def ResTree.clause : ResTree → Clause
  | .leaf C => C
  | .res l T₁ T₂ => (T₁.clause.erase l) ∪ (T₂.clause.erase l.neg)

/-- Validity of a resolution tree from clause-set `F`. -/
def ResTree.Valid (F : CNF) : ResTree → Prop
  | .leaf C => C ∈ F
  | .res l T₁ T₂ => T₁.Valid F ∧ T₂.Valid F ∧ l ∈ T₁.clause ∧ l.neg ∈ T₂.clause

/-- Strict complement-free validity (unique clashing literal at every resolution step). -/
def ResTree.NonTautValid (F : CNF) : ResTree → Prop
  | .leaf C => C ∈ F ∧ C.NonTaut
  | .res l T₁ T₂ =>
      T₁.NonTautValid F ∧ T₂.NonTautValid F ∧
      l ∈ T₁.clause ∧ l.neg ∈ T₂.clause ∧
      Clause.NonTaut ((T₁.clause.erase l) ∪ (T₂.clause.erase l.neg))

lemma ResTree.nonTautValid_imp_valid {F : CNF} {T : ResTree} (h : T.NonTautValid F) :
    T.Valid F := by
  induction T with
  | leaf _ => exact h.1
  | res _ _ _ ih₁ ih₂ => exact ⟨ih₁ h.1, ih₂ h.2.1, h.2.2.1, h.2.2.2.1⟩

lemma ResTree.valid_mono {F₁ F₂ : CNF} (hsub : F₁ ⊆ F₂) {T : ResTree} (h : T.Valid F₁) :
    T.Valid F₂ := by
  induction T with
  | leaf _ => exact hsub h
  | res _ _ _ ih₁ ih₂ => exact ⟨ih₁ h.1, ih₂ h.2.1, h.2.2.1, h.2.2.2⟩

lemma ResTree.nonTautValid_mono {F₁ F₂ : CNF} (hsub : F₁ ⊆ F₂) {T : ResTree}
    (h : T.NonTautValid F₁) : T.NonTautValid F₂ := by
  induction T with
  | leaf _ => exact ⟨hsub h.1, h.2⟩
  | res _ _ _ ih₁ ih₂ => exact ⟨ih₁ h.1, ih₂ h.2.1, h.2.2.1, h.2.2.2.1, h.2.2.2.2⟩

/-- Horton–Strahler number `hts(T)` (`arXiv:1310.5746v2`, `Def. def:hthts`, `L1966–1976`). -/
def ResTree.hts : ResTree → ℕ
  | .leaf _ => 0
  | .res _ T₁ T₂ => if T₁.hts = T₂.hts then T₁.hts + 1 else max T₁.hts T₂.hts

/-- Asymmetric `k`-resolution (`arXiv:1310.5746v2`, `Def. def:whd`, `L2066–2073`):
at every resolution step, at least one parent clause has cardinality `≤ k`. -/
def ResTree.IsKRes (k : ℕ) : ResTree → Prop
  | .leaf _ => True
  | .res _ T₁ T₂ => T₁.IsKRes k ∧ T₂.IsKRes k ∧ (T₁.clause.card ≤ k ∨ T₂.clause.card ≤ k)

/-- `T` is a strict unique-clash tree-resolution refutation of `F` (`main.tex L1931`). -/
def Refutes (F : CNF) (T : ResTree) : Prop :=
  T.NonTautValid F ∧ T.clause = ∅

/-- Permissive (possibly multi-clash) tree-resolution refutation of `F`.
Every strict `Refutes F T` implies `PermissiveRefutes F T` via `ResTree.nonTautValid_imp_valid`;
stating lower bounds for `PermissiveRefutes` is strictly stronger. -/
def PermissiveRefutes (F : CNF) (T : ResTree) : Prop :=
  T.Valid F ∧ T.clause = ∅

/-- Soundness of tree resolution: every derived clause is entailed by `F`. -/
theorem ResTree.sound {F : CNF} {T : ResTree} (hval : T.Valid F) {α : ℕ → Bool}
    (hsat : F.Sat α) : T.clause.Sat α := by
  induction T with
  | leaf C => exact hsat C hval
  | res l T₁ T₂ ih₁ ih₂ =>
    rcases ih₁ hval.1 with ⟨x₁, hx₁, hα₁⟩
    rcases ih₂ hval.2.1 with ⟨x₂, hx₂, hα₂⟩
    by_cases h1 : x₁ = l
    · by_cases h2 : x₂ = l.neg
      · rw [h1] at hα₁
        rw [h2] at hα₂
        simp only [Lit.neg_var, Lit.neg_pol] at hα₂
        rw [hα₁] at hα₂
        cases hlp : l.pol <;> simp [hlp] at hα₂
      · exact ⟨x₂, Finset.mem_union_right _ (Finset.mem_erase.mpr ⟨h2, hx₂⟩), hα₂⟩
    · exact ⟨x₁, Finset.mem_union_left _ (Finset.mem_erase.mpr ⟨h1, hx₁⟩), hα₁⟩

theorem usat_of_refutation {F : CNF} {T : ResTree} (href : Refutes F T) : USAT F := by
  rintro ⟨α, hsat⟩
  have h := ResTree.sound (ResTree.nonTautValid_imp_valid href.1) hsat
  rw [href.2] at h
  rcases h with ⟨l, hl, _⟩
  exact Finset.notMem_empty l hl

/-- Every variable appearing in `T.clause` appears in `F.vars`. -/
lemma ResTree.clause_vars_subset {F : CNF} {T : ResTree} (hval : T.Valid F) :
    ∀ l ∈ T.clause, l.var ∈ F.vars := by
  induction T with
  | leaf C =>
    intro l hl
    exact Finset.mem_biUnion.mpr ⟨C, hval, Finset.mem_image_of_mem _ hl⟩
  | res x T₁ T₂ ih₁ ih₂ =>
    intro l hl
    rcases Finset.mem_union.mp hl with h1 | h2
    · exact ih₁ hval.1 l (Finset.mem_of_mem_erase h1)
    · exact ih₂ hval.2.1 l (Finset.mem_of_mem_erase h2)

/-- Exact general class `U_k` (`Def. def:hardness` + `Def. def:UC`, `main.tex L2003–2023`):
every unsatisfiable partial-assignment instantiation of `F` admits a tree-resolution refutation
of Horton–Strahler number `≤ k`. -/
def InU (k : ℕ) (F : CNF) : Prop :=
  ∀ ρ : ℕ → Option Bool, USAT (F.restrict ρ) → ∃ T : ResTree, Refutes (F.restrict ρ) T ∧ T.hts ≤ k

/-- Exact general class `W_k` (`Def. def:whd`, `main.tex L2066–2073`):
every unsatisfiable partial-assignment instantiation of `F` admits a `k`-resolution refutation. -/
def InW (k : ℕ) (F : CNF) : Prop :=
  ∀ ρ : ℕ → Option Bool, USAT (F.restrict ρ) → ∃ T : ResTree, Refutes (F.restrict ρ) T ∧ T.IsKRes k

/-- **Lemma 4 (`PROOF.md` §4.3, Tree-Resolution Restriction Preserves `NonTautValid`, `hts`, and `IsKRes`):**
Restricting any valid resolution tree `T : F ⊢ C` by a partial assignment `ρ` that does not
satisfy `C` produces a valid resolution tree `T' : (ρ * F) ⊢ C'` with `C' ⊆ ρ * C`,
`T'.hts ≤ T.hts`, `T.IsKRes k → T'.IsKRes k` for every `k`, and
`T.NonTautValid F → T'.NonTautValid (F.restrict ρ)`. -/
theorem restrict_resTree (F : CNF) (ρ : ℕ → Option Bool) (T : ResTree)
    (hval : T.Valid F) (hnsat : ¬ T.clause.isSatBy ρ) :
    ∃ T' : ResTree,
      T'.Valid (F.restrict ρ) ∧
      T'.clause ⊆ T.clause.restrict ρ ∧
      T'.hts ≤ T.hts ∧
      (∀ k, T.IsKRes k → T'.IsKRes k) ∧
      (T.NonTautValid F → T'.NonTautValid (F.restrict ρ)) := by
  induction T with
  | leaf C =>
    refine ⟨ResTree.leaf (C.restrict ρ), ?_, Finset.Subset.refl _, le_rfl, fun _ _ => trivial, ?_⟩
    · exact Finset.mem_image.mpr ⟨C, Finset.mem_filter.mpr ⟨hval, hnsat⟩, rfl⟩
    · intro hnt
      exact ⟨Finset.mem_image.mpr ⟨C, Finset.mem_filter.mpr ⟨hnt.1, hnsat⟩, rfl⟩,
        Clause.NonTaut.subset (clause_restrict_subset ρ C) hnt.2⟩
  | res l T₁ T₂ ih₁ ih₂ =>
    rcases hval with ⟨hv₁, hv₂, hl₁, hl₂⟩
    have hhts_le₁ : T₁.hts ≤ (ResTree.res l T₁ T₂).hts := by
      simp only [ResTree.hts]; split_ifs <;> omega
    have hhts_le₂ : T₂.hts ≤ (ResTree.res l T₁ T₂).hts := by
      simp only [ResTree.hts]; split_ifs <;> omega
    cases hρl : ρ l.var with
    | none =>
      have hns₁ : ¬ T₁.clause.isSatBy ρ := by
        rintro ⟨x, hx, hρx⟩
        by_cases hxl : x = l
        · subst hxl; rw [hρl] at hρx; simp at hρx
        · exact hnsat ⟨x, Finset.mem_union_left _ (Finset.mem_erase.mpr ⟨hxl, hx⟩), hρx⟩
      have hns₂ : ¬ T₂.clause.isSatBy ρ := by
        rintro ⟨x, hx, hρx⟩
        by_cases hxl : x = l.neg
        · subst hxl; simp only [Lit.neg_var] at hρx; rw [hρl] at hρx; simp at hρx
        · exact hnsat ⟨x, Finset.mem_union_right _ (Finset.mem_erase.mpr ⟨hxl, hx⟩), hρx⟩
      obtain ⟨T₁', hv₁', hsub₁, hhts₁, hk₁, hnt₁⟩ := ih₁ hv₁ hns₁
      obtain ⟨T₂', hv₂', hsub₂, hhts₂, hk₂, hnt₂⟩ := ih₂ hv₂ hns₂
      by_cases hl1' : l ∈ T₁'.clause
      · by_cases hl2' : l.neg ∈ T₂'.clause
        · have hsub_res : (ResTree.res l T₁' T₂').clause ⊆ (ResTree.res l T₁ T₂).clause.restrict ρ := by
            intro x hx
            rcases Finset.mem_union.mp hx with h1 | h2
            · rcases Finset.mem_erase.mp h1 with ⟨hne, hx₁⟩
              rcases Finset.mem_filter.mp (hsub₁ hx₁) with ⟨hxC₁, hnf⟩
              exact Finset.mem_filter.mpr
                ⟨Finset.mem_union_left _ (Finset.mem_erase.mpr ⟨hne, hxC₁⟩), hnf⟩
            · rcases Finset.mem_erase.mp h2 with ⟨hne, hx₂⟩
              rcases Finset.mem_filter.mp (hsub₂ hx₂) with ⟨hxC₂, hnf⟩
              exact Finset.mem_filter.mpr
                ⟨Finset.mem_union_right _ (Finset.mem_erase.mpr ⟨hne, hxC₂⟩), hnf⟩
          refine ⟨ResTree.res l T₁' T₂', ⟨hv₁', hv₂', hl1', hl2'⟩, hsub_res, ?_, ?_, ?_⟩
          · simp only [ResTree.hts]; split_ifs <;> omega
          · intro k hk
            refine ⟨hk₁ k hk.1, hk₂ k hk.2.1, ?_⟩
            rcases hk.2.2 with hc1 | hc2
            · left
              exact le_trans (Finset.card_le_card hsub₁)
                (le_trans (Finset.card_le_card (clause_restrict_subset ρ T₁.clause)) hc1)
            · right
              exact le_trans (Finset.card_le_card hsub₂)
                (le_trans (Finset.card_le_card (clause_restrict_subset ρ T₂.clause)) hc2)
          · intro hnt
            exact ⟨hnt₁ hnt.1, hnt₂ hnt.2.1, hl1', hl2',
              Clause.NonTaut.subset (hsub_res.trans (clause_restrict_subset ρ _)) hnt.2.2.2.2⟩
        · refine ⟨T₂', hv₂', ?_, le_trans hhts₂ hhts_le₂, fun k hk => hk₂ k hk.2.1, fun hnt => hnt₂ hnt.2.1⟩
          intro x hx
          have hne : x ≠ l.neg := fun heq => hl2' (heq ▸ hx)
          rcases Finset.mem_filter.mp (hsub₂ hx) with ⟨hxC₂, hnf⟩
          exact Finset.mem_filter.mpr
            ⟨Finset.mem_union_right _ (Finset.mem_erase.mpr ⟨hne, hxC₂⟩), hnf⟩
      · refine ⟨T₁', hv₁', ?_, le_trans hhts₁ hhts_le₁, fun k hk => hk₁ k hk.1, fun hnt => hnt₁ hnt.1⟩
        intro x hx
        have hne : x ≠ l := fun heq => hl1' (heq ▸ hx)
        rcases Finset.mem_filter.mp (hsub₁ hx) with ⟨hxC₁, hnf⟩
        exact Finset.mem_filter.mpr
          ⟨Finset.mem_union_left _ (Finset.mem_erase.mpr ⟨hne, hxC₁⟩), hnf⟩
    | some b =>
      by_cases hbp : b = l.pol
      · -- `l` is set true, so `l.neg` is set false: restrict `T₂`!
        have hns₂ : ¬ T₂.clause.isSatBy ρ := by
          rintro ⟨x, hx, hρx⟩
          by_cases hxl : x = l.neg
          · subst hxl
            simp only [Lit.neg_var, Lit.neg_pol] at hρx
            rw [hρl, hbp] at hρx
            cases hlp : l.pol <;> simp [hlp] at hρx
          · exact hnsat ⟨x, Finset.mem_union_right _ (Finset.mem_erase.mpr ⟨hxl, hx⟩), hρx⟩
        obtain ⟨T₂', hv₂', hsub₂, hhts₂, hk₂, hnt₂⟩ := ih₂ hv₂ hns₂
        refine ⟨T₂', hv₂', ?_, le_trans hhts₂ hhts_le₂, fun k hk => hk₂ k hk.2.1, fun hnt => hnt₂ hnt.2.1⟩
        intro x hx
        rcases Finset.mem_filter.mp (hsub₂ hx) with ⟨hxC₂, hnf⟩
        have hne : x ≠ l.neg := by
          rintro rfl
          simp only [Lit.neg_var, Lit.neg_pol, Bool.not_not] at hnf
          exact hnf (by rw [hρl, hbp])
        exact Finset.mem_filter.mpr
          ⟨Finset.mem_union_right _ (Finset.mem_erase.mpr ⟨hne, hxC₂⟩), hnf⟩
      · -- `l` is set false: restrict `T₁`!
        have hbn : b = !l.pol := by cases b <;> cases hlp : l.pol <;> simp_all
        have hns₁ : ¬ T₁.clause.isSatBy ρ := by
          rintro ⟨x, hx, hρx⟩
          by_cases hxl : x = l
          · subst hxl; rw [hρl] at hρx; exact hbp (Option.some.inj hρx)
          · exact hnsat ⟨x, Finset.mem_union_left _ (Finset.mem_erase.mpr ⟨hxl, hx⟩), hρx⟩
        obtain ⟨T₁', hv₁', hsub₁, hhts₁, hk₁, hnt₁⟩ := ih₁ hv₁ hns₁
        refine ⟨T₁', hv₁', ?_, le_trans hhts₁ hhts_le₁, fun k hk => hk₁ k hk.1, fun hnt => hnt₁ hnt.1⟩
        intro x hx
        rcases Finset.mem_filter.mp (hsub₁ hx) with ⟨hxC₁, hnf⟩
        have hne : x ≠ l := by
          rintro rfl
          exact hnf (by rw [hρl, hbn])
        exact Finset.mem_filter.mpr
          ⟨Finset.mem_union_left _ (Finset.mem_erase.mpr ⟨hne, hxC₁⟩), hnf⟩

/-- Specialization of Lemma 4 to strict unique-clash refutations (`C = ∅`). -/
lemma restrict_refutation {F : CNF} {T : ResTree} (href : Refutes F T) (ρ : ℕ → Option Bool) :
    ∃ T' : ResTree, Refutes (F.restrict ρ) T' ∧ T'.hts ≤ T.hts ∧ (∀ k, T.IsKRes k → T'.IsKRes k) := by
  have hnsat : ¬ T.clause.isSatBy ρ := by
    rw [href.2]; rintro ⟨l, hl, _⟩; exact Finset.notMem_empty l hl
  obtain ⟨T', _, hsub, hhts, hk, hnt'⟩ :=
    restrict_resTree F ρ T (ResTree.nonTautValid_imp_valid href.1) hnsat
  have hemp : T'.clause = ∅ := by
    rw [href.2] at hsub
    exact Finset.subset_empty.mp (hsub.trans (clause_restrict_subset ρ ∅))
  exact ⟨T', ⟨hnt' href.1, hemp⟩, hhts, hk⟩

/-- Exact equivalence for unsatisfiable `F`: `InU k F ↔ ∃ T, Refutes F T ∧ T.hts ≤ k`. -/
theorem inU_iff_usat_refutes {F : CNF} (husat : USAT F) (k : ℕ) :
    InU k F ↔ ∃ T : ResTree, Refutes F T ∧ T.hts ≤ k := by
  constructor
  · intro h
    have h0 := h emptyPart (by rwa [cnf_restrict_emptyPart])
    rwa [cnf_restrict_emptyPart] at h0
  · rintro ⟨T, href, hhts⟩ ρ _
    obtain ⟨T', href', hhts', _⟩ := restrict_refutation href ρ
    exact ⟨T', href', le_trans hhts' hhts⟩

/-- Exact equivalence for unsatisfiable `F`: `InW k F ↔ ∃ T, Refutes F T ∧ T.IsKRes k`. -/
theorem inW_iff_usat_kres {F : CNF} (husat : USAT F) (k : ℕ) :
    InW k F ↔ ∃ T : ResTree, Refutes F T ∧ T.IsKRes k := by
  constructor
  · intro h
    have h0 := h emptyPart (by rwa [cnf_restrict_emptyPart])
    rwa [cnf_restrict_emptyPart] at h0
  · rintro ⟨T, href, hk⟩ ρ _
    obtain ⟨T', href', _, hk'⟩ := restrict_refutation href ρ
    exact ⟨T', href', hk' k hk⟩

/-- Any unit-free clause-set admits NO permissive (hence NO strict) refutation of
Horton–Strahler number `≤ 1` and NO `1`-resolution refutation! -/
lemma no_hts1_of_unitFree {F : CNF} (huf : IsUnitFree F) :
    ¬ ∃ T : ResTree, PermissiveRefutes F T ∧ T.hts ≤ 1 := by
  rintro ⟨T, ⟨hval, hemp⟩, hhts⟩
  cases T with
  | leaf C =>
    have := huf C hval
    change C = ∅ at hemp
    rw [hemp] at this; simp at this
  | res l T₁ T₂ =>
    have h1sub : T₁.clause ⊆ {l} := by
      intro x hx
      rw [Finset.mem_singleton]
      by_contra hne
      have : x ∈ (ResTree.res l T₁ T₂).clause :=
        Finset.mem_union_left _ (Finset.mem_erase.mpr ⟨hne, hx⟩)
      rw [hemp] at this; exact Finset.notMem_empty x this
    have h2sub : T₂.clause ⊆ {l.neg} := by
      intro x hx
      rw [Finset.mem_singleton]
      by_contra hne
      have : x ∈ (ResTree.res l T₁ T₂).clause :=
        Finset.mem_union_right _ (Finset.mem_erase.mpr ⟨hne, hx⟩)
      rw [hemp] at this; exact Finset.notMem_empty x this
    have hcard₁ : T₁.clause.card ≤ 1 := Finset.card_le_card h1sub
    have hcard₂ : T₂.clause.card ≤ 1 := Finset.card_le_card h2sub
    have hzero : T₁.hts = 0 ∨ T₂.hts = 0 := by
      simp only [ResTree.hts] at hhts
      split_ifs at hhts <;> omega
    have hleaf_ge : ∀ U : ResTree, U.Valid F → U.hts = 0 → 2 ≤ U.clause.card := by
      intro U hUv hUh
      cases U with
      | leaf C => exact huf C hUv
      | res x U₁ U₂ =>
        simp only [ResTree.hts] at hUh
        by_cases heq : U₁.hts = U₂.hts
        · simp [heq] at hUh
        · simp [heq] at hUh; omega
    rcases hzero with hz₁ | hz₂
    · have := hleaf_ge T₁ hval.1 hz₁; omega
    · have := hleaf_ge T₂ hval.2.1 hz₂; omega

lemma unitFree_kres1_clause_ge2 {F : CNF} (huf : IsUnitFree F) {T : ResTree}
    (hval : T.Valid F) (hk : T.IsKRes 1) : 2 ≤ T.clause.card := by
  induction T with
  | leaf C => exact huf C hval
  | res _ _ _ ih₁ ih₂ =>
    have h1 := ih₁ hval.1 hk.1
    have h2 := ih₂ hval.2.1 hk.2.1
    rcases hk.2.2 with hc1 | hc2 <;> omega

lemma no_kres1_of_unitFree {F : CNF} (huf : IsUnitFree F) :
    ¬ ∃ T : ResTree, PermissiveRefutes F T ∧ T.IsKRes 1 := by
  rintro ⟨T, ⟨hval, hemp⟩, hk⟩
  have h := unitFree_kres1_clause_ge2 huf hval hk
  rw [hemp] at h; simp at h

/-! ### Variable Renaming & Shift Invariance of Tree Resolution -/

def Lit.mapVar (f : ℕ → ℕ) (l : Lit) : Lit := ⟨f l.var, l.pol⟩
def Clause.mapVar (f : ℕ → ℕ) (C : Clause) : Clause := C.image (Lit.mapVar f)
def CNF.mapVar (f : ℕ → ℕ) (F : CNF) : CNF := F.image (Clause.mapVar f)

def ResTree.mapVar (f : ℕ → ℕ) : ResTree → ResTree
  | .leaf C => .leaf (C.mapVar f)
  | .res l T₁ T₂ => .res (l.mapVar f) (T₁.mapVar f) (T₂.mapVar f)

@[simp] lemma Lit.mapVar_neg (f : ℕ → ℕ) (l : Lit) : l.neg.mapVar f = (l.mapVar f).neg := rfl

lemma ResTree.mapVar_hts (f : ℕ → ℕ) (T : ResTree) : (T.mapVar f).hts = T.hts := by
  induction T with
  | leaf _ => rfl
  | res _ _ _ ih₁ ih₂ => simp [ResTree.mapVar, ResTree.hts, ih₁, ih₂]

lemma Clause.mapVar_comp (g f : ℕ → ℕ) (C : Clause) :
    (C.mapVar f).mapVar g = C.mapVar (g ∘ f) := by
  ext l
  simp only [Clause.mapVar, Finset.mem_image, Lit.mapVar, Function.comp_apply]
  constructor
  · rintro ⟨_, ⟨x, hx, rfl⟩, rfl⟩; exact ⟨x, hx, rfl⟩
  · rintro ⟨x, hx, rfl⟩; exact ⟨⟨f x.var, x.pol⟩, ⟨x, hx, rfl⟩, rfl⟩

lemma Clause.mapVar_id (C : Clause) : C.mapVar id = C := by
  ext l; simp [Clause.mapVar, Lit.mapVar]

lemma Clause.mapVar_erase_of_injOn {f : ℕ → ℕ} {C : Clause} {l : Lit}
    (hinj : ∀ x ∈ C, ∀ y ∈ C, f x.var = f y.var → x.var = y.var) (hl : l ∈ C) :
    Clause.mapVar f (C.erase l) = (C.mapVar f).erase (l.mapVar f) := by
  ext y
  simp only [Clause.mapVar, Finset.mem_image, Finset.mem_erase]
  constructor
  · rintro ⟨x, ⟨hxl, hxC⟩, rfl⟩
    refine ⟨?_, ⟨x, hxC, rfl⟩⟩
    intro heq
    have hv := congrArg Lit.var heq
    have hp := congrArg Lit.pol heq
    dsimp [Lit.mapVar] at hv hp
    have hv' := hinj x hxC l hl hv
    exact hxl (by cases x; cases l; dsimp at hv' hp; subst hv'; subst hp; rfl)
  · rintro ⟨hne, ⟨x, hxC, rfl⟩⟩
    exact ⟨x, ⟨fun heq => hne (by rw [heq]), hxC⟩, rfl⟩

/-- Unshifting a permissive valid refutation of `F₀.mapVar (· + s)` back to `F₀` with identical `hts`. -/
theorem refutation_unshift (F₀ : CNF) (s : ℕ) (T : ResTree)
    (href : PermissiveRefutes (F₀.mapVar (· + s)) T) :
    ∃ T₀ : ResTree, PermissiveRefutes F₀ T₀ ∧ T₀.hts = T.hts := by
  have hall_ge : ∀ U : ResTree, U.Valid (F₀.mapVar (· + s)) →
      ∀ l ∈ U.clause, s ≤ l.var := by
    intro U hU l hl
    have hv := ResTree.clause_vars_subset hU l hl
    rcases Finset.mem_biUnion.mp hv with ⟨C, hCF, hvC⟩
    rcases Finset.mem_image.mp hCF with ⟨C₀, _, rfl⟩
    rcases Finset.mem_image.mp hvC with ⟨x, hxC, hxv⟩
    rcases Finset.mem_image.mp hxC with ⟨x₀, _, rfl⟩
    dsimp [Lit.mapVar] at hxv
    omega
  have hmain : ∀ U : ResTree, U.Valid (F₀.mapVar (· + s)) →
      (U.mapVar (· - s)).Valid F₀ ∧ (U.mapVar (· - s)).clause = U.clause.mapVar (· - s) := by
    intro U
    induction U with
    | leaf C =>
      intro hC
      rcases Finset.mem_image.mp hC with ⟨C₀, hC₀F, rfl⟩
      have hback : (C₀.mapVar (· + s)).mapVar (· - s) = C₀ := by
        rw [Clause.mapVar_comp]
        have hid : ((· - s) ∘ (· + s)) = id := by funext x; dsimp; omega
        rw [hid, Clause.mapVar_id]
      exact ⟨by simp [ResTree.mapVar, ResTree.Valid, hback, hC₀F], rfl⟩
    | res l U₁ U₂ ih₁ ih₂ =>
      intro hU
      obtain ⟨hv₁, hcl₁⟩ := ih₁ hU.1
      obtain ⟨hv₂, hcl₂⟩ := ih₂ hU.2.1
      have hinj₁ : ∀ x ∈ U₁.clause, ∀ y ∈ U₁.clause, x.var - s = y.var - s → x.var = y.var := by
        intro x hx y hy hsub
        have := hall_ge U₁ hU.1 x hx
        have := hall_ge U₁ hU.1 y hy
        omega
      have hinj₂ : ∀ x ∈ U₂.clause, ∀ y ∈ U₂.clause, x.var - s = y.var - s → x.var = y.var := by
        intro x hx y hy hsub
        have := hall_ge U₂ hU.2.1 x hx
        have := hall_ge U₂ hU.2.1 y hy
        omega
      have hl1' : l.mapVar (· - s) ∈ (U₁.mapVar (· - s)).clause := by
        rw [hcl₁]; exact Finset.mem_image_of_mem _ hU.2.2.1
      have hl2' : (l.mapVar (· - s)).neg ∈ (U₂.mapVar (· - s)).clause := by
        rw [hcl₂, ← Lit.mapVar_neg]; exact Finset.mem_image_of_mem _ hU.2.2.2
      refine ⟨⟨hv₁, hv₂, hl1', hl2'⟩, ?_⟩
      change ((U₁.mapVar (· - s)).clause.erase (l.mapVar (· - s))) ∪
             ((U₂.mapVar (· - s)).clause.erase (l.mapVar (· - s)).neg) =
             Clause.mapVar (· - s) ((U₁.clause.erase l) ∪ (U₂.clause.erase l.neg))
      rw [hcl₁, hcl₂, ← Lit.mapVar_neg,
        ← Clause.mapVar_erase_of_injOn hinj₁ hU.2.2.1,
        ← Clause.mapVar_erase_of_injOn hinj₂ hU.2.2.2]
      simp [Clause.mapVar, Finset.image_union]
  obtain ⟨hv₀, hcl₀⟩ := hmain T href.1
  refine ⟨T.mapVar (· - s), ⟨hv₀, ?_⟩, ResTree.mapVar_hts (· - s) T⟩
  rw [hcl₀, href.2]; simp [Clause.mapVar]

end CNFAndResolution

/-! ## Section 2: Recursive Family `buildG_aux` / `F_family d` & `Example exp:diffw2u2` -/

section RecursiveFamily

/-- Size of internal variable pool of `buildG_aux m`: `3 * 2 ^ (m + 1) - 1`. -/
def poolSize (m : ℕ) : ℕ := 3 * 2 ^ (m + 1) - 1

lemma poolSize_zero : poolSize 0 = 5 := rfl

lemma poolSize_succ (m : ℕ) : poolSize (m + 1) = 1 + poolSize m + poolSize m := by
  unfold poolSize
  have h1 : 1 ≤ 2 ^ (m + 1) := Nat.one_le_two_pow
  have hpow : 2 ^ (m + 1 + 1) = 2 * 2 ^ (m + 1) := by rw [pow_succ]; ring
  omega

/-- Recursive gadget `G_{m+1}(t, E)` allocated in internal variable pool `[base, base + poolSize m)`
(`PROOF.md` §2, `verify.py L23–44`). -/
def buildG_aux : ℕ → Lit → Finset Lit → ℕ → CNF
  | 0, t, E, base =>
      let y := posLit base
      let z := posLit (base + 1)
      let a := posLit (base + 2)
      let b := posLit (base + 3)
      let c := posLit (base + 4)
      { {y, z, a} ∪ E, {a.neg, y}, {y.neg, t, b}, {b.neg, y.neg}, {z.neg, t, c}, {c.neg, z.neg} }
  | m + 1, t, E, base =>
      let y := posLit base
      buildG_aux m y (insert t E) (base + 1) ∪
      buildG_aux m y.neg {t} (base + 1 + poolSize m)

/-- Recursive unsatisfiable family `F_{m+1} = G_{m+1}(+1, ∅) ∪ G_{m+1}(-1, ∅)`. -/
def buildF_aux (m : ℕ) : CNF :=
  buildG_aux m (posLit 1) ∅ 2 ∪ buildG_aux m (negLit 1) ∅ (2 + poolSize m)

/-- Public 1-indexed family `F_d` (`d ≥ 1`). -/
def F_family (d : ℕ) : CNF := buildF_aux (d - 1)

/-- Verbatim `Example exp:diffw2u2` from `arXiv:1310.5746v2` (`main.tex` L2088–2090). -/
def exp_diffw2u2 : CNF :=
  { {posLit 2, posLit 3, posLit 4}, {negLit 4, posLit 2},
    {negLit 2, posLit 1, posLit 5}, {negLit 5, negLit 2},
    {negLit 3, posLit 1, posLit 6}, {negLit 6, negLit 3},
    {posLit 7, posLit 8, posLit 9}, {negLit 9, posLit 7},
    {negLit 7, negLit 1, posLit 10}, {negLit 10, negLit 7},
    {negLit 8, negLit 1, posLit 11}, {negLit 11, negLit 8} }

/-- Exact clause-for-clause match between `F_family 1` and `Example exp:diffw2u2`. -/
theorem F_1_eq_exp_diffw2u2 : F_family 1 = exp_diffw2u2 := by decide

/-! ### Structural Invariants: Variable Support, Disjointness, Shift Commutation, Counts -/

lemma buildG_vars_subset (m : ℕ) :
    ∀ t E base v, v ∈ (buildG_aux m t E base).vars →
      v = t.var ∨ v ∈ E.image Lit.var ∨ (base ≤ v ∧ v < base + poolSize m) := by
  induction m with
  | zero =>
    intro t E base v hv
    rcases Finset.mem_biUnion.mp hv with ⟨C, hCF, hvC⟩
    rcases Finset.mem_image.mp hvC with ⟨l, hlC, rfl⟩
    simp only [buildG_aux, Finset.mem_insert, Finset.mem_singleton] at hCF
    rcases hCF with rfl | rfl | rfl | rfl | rfl | rfl
    · rcases Finset.mem_union.mp hlC with h1 | hE
      · simp only [Finset.mem_insert, Finset.mem_singleton] at h1
        rcases h1 with rfl | rfl | rfl <;>
          exact Or.inr (Or.inr ⟨by simp [posLit], by simp [posLit, poolSize]⟩)
      · exact Or.inr (Or.inl (Finset.mem_image_of_mem _ hE))
    · simp only [Finset.mem_insert, Finset.mem_singleton] at hlC
      rcases hlC with rfl | rfl <;>
        exact Or.inr (Or.inr ⟨by simp [posLit], by simp [posLit, poolSize]⟩)
    · simp only [Finset.mem_insert, Finset.mem_singleton] at hlC
      rcases hlC with rfl | rfl | rfl
      · exact Or.inr (Or.inr ⟨by simp [posLit], by simp [posLit, poolSize]⟩)
      · exact Or.inl rfl
      · exact Or.inr (Or.inr ⟨by simp [posLit], by simp [posLit, poolSize]⟩)
    · simp only [Finset.mem_insert, Finset.mem_singleton] at hlC
      rcases hlC with rfl | rfl <;>
        exact Or.inr (Or.inr ⟨by simp [posLit], by simp [posLit, poolSize]⟩)
    · simp only [Finset.mem_insert, Finset.mem_singleton] at hlC
      rcases hlC with rfl | rfl | rfl
      · exact Or.inr (Or.inr ⟨by simp [posLit], by simp [posLit, poolSize]⟩)
      · exact Or.inl rfl
      · exact Or.inr (Or.inr ⟨by simp [posLit], by simp [posLit, poolSize]⟩)
    · simp only [Finset.mem_insert, Finset.mem_singleton] at hlC
      rcases hlC with rfl | rfl <;>
        exact Or.inr (Or.inr ⟨by simp [posLit], by simp [posLit, poolSize]⟩)
  | succ m ih =>
    intro t E base v hv
    simp only [buildG_aux, CNF.vars_union, Finset.mem_union] at hv
    have hp := poolSize_succ m
    rcases hv with hL | hR
    · rcases ih (posLit base) (insert t E) (base + 1) v hL with h1 | h2 | h3
      · exact Or.inr (Or.inr ⟨by dsimp [posLit] at h1; omega, by dsimp [posLit] at h1; omega⟩)
      · rcases Finset.mem_image.mp h2 with ⟨l, hl, rfl⟩
        rcases Finset.mem_insert.mp hl with rfl | hlE
        · exact Or.inl rfl
        · exact Or.inr (Or.inl (Finset.mem_image_of_mem _ hlE))
      · exact Or.inr (Or.inr ⟨by omega, by omega⟩)
    · rcases ih (posLit base).neg {t} (base + 1 + poolSize m) v hR with h1 | h2 | h3
      · exact Or.inr (Or.inr ⟨by dsimp [posLit] at h1; omega, by dsimp [posLit] at h1; omega⟩)
      · rcases Finset.mem_image.mp h2 with ⟨l, hl, rfl⟩
        rw [Finset.mem_singleton] at hl; subst hl; exact Or.inl rfl
      · exact Or.inr (Or.inr ⟨by omega, by omega⟩)

lemma buildG_pool_subset_vars (m : ℕ) :
    ∀ t E base v, base ≤ v → v < base + poolSize m → v ∈ (buildG_aux m t E base).vars := by
  induction m with
  | zero =>
    intro t E base v hlo hhi
    simp only [poolSize] at hhi
    have hv : v = base ∨ v = base + 1 ∨ v = base + 2 ∨ v = base + 3 ∨ v = base + 4 := by omega
    rcases hv with rfl | rfl | rfl | rfl | rfl
    · exact Finset.mem_biUnion.mpr ⟨{(posLit (v + 2)).neg, posLit v},
        by simp [buildG_aux], Finset.mem_image.mpr ⟨posLit v, by simp, rfl⟩⟩
    · exact Finset.mem_biUnion.mpr ⟨{(posLit (base + 4)).neg, (posLit (base + 1)).neg},
        by simp [buildG_aux], Finset.mem_image.mpr ⟨(posLit (base + 1)).neg, by simp, rfl⟩⟩
    · exact Finset.mem_biUnion.mpr ⟨{(posLit (base + 2)).neg, posLit base},
        by simp [buildG_aux], Finset.mem_image.mpr ⟨(posLit (base + 2)).neg, by simp, rfl⟩⟩
    · exact Finset.mem_biUnion.mpr ⟨{(posLit (base + 3)).neg, (posLit base).neg},
        by simp [buildG_aux], Finset.mem_image.mpr ⟨(posLit (base + 3)).neg, by simp, rfl⟩⟩
    · exact Finset.mem_biUnion.mpr ⟨{(posLit (base + 4)).neg, (posLit (base + 1)).neg},
        by simp [buildG_aux], Finset.mem_image.mpr ⟨(posLit (base + 4)).neg, by simp, rfl⟩⟩
  | succ m ih =>
    intro t E base v hlo hhi
    have hp := poolSize_succ m
    simp only [buildG_aux, CNF.vars_union, Finset.mem_union]
    by_cases hbase : v = base
    · subst hbase
      left
      have ht_in : ∀ k t' E' b', t'.var ∈ (buildG_aux k t' E' b').vars := by
        intro k
        induction k with
        | zero =>
          intro t' E' b'
          exact Finset.mem_biUnion.mpr ⟨{(posLit b').neg, t', posLit (b' + 3)},
            by simp [buildG_aux], Finset.mem_image.mpr ⟨t', by simp, rfl⟩⟩
        | succ k _ =>
          intro t' E' b'
          simp only [buildG_aux, CNF.vars_union, Finset.mem_union]
          right
          have hE_in : ∀ k' t'' E'' b'' e, e ∈ E'' → e.var ∈ (buildG_aux k' t'' E'' b'').vars := by
            intro k'
            induction k' with
            | zero =>
              intro t'' E'' b'' e he
              exact Finset.mem_biUnion.mpr ⟨{posLit b'', posLit (b'' + 1), posLit (b'' + 2)} ∪ E'',
                by simp [buildG_aux], Finset.mem_image.mpr ⟨e, Finset.mem_union_right _ he, rfl⟩⟩
            | succ k' ihk' =>
              intro t'' E'' b'' e he
              simp only [buildG_aux, CNF.vars_union, Finset.mem_union]
              left
              exact ihk' _ _ _ e (Finset.mem_insert_of_mem he)
          exact hE_in k _ {t'} _ t' (Finset.mem_singleton_self t')
      exact ht_in m (posLit v) (insert t E) (v + 1)
    · by_cases hL : v < base + 1 + poolSize m
      · exact Or.inl (ih (posLit base) (insert t E) (base + 1) v (by omega) hL)
      · exact Or.inr (ih (posLit base).neg {t} (base + 1 + poolSize m) v (by omega) (by omega))

lemma buildG_every_clause_has_internal (m : ℕ) :
    ∀ t E base C, C ∈ buildG_aux m t E base →
      ∃ l ∈ C, base ≤ l.var ∧ l.var < base + poolSize m := by
  induction m with
  | zero =>
    intro t E base C hC
    simp only [buildG_aux, Finset.mem_insert, Finset.mem_singleton] at hC
    rcases hC with rfl | rfl | rfl | rfl | rfl | rfl
    · exact ⟨posLit base, by simp, by simp [posLit], by simp [posLit, poolSize]⟩
    · exact ⟨posLit base, by simp, by simp [posLit], by simp [posLit, poolSize]⟩
    · exact ⟨(posLit base).neg, by simp, by simp [posLit], by simp [posLit, poolSize]⟩
    · exact ⟨(posLit base).neg, by simp, by simp [posLit], by simp [posLit, poolSize]⟩
    · exact ⟨(posLit (base + 1)).neg, by simp, by simp [posLit], by simp [posLit, poolSize]⟩
    · exact ⟨(posLit (base + 1)).neg, by simp, by simp [posLit], by simp [posLit, poolSize]⟩
  | succ m ih =>
    intro t E base C hC
    have hp := poolSize_succ m
    rcases Finset.mem_union.mp hC with hL | hR
    · obtain ⟨l, hl, h1, h2⟩ := ih (posLit base) (insert t E) (base + 1) C hL
      exact ⟨l, hl, by omega, by omega⟩
    · obtain ⟨l, hl, h1, h2⟩ := ih (posLit base).neg {t} (base + 1 + poolSize m) C hR
      exact ⟨l, hl, by omega, by omega⟩

lemma buildG_unitFree (m : ℕ) :
    ∀ t E base, t.var < base → (∀ l ∈ E, l.var < base) →
      IsUnitFree (buildG_aux m t E base) := by
  induction m with
  | zero =>
    intro t E base ht hE C hC
    simp only [buildG_aux, Finset.mem_insert, Finset.mem_singleton] at hC
    rcases hC with rfl | rfl | rfl | rfl | rfl | rfl
    · have hne : posLit base ≠ posLit (base + 1) := by
        intro h; have := congrArg Lit.var h; dsimp [posLit] at this; omega
      have hsub : ({posLit base, posLit (base + 1)} : Clause) ⊆
          {posLit base, posLit (base + 1), posLit (base + 2)} ∪ E := by
        intro x hx; simp only [Finset.mem_insert, Finset.mem_singleton] at hx
        rcases hx with rfl | rfl <;> simp
      calc 2 = ({posLit base, posLit (base + 1)} : Clause).card := (Finset.card_pair hne).symm
        _ ≤ _ := Finset.card_le_card hsub
    · rw [Finset.card_pair (by intro h; have := congrArg Lit.var h; dsimp [posLit] at this; omega)]
    · have hne : (posLit base).neg ≠ posLit (base + 3) := by
        intro h; have := congrArg Lit.var h; dsimp [posLit] at this; omega
      have hsub : ({(posLit base).neg, posLit (base + 3)} : Clause) ⊆
          {(posLit base).neg, t, posLit (base + 3)} := by
        intro x hx; simp only [Finset.mem_insert, Finset.mem_singleton] at hx
        rcases hx with rfl | rfl <;> simp
      calc 2 = ({(posLit base).neg, posLit (base + 3)} : Clause).card := (Finset.card_pair hne).symm
        _ ≤ _ := Finset.card_le_card hsub
    · rw [Finset.card_pair (by intro h; have := congrArg Lit.var h; dsimp [posLit] at this; omega)]
    · have hne : (posLit (base + 1)).neg ≠ posLit (base + 4) := by
        intro h; have := congrArg Lit.var h; dsimp [posLit] at this; omega
      have hsub : ({(posLit (base + 1)).neg, posLit (base + 4)} : Clause) ⊆
          {(posLit (base + 1)).neg, t, posLit (base + 4)} := by
        intro x hx; simp only [Finset.mem_insert, Finset.mem_singleton] at hx
        rcases hx with rfl | rfl <;> simp
      calc 2 = ({(posLit (base + 1)).neg, posLit (base + 4)} : Clause).card := (Finset.card_pair hne).symm
        _ ≤ _ := Finset.card_le_card hsub
    · rw [Finset.card_pair (by intro h; have := congrArg Lit.var h; dsimp [posLit] at this; omega)]
  | succ m ih =>
    intro t E base ht hE C hC
    rcases Finset.mem_union.mp hC with hL | hR
    · exact ih (posLit base) (insert t E) (base + 1) (by dsimp [posLit]; omega)
        (fun l hl => by
          rcases Finset.mem_insert.mp hl with rfl | hlE
          · omega
          · have := hE l hlE; omega) C hL
    · exact ih (posLit base).neg {t} (base + 1 + poolSize m) (by dsimp [posLit]; omega)
        (fun l hl => by rw [Finset.mem_singleton] at hl; subst hl; omega) C hR

lemma buildG_nonTaut (m : ℕ) :
    ∀ t E base, t.var < base → (∀ l ∈ E, l.var < base) →
      Clause.NonTaut E → (∀ l ∈ E, l.var ≠ t.var) →
      (buildG_aux m t E base).NonTaut := by
  induction m with
  | zero =>
    intro t E base ht hE hEnt hEt C hC l hl hln
    simp only [buildG_aux, Finset.mem_insert, Finset.mem_singleton] at hC
    rcases hC with rfl | rfl | rfl | rfl | rfl | rfl
    · rcases Finset.mem_union.mp hl with h1 | h1 <;>
      rcases Finset.mem_union.mp hln with h2 | h2
      · simp only [Finset.mem_insert, Finset.mem_singleton] at h1 h2
        rcases h1 with rfl | rfl | rfl <;> rcases h2 with h2 | h2 | h2 <;>
          (have hv := congrArg Lit.var h2; have hp := congrArg Lit.pol h2;
           dsimp [posLit, Lit.neg] at hv hp; first | omega | cases hp)
      · simp only [Finset.mem_insert, Finset.mem_singleton] at h1
        have := hE l.neg h2
        rcases h1 with rfl | rfl | rfl <;> (dsimp [posLit, Lit.neg] at this; omega)
      · simp only [Finset.mem_insert, Finset.mem_singleton] at h2
        have := hE l h1
        rcases h2 with h2 | h2 | h2 <;>
          (have hv := congrArg Lit.var h2; dsimp [posLit, Lit.neg] at hv; omega)
      · exact hEnt l h1 h2
    · simp only [Finset.mem_insert, Finset.mem_singleton] at hl hln
      rcases hl with rfl | rfl <;> rcases hln with h2 | h2 <;>
        (have hv := congrArg Lit.var h2; have hp := congrArg Lit.pol h2;
         dsimp [posLit, Lit.neg] at hv hp; first | omega | cases hp)
    · simp only [Finset.mem_insert, Finset.mem_singleton] at hl hln
      rcases hl with rfl | rfl | rfl <;> rcases hln with h2 | h2 | h2 <;>
        (have hv := congrArg Lit.var h2; have hp := congrArg Lit.pol h2;
         dsimp [posLit, Lit.neg] at hv hp;
         first | omega | cases hp | (cases hlp : l.pol <;> simp [hlp] at hp))
    · simp only [Finset.mem_insert, Finset.mem_singleton] at hl hln
      rcases hl with rfl | rfl <;> rcases hln with h2 | h2 <;>
        (have hv := congrArg Lit.var h2; have hp := congrArg Lit.pol h2;
         dsimp [posLit, Lit.neg] at hv hp; first | omega | cases hp)
    · simp only [Finset.mem_insert, Finset.mem_singleton] at hl hln
      rcases hl with rfl | rfl | rfl <;> rcases hln with h2 | h2 | h2 <;>
        (have hv := congrArg Lit.var h2; have hp := congrArg Lit.pol h2;
         dsimp [posLit, Lit.neg] at hv hp;
         first | omega | cases hp | (cases hlp : l.pol <;> simp [hlp] at hp))
    · simp only [Finset.mem_insert, Finset.mem_singleton] at hl hln
      rcases hl with rfl | rfl <;> rcases hln with h2 | h2 <;>
        (have hv := congrArg Lit.var h2; have hp := congrArg Lit.pol h2;
         dsimp [posLit, Lit.neg] at hv hp; first | omega | cases hp)
  | succ m ih =>
    intro t E base ht hE hEnt hEt C hC
    rcases Finset.mem_union.mp hC with hL | hR
    · refine ih (posLit base) (insert t E) (base + 1) (by dsimp [posLit]; omega)
        (fun l hl => by rcases Finset.mem_insert.mp hl with rfl | hlE; omega; have := hE l hlE; omega)
        ?_ ?_ C hL
      · intro x hx hxn
        rcases Finset.mem_insert.mp hx with rfl | hxE <;>
        rcases Finset.mem_insert.mp hxn with h2 | h2
        · exact Lit.neg_ne_self x h2
        · exact hEt x.neg h2 rfl
        · exact hEt x hxE (by have := congrArg Lit.var h2; simpa using this)
        · exact hEnt x hxE h2
      · intro l hl
        rcases Finset.mem_insert.mp hl with rfl | hlE
        · dsimp [posLit]; omega
        · have := hE l hlE; dsimp [posLit]; omega
    · refine ih (posLit base).neg {t} (base + 1 + poolSize m) (by dsimp [posLit]; omega)
        (fun l hl => by rw [Finset.mem_singleton] at hl; subst hl; omega)
        (fun x hx hxn => by
          rw [Finset.mem_singleton] at hx hxn; subst hx; exact Lit.neg_ne_self x hxn)
        (fun l hl => by rw [Finset.mem_singleton] at hl; subst hl; dsimp [posLit]; omega) C hR

lemma buildG_card (m : ℕ) :
    ∀ t E base, t.var < base → (∀ l ∈ E, l.var < base) →
      (buildG_aux m t E base).card = 3 * 2 ^ (m + 1) := by
  induction m with
  | zero =>
    intro t E base ht hE
    -- The 6 base clauses are pairwise distinct because each has a distinct internal-var signature!
    unfold buildG_aux
    have hdisj : ∀ (c₁ c₂ : Clause), (∃ l ∈ c₁, l ∉ c₂) → c₁ ≠ c₂ := by
      rintro c₁ c₂ ⟨l, h1, h2⟩ heq; exact h2 (heq ▸ h1)
    have hlt_ne : ∀ k (l : Lit), base ≤ k → l.var < base → posLit k ≠ l ∧ (posLit k).neg ≠ l := by
      intro k l hk hl; constructor <;> intro h <;> have := congrArg Lit.var h <;>
        dsimp [posLit, Lit.neg] at this <;> omega
    have h12 : {posLit base, posLit (base + 1), posLit (base + 2)} ∪ E ≠
        {(posLit (base + 2)).neg, posLit base} :=
      hdisj _ _ ⟨posLit (base + 1), by simp, by
        simp only [Finset.mem_insert, Finset.mem_singleton, not_or]
        constructor <;> intro h <;> have := congrArg Lit.var h <;> dsimp [posLit, Lit.neg] at this <;> omega⟩
    have h13 : {posLit base, posLit (base + 1), posLit (base + 2)} ∪ E ≠
        {(posLit base).neg, t, posLit (base + 3)} :=
      hdisj _ _ ⟨posLit (base + 1), by simp, by
        simp only [Finset.mem_insert, Finset.mem_singleton, not_or]
        refine ⟨?_, (hlt_ne (base + 1) t (by omega) ht).1, ?_⟩ <;>
          intro h <;> have := congrArg Lit.var h <;> dsimp [posLit, Lit.neg] at this <;> omega⟩
    have h14 : {posLit base, posLit (base + 1), posLit (base + 2)} ∪ E ≠
        {(posLit (base + 3)).neg, (posLit base).neg} :=
      hdisj _ _ ⟨posLit (base + 1), by simp, by
        simp only [Finset.mem_insert, Finset.mem_singleton, not_or]
        constructor <;> intro h <;> have := congrArg Lit.var h <;> dsimp [posLit, Lit.neg] at this <;> omega⟩
    have h15 : {posLit base, posLit (base + 1), posLit (base + 2)} ∪ E ≠
        {(posLit (base + 1)).neg, t, posLit (base + 4)} :=
      hdisj _ _ ⟨posLit (base + 2), by simp, by
        simp only [Finset.mem_insert, Finset.mem_singleton, not_or]
        refine ⟨?_, (hlt_ne (base + 2) t (by omega) ht).1, ?_⟩ <;>
          intro h <;> have := congrArg Lit.var h <;> dsimp [posLit, Lit.neg] at this <;> omega⟩
    have h16 : {posLit base, posLit (base + 1), posLit (base + 2)} ∪ E ≠
        {(posLit (base + 4)).neg, (posLit (base + 1)).neg} :=
      hdisj _ _ ⟨posLit (base + 2), by simp, by
        simp only [Finset.mem_insert, Finset.mem_singleton, not_or]
        constructor <;> intro h <;> have := congrArg Lit.var h <;> dsimp [posLit, Lit.neg] at this <;> omega⟩
    have h23 : {(posLit (base + 2)).neg, posLit base} ≠ {(posLit base).neg, t, posLit (base + 3)} :=
      hdisj _ _ ⟨(posLit (base + 2)).neg, by simp, by
        simp only [Finset.mem_insert, Finset.mem_singleton, not_or]
        refine ⟨?_, (hlt_ne (base + 2) t (by omega) ht).2, ?_⟩ <;>
          intro h <;> have := congrArg Lit.var h <;> dsimp [posLit, Lit.neg] at this <;> omega⟩
    have h24 : {(posLit (base + 2)).neg, posLit base} ≠ {(posLit (base + 3)).neg, (posLit base).neg} :=
      hdisj _ _ ⟨(posLit (base + 2)).neg, by simp, by
        simp only [Finset.mem_insert, Finset.mem_singleton, not_or]
        constructor <;> intro h <;> have := congrArg Lit.var h <;> dsimp [posLit, Lit.neg] at this <;> omega⟩
    have h25 : {(posLit (base + 2)).neg, posLit base} ≠ {(posLit (base + 1)).neg, t, posLit (base + 4)} :=
      hdisj _ _ ⟨(posLit (base + 2)).neg, by simp, by
        simp only [Finset.mem_insert, Finset.mem_singleton, not_or]
        refine ⟨?_, (hlt_ne (base + 2) t (by omega) ht).2, ?_⟩ <;>
          intro h <;> have := congrArg Lit.var h <;> dsimp [posLit, Lit.neg] at this <;> omega⟩
    have h26 : {(posLit (base + 2)).neg, posLit base} ≠ {(posLit (base + 4)).neg, (posLit (base + 1)).neg} :=
      hdisj _ _ ⟨(posLit (base + 2)).neg, by simp, by
        simp only [Finset.mem_insert, Finset.mem_singleton, not_or]
        constructor <;> intro h <;> have := congrArg Lit.var h <;> dsimp [posLit, Lit.neg] at this <;> omega⟩
    have h34 : {(posLit base).neg, t, posLit (base + 3)} ≠ {(posLit (base + 3)).neg, (posLit base).neg} :=
      hdisj _ _ ⟨posLit (base + 3), by simp, by
        simp only [Finset.mem_insert, Finset.mem_singleton, not_or]
        constructor <;> intro h <;>
          (have hv := congrArg Lit.var h; have hp := congrArg Lit.pol h;
           dsimp [posLit, Lit.neg] at hv hp; first | omega | cases hp)⟩
    have h35 : {(posLit base).neg, t, posLit (base + 3)} ≠ {(posLit (base + 1)).neg, t, posLit (base + 4)} :=
      hdisj _ _ ⟨posLit (base + 3), by simp, by
        simp only [Finset.mem_insert, Finset.mem_singleton, not_or]
        refine ⟨?_, (hlt_ne (base + 3) t (by omega) ht).1, ?_⟩ <;>
          intro h <;> have := congrArg Lit.var h <;> dsimp [posLit, Lit.neg] at this <;> omega⟩
    have h36 : {(posLit base).neg, t, posLit (base + 3)} ≠ {(posLit (base + 4)).neg, (posLit (base + 1)).neg} :=
      hdisj _ _ ⟨posLit (base + 3), by simp, by
        simp only [Finset.mem_insert, Finset.mem_singleton, not_or]
        constructor <;> intro h <;> have := congrArg Lit.var h <;> dsimp [posLit, Lit.neg] at this <;> omega⟩
    have h45 : {(posLit (base + 3)).neg, (posLit base).neg} ≠ {(posLit (base + 1)).neg, t, posLit (base + 4)} :=
      hdisj _ _ ⟨(posLit (base + 3)).neg, by simp, by
        simp only [Finset.mem_insert, Finset.mem_singleton, not_or]
        refine ⟨?_, (hlt_ne (base + 3) t (by omega) ht).2, ?_⟩ <;>
          intro h <;> have := congrArg Lit.var h <;> dsimp [posLit, Lit.neg] at this <;> omega⟩
    have h46 : {(posLit (base + 3)).neg, (posLit base).neg} ≠ {(posLit (base + 4)).neg, (posLit (base + 1)).neg} :=
      hdisj _ _ ⟨(posLit (base + 3)).neg, by simp, by
        simp only [Finset.mem_insert, Finset.mem_singleton, not_or]
        constructor <;> intro h <;> have := congrArg Lit.var h <;> dsimp [posLit, Lit.neg] at this <;> omega⟩
    have h56 : {(posLit (base + 1)).neg, t, posLit (base + 4)} ≠ {(posLit (base + 4)).neg, (posLit (base + 1)).neg} :=
      hdisj _ _ ⟨posLit (base + 4), by simp, by
        simp only [Finset.mem_insert, Finset.mem_singleton, not_or]
        constructor <;> intro h <;>
          (have hv := congrArg Lit.var h; have hp := congrArg Lit.pol h;
           dsimp [posLit, Lit.neg] at hv hp; first | omega | cases hp)⟩
    simp only [Finset.card_insert_of_notMem, Finset.mem_insert, Finset.mem_singleton, not_or,
      Finset.card_singleton, h12, h13, h14, h15, h16, h23, h24, h25, h26, h34, h35, h36, h45, h46, h56,
      not_false_eq_true, and_self]
    rfl
  | succ m ih =>
    intro t E base ht hE
    unfold buildG_aux
    have hdisj : Disjoint
        (buildG_aux m (posLit base) (insert t E) (base + 1))
        (buildG_aux m (posLit base).neg {t} (base + 1 + poolSize m)) := by
      rw [Finset.disjoint_left]
      intro C hCL hCR
      obtain ⟨l, hlC, hlo, hhi⟩ := buildG_every_clause_has_internal m _ _ _ C hCR
      have hvL : l.var ∈ (buildG_aux m (posLit base) (insert t E) (base + 1)).vars :=
        Finset.mem_biUnion.mpr ⟨C, hCL, Finset.mem_image_of_mem _ hlC⟩
      rcases buildG_vars_subset m _ _ _ l.var hvL with h1 | h2 | h3
      · dsimp [posLit] at h1; omega
      · rcases Finset.mem_image.mp h2 with ⟨x, hx, hxv⟩
        rcases Finset.mem_insert.mp hx with rfl | hxE
        · omega
        · have := hE x hxE; omega
      · omega
    rw [Finset.card_union_of_disjoint hdisj,
      ih (posLit base) (insert t E) (base + 1) (by dsimp [posLit]; omega)
        (fun l hl => by rcases Finset.mem_insert.mp hl with rfl | hlE; omega; have := hE l hlE; omega),
      ih (posLit base).neg {t} (base + 1 + poolSize m) (by dsimp [posLit]; omega)
        (fun l hl => by rw [Finset.mem_singleton] at hl; subst hl; omega)]
    rw [pow_succ]; ring

lemma buildF_nonTaut (m : ℕ) : (buildF_aux m).NonTaut := by
  intro C hC
  rcases Finset.mem_union.mp hC with h1 | h2
  · exact buildG_nonTaut m (posLit 1) ∅ 2 (by simp [posLit]) (by simp) (by simp [Clause.NonTaut]) (by simp) C h1
  · exact buildG_nonTaut m (negLit 1) ∅ (2 + poolSize m) (by dsimp [negLit]; omega) (by simp) (by simp [Clause.NonTaut]) (by simp) C h2

lemma buildF_unitFree (m : ℕ) : IsUnitFree (buildF_aux m) := by
  intro C hC
  rcases Finset.mem_union.mp hC with h1 | h2
  · exact buildG_unitFree m (posLit 1) ∅ 2 (by simp [posLit]) (by simp) C h1
  · exact buildG_unitFree m (negLit 1) ∅ (2 + poolSize m) (by dsimp [negLit]; omega) (by simp) C h2

theorem F_family_card (d : ℕ) (hd : 1 ≤ d) :
    (F_family d).card = 3 * 2 ^ (d + 1) := by
  unfold F_family buildF_aux
  set m := d - 1
  have hm : m + 1 = d := by omega
  have hdisj : Disjoint
      (buildG_aux m (posLit 1) ∅ 2)
      (buildG_aux m (negLit 1) ∅ (2 + poolSize m)) := by
    rw [Finset.disjoint_left]
    intro C hCL hCR
    obtain ⟨l, hlC, hlo, hhi⟩ := buildG_every_clause_has_internal m _ _ _ C hCR
    have hvL : l.var ∈ (buildG_aux m (posLit 1) ∅ 2).vars :=
      Finset.mem_biUnion.mpr ⟨C, hCL, Finset.mem_image_of_mem _ hlC⟩
    rcases buildG_vars_subset m _ _ _ l.var hvL with h1 | h2 | h3
    · dsimp [posLit] at h1; omega
    · simp at h2
    · omega
  rw [Finset.card_union_of_disjoint hdisj,
    buildG_card m (posLit 1) ∅ 2 (by simp [posLit]) (by simp),
    buildG_card m (negLit 1) ∅ (2 + poolSize m) (by dsimp [negLit]; omega) (by simp),
    hm, pow_succ]
  ring

theorem F_family_vars_card (d : ℕ) (hd : 1 ≤ d) :
    (F_family d).vars.card = 3 * 2 ^ (d + 1) - 1 := by
  unfold F_family buildF_aux
  set m := d - 1
  have hm : m + 1 = d := by omega
  have hvars : (buildG_aux m (posLit 1) ∅ 2 ∪ buildG_aux m (negLit 1) ∅ (2 + poolSize m)).vars =
      Finset.Ico 1 (3 * 2 ^ (d + 1)) := by
    have hpool : 2 + poolSize m + poolSize m = 3 * 2 ^ (d + 1) := by
      unfold poolSize
      have h1 : 1 ≤ 2 ^ d := Nat.one_le_two_pow
      rw [hm, pow_succ]; omega
    ext v
    simp only [CNF.vars_union, Finset.mem_union, Finset.mem_Ico]
    constructor
    · rintro (hL | hR)
      · rcases buildG_vars_subset m _ _ _ v hL with h1 | h2 | h3
        · dsimp [posLit] at h1; omega
        · simp at h2
        · omega
      · rcases buildG_vars_subset m _ _ _ v hR with h1 | h2 | h3
        · dsimp [negLit] at h1; omega
        · simp at h2
        · omega
    · rintro ⟨h1, hhi⟩
      by_cases hv1 : v = 1
      · subst hv1
        left
        have h_t : ∀ k t E b, t.var ∈ (buildG_aux k t E b).vars := by
          intro k; induction k with
          | zero =>
            intro t E b
            exact Finset.mem_biUnion.mpr ⟨{(posLit b).neg, t, posLit (b + 3)},
              by simp [buildG_aux], Finset.mem_image.mpr ⟨t, by simp, rfl⟩⟩
          | succ k _ =>
            intro t E b
            simp only [buildG_aux, CNF.vars_union, Finset.mem_union]
            right
            have hE : ∀ k' t' E' b' e, e ∈ E' → e.var ∈ (buildG_aux k' t' E' b').vars := by
              intro k'; induction k' with
              | zero =>
                intro t' E' b' e he
                exact Finset.mem_biUnion.mpr ⟨{posLit b', posLit (b' + 1), posLit (b' + 2)} ∪ E',
                  by simp [buildG_aux], Finset.mem_image.mpr ⟨e, Finset.mem_union_right _ he, rfl⟩⟩
              | succ k' ihk' =>
                intro t' E' b' e he
                simp only [buildG_aux, CNF.vars_union, Finset.mem_union]
                exact Or.inl (ihk' _ _ _ e (Finset.mem_insert_of_mem he))
            exact hE k _ {t} _ t (Finset.mem_singleton_self t)
        exact h_t m (posLit 1) ∅ 2
      · by_cases hL : v < 2 + poolSize m
        · exact Or.inl (buildG_pool_subset_vars m _ _ _ v (by omega) hL)
        · exact Or.inr (buildG_pool_subset_vars m _ _ _ v (by omega) (by omega))
  rw [hvars, Nat.card_Ico]

/-- Shift commutation: shifting all variables of `buildG_aux` by `+ s` shifts `t`, `E`, and `base`. -/
lemma buildG_mapVar_add (m : ℕ) (s : ℕ) :
    ∀ t E base, (buildG_aux m t E base).mapVar (· + s) =
      buildG_aux m (t.mapVar (· + s)) (Clause.mapVar (· + s) E) (base + s) := by
  induction m with
  | zero =>
    intro t E base
    ext C
    simp only [CNF.mapVar, buildG_aux, Finset.mem_image, Finset.mem_insert, Finset.mem_singleton]
    have hmap_pos : ∀ k, (posLit k).mapVar (· + s) = posLit (k + s) := fun _ => rfl
    have hmap_neg : ∀ k, (posLit k).neg.mapVar (· + s) = (posLit (k + s)).neg := fun _ => rfl
    have hadd : ∀ k, base + k + s = base + s + k := fun k => by omega
    constructor
    · rintro ⟨C₀, rfl | rfl | rfl | rfl | rfl | rfl, rfl⟩
      · left; simp [Clause.mapVar, Finset.image_insert, hmap_pos, hadd]
      · right; left; simp [Clause.mapVar, Finset.image_insert, Finset.image_singleton, hmap_pos, hmap_neg, hadd]
      · right; right; left; simp [Clause.mapVar, Finset.image_insert, Finset.image_singleton, hmap_pos, hmap_neg, hadd]
      · right; right; right; left; simp [Clause.mapVar, Finset.image_insert, Finset.image_singleton, hmap_neg, hadd]
      · right; right; right; right; left; simp [Clause.mapVar, Finset.image_insert, Finset.image_singleton, hmap_pos, hmap_neg, hadd]
      · right; right; right; right; right; simp [Clause.mapVar, Finset.image_insert, Finset.image_singleton, hmap_neg, hadd]
    · rintro (rfl | rfl | rfl | rfl | rfl | rfl)
      · exact ⟨_, Or.inl rfl, by simp [Clause.mapVar, Finset.image_insert, hmap_pos, hadd]⟩
      · exact ⟨_, Or.inr (Or.inl rfl), by simp [Clause.mapVar, Finset.image_insert, Finset.image_singleton, hmap_pos, hmap_neg, hadd]⟩
      · exact ⟨_, Or.inr (Or.inr (Or.inl rfl)), by simp [Clause.mapVar, Finset.image_insert, Finset.image_singleton, hmap_pos, hmap_neg, hadd]⟩
      · exact ⟨_, Or.inr (Or.inr (Or.inr (Or.inl rfl))), by simp [Clause.mapVar, Finset.image_insert, Finset.image_singleton, hmap_neg, hadd]⟩
      · exact ⟨_, Or.inr (Or.inr (Or.inr (Or.inr (Or.inl rfl)))), by simp [Clause.mapVar, Finset.image_insert, Finset.image_singleton, hmap_pos, hmap_neg, hadd]⟩
      · exact ⟨_, Or.inr (Or.inr (Or.inr (Or.inr (Or.inr rfl)))), by simp [Clause.mapVar, Finset.image_insert, Finset.image_singleton, hmap_neg, hadd]⟩
  | succ m ih =>
    intro t E base
    simp only [buildG_aux, CNF.mapVar, Finset.image_union]
    rw [← CNF.mapVar, ← CNF.mapVar, ih, ih]
    have h1 : (posLit base).mapVar (· + s) = posLit (base + s) := rfl
    have h2 : (posLit base).neg.mapVar (· + s) = (posLit (base + s)).neg := rfl
    have h3 : Clause.mapVar (· + s) (insert t E) =
        insert (t.mapVar (· + s)) (Clause.mapVar (· + s) E) := by
      simp [Clause.mapVar, Finset.image_insert]
    have h4 : Clause.mapVar (· + s) {t} = {t.mapVar (· + s)} := by simp [Clause.mapVar]
    have h5 : base + 1 + s = base + s + 1 := by omega
    have h6 : base + 1 + poolSize m + s = base + s + 1 + poolSize m := by omega
    rw [h1, h2, h3, h4, h5, h6]

lemma buildF_mapVar_add (m s : ℕ) :
    (buildF_aux m).mapVar (· + s) =
      buildG_aux m (posLit (1 + s)) ∅ (2 + s) ∪
      buildG_aux m (negLit (1 + s)) ∅ (2 + s + poolSize m) := by
  unfold buildF_aux
  simp only [CNF.mapVar, Finset.image_union]
  rw [← CNF.mapVar, ← CNF.mapVar, buildG_mapVar_add, buildG_mapVar_add]
  have h0 : Clause.mapVar (· + s) ∅ = ∅ := by simp [Clause.mapVar]
  have hp : (posLit 1).mapVar (· + s) = posLit (1 + s) := rfl
  have hn : (negLit 1).mapVar (· + s) = negLit (1 + s) := rfl
  have ha : 2 + poolSize m + s = 2 + s + poolSize m := by omega
  rw [h0, hp, hn, ha]

end RecursiveFamily

/-! ## Section 3: Lemma 1 — Explicit Tree `2`-Resolution Refutation (`F_d ∈ W_2 ∩ USAT`) -/

section UpperBoundLemma1

/-- Explicit read-once tree `2`-resolution derivation `T_d(t, E) : G_d(t, E) ⊢ insert t E`
(`PROOF.md` Lemma 1, `verify.py L74–104`). -/
def buildTreeG_aux : ℕ → Lit → Finset Lit → ℕ → ResTree
  | 0, t, E, base =>
      let y := posLit base
      let z := posLit (base + 1)
      let a := posLit (base + 2)
      let b := posLit (base + 3)
      let c := posLit (base + 4)
      let c1 : Clause := {y, z, a} ∪ E
      let s1 : Clause := {a.neg, y}
      let c2 : Clause := {y.neg, t, b}
      let s2 : Clause := {b.neg, y.neg}
      let c3 : Clause := {z.neg, t, c}
      let s3 : Clause := {c.neg, z.neg}
      let dy := ResTree.res b (.leaf c2) (.leaf s2)
      let dz := ResTree.res c (.leaf c3) (.leaf s3)
      let yz_e := ResTree.res a (.leaf c1) (.leaf s1)
      let zt_e := ResTree.res y yz_e dy
      ResTree.res z zt_e dz
  | m + 1, t, E, base =>
      let y := posLit base
      let tL := buildTreeG_aux m y (insert t E) (base + 1)
      let tR := buildTreeG_aux m y.neg {t} (base + 1 + poolSize m)
      ResTree.res y tL tR

def buildTreeF_aux (m : ℕ) : ResTree :=
  ResTree.res (posLit 1)
    (buildTreeG_aux m (posLit 1) ∅ 2)
    (buildTreeG_aux m (negLit 1) ∅ (2 + poolSize m))

/-- **Lemma 1 (`PROOF.md` §3):** `buildTreeG_aux m t E base` is a strict unique-clash (`NonTautValid`)
tree `2`-resolution derivation of `insert t E` from `buildG_aux m t E base` with exact
Horton–Strahler number `m + 2`. -/
theorem buildTreeG_spec (m : ℕ) :
    ∀ t E base, t.var < base → (∀ l ∈ E, l.var < base) →
      Clause.NonTaut E → (∀ l ∈ E, l.var ≠ t.var) →
      (buildTreeG_aux m t E base).NonTautValid (buildG_aux m t E base) ∧
      (buildTreeG_aux m t E base).clause = insert t E ∧
      (buildTreeG_aux m t E base).IsKRes 2 ∧
      (buildTreeG_aux m t E base).hts = m + 2 := by
  have hnt_insert : ∀ (x : Lit) (S : Clause),
      Clause.NonTaut S → (∀ l ∈ S, l.var ≠ x.var) → Clause.NonTaut (insert x S) := by
    intro x S hS hne l hl hln
    rcases Finset.mem_insert.mp hl with rfl | hlS <;>
    rcases Finset.mem_insert.mp hln with h2 | h2
    · exact Lit.neg_ne_self l h2
    · exact hne l.neg h2 rfl
    · exact hne l hlS (by have := congrArg Lit.var h2; simpa using this)
    · exact hS l hlS h2
  induction m with
  | zero =>
    intro t E base ht hE hEnt hEt
    let y := posLit base
    let z := posLit (base + 1)
    let a := posLit (base + 2)
    let b := posLit (base + 3)
    let c := posLit (base + 4)
    have hGnt : (buildG_aux 0 t E base).NonTaut := buildG_nonTaut 0 t E base ht hE hEnt hEt
    have hnt_tE : Clause.NonTaut (insert t E) := hnt_insert t E hEnt hEt
    have hnt_ztE : Clause.NonTaut (insert z (insert t E)) :=
      hnt_insert z (insert t E) hnt_tE fun l hl => by
        rcases Finset.mem_insert.mp hl with rfl | hlE
        · dsimp [z, posLit]; omega
        · have := hE l hlE; dsimp [z, posLit]; omega
    have hlt_ne : ∀ (k : ℕ) (l : Lit), base ≤ k → l.var < base →
        posLit k ≠ l ∧ (posLit k).neg ≠ l := by
      intro k l hk hl; constructor <;> intro h <;> have := congrArg Lit.var h <;>
        dsimp [posLit, Lit.neg] at this <;> omega
    have hdy_cl : (ResTree.res b (.leaf {y.neg, t, b}) (.leaf {b.neg, y.neg})).clause = {y.neg, t} := by
      ext l
      simp only [ResTree.clause, Finset.mem_union, Finset.mem_erase, Finset.mem_insert,
        Finset.mem_singleton]
      constructor
      · rintro (⟨hlb, rfl | rfl | rfl⟩ | ⟨hlbn, rfl | rfl⟩)
        · exact Or.inl rfl
        · exact Or.inr rfl
        · exact absurd rfl hlb
        · exact absurd rfl hlbn
        · exact Or.inl rfl
      · rintro (rfl | hlt)
        · exact Or.inl ⟨by intro h; have := congrArg Lit.var h; dsimp [y, b, posLit, Lit.neg] at this; omega, Or.inl rfl⟩
        · rw [hlt]; exact Or.inl ⟨(hlt_ne (base + 3) t (by omega) ht).1.symm, Or.inr (Or.inl rfl)⟩
    have hdz_cl : (ResTree.res c (.leaf {z.neg, t, c}) (.leaf {c.neg, z.neg})).clause = {z.neg, t} := by
      ext l
      simp only [ResTree.clause, Finset.mem_union, Finset.mem_erase, Finset.mem_insert,
        Finset.mem_singleton]
      constructor
      · rintro (⟨hlc, rfl | rfl | rfl⟩ | ⟨hlcn, rfl | rfl⟩)
        · exact Or.inl rfl
        · exact Or.inr rfl
        · exact absurd rfl hlc
        · exact absurd rfl hlcn
        · exact Or.inl rfl
      · rintro (rfl | hlt)
        · exact Or.inl ⟨by intro h; have := congrArg Lit.var h; dsimp [z, c, posLit, Lit.neg] at this; omega, Or.inl rfl⟩
        · rw [hlt]; exact Or.inl ⟨(hlt_ne (base + 4) t (by omega) ht).1.symm, Or.inr (Or.inl rfl)⟩
    have hyze_cl : (ResTree.res a (.leaf ({y, z, a} ∪ E)) (.leaf {a.neg, y})).clause = {y, z} ∪ E := by
      ext l
      simp only [ResTree.clause, Finset.mem_union, Finset.mem_erase, Finset.mem_insert,
        Finset.mem_singleton]
      constructor
      · rintro (⟨hla, (rfl | rfl | rfl) | hlE⟩ | ⟨hlan, rfl | rfl⟩)
        · exact Or.inl (Or.inl rfl)
        · exact Or.inl (Or.inr rfl)
        · exact absurd rfl hla
        · exact Or.inr hlE
        · exact absurd rfl hlan
        · exact Or.inl (Or.inl rfl)
      · rintro ((rfl | rfl) | hlE)
        · exact Or.inl ⟨by intro h; have := congrArg Lit.var h; dsimp [y, a, posLit] at this; omega, Or.inl (Or.inl rfl)⟩
        · exact Or.inl ⟨by intro h; have := congrArg Lit.var h; dsimp [z, a, posLit] at this; omega, Or.inl (Or.inr (Or.inl rfl))⟩
        · exact Or.inl ⟨(hlt_ne (base + 2) l (by omega) (hE l hlE)).1.symm, Or.inr hlE⟩
    have hzte_cl : (ResTree.res y (ResTree.res a (.leaf ({y, z, a} ∪ E)) (.leaf {a.neg, y}))
        (ResTree.res b (.leaf {y.neg, t, b}) (.leaf {b.neg, y.neg}))).clause = insert z (insert t E) := by
      ext l
      rw [ResTree.clause, hyze_cl, hdy_cl]
      simp only [Finset.mem_union, Finset.mem_erase, Finset.mem_insert, Finset.mem_singleton]
      constructor
      · rintro (⟨hly, (rfl | rfl) | hlE⟩ | ⟨hlyn, rfl | rfl⟩)
        · exact absurd rfl hly
        · exact Or.inl rfl
        · exact Or.inr (Or.inr hlE)
        · exact absurd rfl hlyn
        · exact Or.inr (Or.inl rfl)
      · rintro (rfl | hlt | hlE)
        · exact Or.inl ⟨by intro h; have := congrArg Lit.var h; dsimp [z, y, posLit] at this; omega, Or.inl (Or.inr rfl)⟩
        · rw [hlt]; exact Or.inr ⟨(hlt_ne base t le_rfl ht).2.symm, Or.inr rfl⟩
        · exact Or.inl ⟨(hlt_ne base l le_rfl (hE l hlE)).1.symm, Or.inr hlE⟩
    have hroot_cl : (buildTreeG_aux 0 t E base).clause = insert t E := by
      ext l
      unfold buildTreeG_aux; dsimp only
      rw [ResTree.clause, hzte_cl, hdz_cl]
      simp only [Finset.mem_union, Finset.mem_erase, Finset.mem_insert, Finset.mem_singleton]
      constructor
      · rintro (⟨hlz, rfl | rfl | hlE⟩ | ⟨hlzn, rfl | rfl⟩)
        · exact absurd rfl hlz
        · exact Or.inl rfl
        · exact Or.inr hlE
        · exact absurd rfl hlzn
        · exact Or.inl rfl
      · rintro (hlt | hlE)
        · rw [hlt]; exact Or.inr ⟨(hlt_ne (base + 1) t (by omega) ht).2.symm, Or.inr rfl⟩
        · exact Or.inl ⟨(hlt_ne (base + 1) l (by omega) (hE l hlE)).1.symm, Or.inr (Or.inr hlE)⟩
    have hnt_yze : Clause.NonTaut ({y, z} ∪ E) :=
      Clause.NonTaut.subset (C₂ := {y, z, a} ∪ E) (by
        intro x hx; rcases Finset.mem_union.mp hx with h1 | h2
        · simp only [Finset.mem_insert, Finset.mem_singleton] at h1
          rcases h1 with rfl | rfl <;> simp
        · exact Finset.mem_union_right _ h2) (hGnt ({y, z, a} ∪ E) (by dsimp [y, z, a]; simp [buildG_aux]))
    have hnt_dy : Clause.NonTaut {y.neg, t} :=
      Clause.NonTaut.subset (C₂ := {y.neg, t, b}) (by
        intro x hx; simp only [Finset.mem_insert, Finset.mem_singleton] at hx
        rcases hx with rfl | rfl <;> simp) (hGnt {y.neg, t, b} (by dsimp [y, b]; simp [buildG_aux]))
    have hnt_dz : Clause.NonTaut {z.neg, t} :=
      Clause.NonTaut.subset (C₂ := {z.neg, t, c}) (by
        intro x hx; simp only [Finset.mem_insert, Finset.mem_singleton] at hx
        rcases hx with rfl | rfl <;> simp) (hGnt {z.neg, t, c} (by dsimp [z, c]; simp [buildG_aux]))
    refine ⟨?_, hroot_cl, ?_, ?_⟩
    · -- Strict unique-clash validity (`NonTautValid`):
      dsimp only [buildTreeG_aux, ResTree.NonTautValid]
      refine ⟨⟨⟨⟨by simp [buildG_aux], hGnt _ (by simp [buildG_aux])⟩,
                ⟨by simp [buildG_aux], hGnt _ (by simp [buildG_aux])⟩,
                by simp [ResTree.clause], by simp [ResTree.clause],
                by change Clause.NonTaut (ResTree.res a _ _).clause; rw [hyze_cl]; exact hnt_yze⟩,
               ⟨⟨by simp [buildG_aux], hGnt _ (by simp [buildG_aux])⟩,
                ⟨by simp [buildG_aux], hGnt _ (by simp [buildG_aux])⟩,
                by simp [ResTree.clause], by simp [ResTree.clause],
                by change Clause.NonTaut (ResTree.res b _ _).clause; rw [hdy_cl]; exact hnt_dy⟩,
               by change y ∈ _; rw [hyze_cl]; simp,
               by change y.neg ∈ _; rw [hdy_cl]; simp,
               by change Clause.NonTaut (ResTree.res y _ _).clause; rw [hzte_cl]; exact hnt_ztE⟩,
              ⟨⟨by simp [buildG_aux], hGnt _ (by simp [buildG_aux])⟩,
               ⟨by simp [buildG_aux], hGnt _ (by simp [buildG_aux])⟩,
               by simp [ResTree.clause], by simp [ResTree.clause],
               by change Clause.NonTaut (ResTree.res c _ _).clause; rw [hdz_cl]; exact hnt_dz⟩,
              by change z ∈ _; rw [hzte_cl]; simp,
              by change z.neg ∈ _; rw [hdz_cl]; simp,
              by change Clause.NonTaut (buildTreeG_aux 0 t E base).clause; rw [hroot_cl]; exact hnt_tE⟩
    · -- `IsKRes 2`:
      have hcard_le2 : ∀ (x₁ x₂ : Lit), ({x₁, x₂} : Clause).card ≤ 2 := fun x₁ x₂ =>
        le_trans (Finset.card_insert_le x₁ {x₂}) (by simp)
      refine ⟨⟨⟨trivial, trivial, Or.inr (hcard_le2 a.neg y)⟩,
               ⟨trivial, trivial, Or.inr (hcard_le2 b.neg y.neg)⟩,
               Or.inr (by rw [hdy_cl]; exact hcard_le2 y.neg t)⟩,
              ⟨trivial, trivial, Or.inr (hcard_le2 c.neg z.neg)⟩,
              Or.inr (by rw [hdz_cl]; exact hcard_le2 z.neg t)⟩
    · -- `hts = 2`:
      rfl
  | succ m ih =>
    intro t E base ht hE hEnt hEt
    let y := posLit base
    have hnt_tE : Clause.NonTaut (insert t E) := hnt_insert t E hEnt hEt
    have hL := ih y (insert t E) (base + 1) (by dsimp [y, posLit]; omega)
      (fun l hl => by rcases Finset.mem_insert.mp hl with rfl | hlE; omega; have := hE l hlE; omega)
      hnt_tE
      (fun l hl => by
        rcases Finset.mem_insert.mp hl with rfl | hlE
        · dsimp [y, posLit]; omega
        · have := hE l hlE; dsimp [y, posLit]; omega)
    have hR := ih y.neg {t} (base + 1 + poolSize m) (by dsimp [y, posLit]; omega)
      (fun l hl => by rw [Finset.mem_singleton] at hl; subst hl; omega)
      (fun x hx hxn => by rw [Finset.mem_singleton] at hx hxn; subst hx; exact Lit.neg_ne_self x hxn)
      (fun l hl => by rw [Finset.mem_singleton] at hl; subst hl; dsimp [y, posLit]; omega)
    have hcl : (buildTreeG_aux (m + 1) t E base).clause = insert t E := by
      ext l
      unfold buildTreeG_aux; dsimp only
      rw [ResTree.clause, hL.2.1, hR.2.1]
      simp only [Finset.mem_union, Finset.mem_erase, Finset.mem_insert, Finset.mem_singleton]
      constructor
      · rintro (⟨hly, rfl | rfl | hlE⟩ | ⟨hlyn, rfl | rfl⟩)
        · exact absurd rfl hly
        · exact Or.inl rfl
        · exact Or.inr hlE
        · exact absurd rfl hlyn
        · exact Or.inl rfl
      · rintro (hlt | hlE)
        · rw [hlt]; exact Or.inr ⟨by intro h; have := congrArg Lit.var h; dsimp [y, posLit, Lit.neg] at this; omega, Or.inr rfl⟩
        · exact Or.inl ⟨by intro h; have := congrArg Lit.var h; have := hE l hlE; dsimp [y, posLit] at *; omega, Or.inr (Or.inr hlE)⟩
    refine ⟨?_, hcl, ?_, ?_⟩
    · dsimp only [buildTreeG_aux, ResTree.NonTautValid]
      refine ⟨ResTree.nonTautValid_mono Finset.subset_union_left hL.1,
              ResTree.nonTautValid_mono Finset.subset_union_right hR.1,
              by change y ∈ _; rw [hL.2.1]; simp,
              by change y.neg ∈ _; rw [hR.2.1]; simp,
              by change Clause.NonTaut (buildTreeG_aux (m + 1) t E base).clause; rw [hcl]; exact hnt_tE⟩
    · dsimp only [buildTreeG_aux, ResTree.IsKRes]
      refine ⟨hL.2.2.1, hR.2.2.1, Or.inr ?_⟩
      change (buildTreeG_aux m y.neg {t} (base + 1 + poolSize m)).clause.card ≤ 2
      rw [hR.2.1]
      exact le_trans (Finset.card_insert_le y.neg {t}) (by simp)
    · unfold buildTreeG_aux; dsimp only [ResTree.hts]; rw [hL.2.2.2, hR.2.2.2]; simp

theorem buildTreeF_spec (m : ℕ) :
    Refutes (buildF_aux m) (buildTreeF_aux m) ∧
    (buildTreeF_aux m).IsKRes 2 ∧
    (buildTreeF_aux m).hts = m + 3 := by
  have hP := buildTreeG_spec m (posLit 1) ∅ 2 (by simp [posLit]) (by simp)
    (by simp [Clause.NonTaut]) (by simp)
  have hN := buildTreeG_spec m (negLit 1) ∅ (2 + poolSize m) (by dsimp [negLit]; omega) (by simp)
    (by simp [Clause.NonTaut]) (by simp)
  have hcl : (buildTreeF_aux m).clause = ∅ := by
    ext l
    simp only [buildTreeF_aux, ResTree.clause, hP.2.1, hN.2.1, Finset.mem_union,
      Finset.mem_erase, Finset.mem_insert, Finset.notMem_empty, or_false, iff_false]
    rintro (⟨h1, rfl⟩ | ⟨h2, rfl⟩)
    · exact h1 rfl
    · exact h2 rfl
  refine ⟨⟨?_, hcl⟩, ?_, ?_⟩
  · dsimp only [buildTreeF_aux, ResTree.NonTautValid]
    refine ⟨ResTree.nonTautValid_mono Finset.subset_union_left hP.1,
            ResTree.nonTautValid_mono Finset.subset_union_right hN.1,
            by rw [hP.2.1]; simp,
            by rw [hN.2.1]; simp [posLit, negLit, Lit.neg],
            by change Clause.NonTaut (buildTreeF_aux m).clause; rw [hcl]; intro l hl; exact absurd hl (Finset.notMem_empty l)⟩
  · refine ⟨hP.2.2.1, hN.2.2.1, Or.inl ?_⟩
    rw [hP.2.1]; simp
  · simp only [buildTreeF_aux, ResTree.hts, hP.2.2.2, hN.2.2.2, ↓reduceIte]

theorem F_family_usat (d : ℕ) : USAT (F_family d) :=
  usat_of_refutation (buildTreeF_spec (d - 1)).1

theorem F_family_inW2 (d : ℕ) : InW 2 (F_family d) :=
  (inW_iff_usat_kres (F_family_usat d) 2).mpr
    ⟨buildTreeF_aux (d - 1), (buildTreeF_spec (d - 1)).1, (buildTreeF_spec (d - 1)).2.1⟩

theorem F_family_not_inW1 (d : ℕ) : ¬ InW 1 (F_family d) := by
  rw [inW_iff_usat_kres (F_family_usat d) 1]
  rintro ⟨T, ⟨hnt, hemp⟩, hk⟩
  exact no_kres1_of_unitFree (buildF_unitFree (d - 1))
    ⟨T, ⟨ResTree.nonTautValid_imp_valid hnt, hemp⟩, hk⟩

theorem F_family_inU_d2 (d : ℕ) (hd : 1 ≤ d) : InU (d + 2) (F_family d) := by
  rw [inU_iff_usat_refutes (F_family_usat d) (d + 2)]
  refine ⟨buildTreeF_aux (d - 1), (buildTreeF_spec (d - 1)).1, ?_⟩
  rw [(buildTreeF_spec (d - 1)).2.2]; omega

end UpperBoundLemma1

/-! ## Section 4: Lemma 2 (Flexibility), Lemma 3 (Reduction), & Theorem 2 (`hts ≥ d + 2`) -/

section LowerBoundTheorem2

/-- **Lemma 2 (`PROOF.md` §4.1, Flexibility Lemma):**
For every `m`, `t`, `E`, `base` with `t.var < base` and `∀ l ∈ E, l.var < base`:
1. If `α` sets `t ↦ false` and some `e ∈ E` to `true`, then `G_{m+1}(t, E)` is satisfied by an
   extension `β` agreeing with `α` outside `[base, base + poolSize m)`.
2. If `α` sets `t ↦ true`, then for EVERY internal `v ∈ [base, base + poolSize m)` and BOTH
   `val ∈ {false, true}`, `G_{m+1}(t, E)` is satisfied by `β` agreeing with `α` outside
   `[base, base + poolSize m)` with `β v = val`. -/
theorem buildG_flexibility (m : ℕ) :
    ∀ (t : Lit) (E : Finset Lit) (base : ℕ),
      t.var < base → (∀ l ∈ E, l.var < base) →
      (∀ α : ℕ → Bool, α t.var = !t.pol → (∃ e ∈ E, α e.var = e.pol) →
        ∃ β : ℕ → Bool,
          (∀ x, ¬ (base ≤ x ∧ x < base + poolSize m) → β x = α x) ∧
          (buildG_aux m t E base).Sat β) ∧
      (∀ α : ℕ → Bool, α t.var = t.pol →
        ∀ v, base ≤ v → v < base + poolSize m → ∀ val : Bool,
        ∃ β : ℕ → Bool,
          (∀ x, ¬ (base ≤ x ∧ x < base + poolSize m) → β x = α x) ∧
          β v = val ∧
          (buildG_aux m t E base).Sat β) := by
  induction m with
  | zero =>
    intro t E base ht hE
    constructor
    · -- Base Part (1): set `y = z = a = b = c = false`!
      intro α _ ⟨e, heE, hαe⟩
      let β : ℕ → Bool := fun x =>
        if base ≤ x ∧ x < base + 5 then false else α x
      refine ⟨β, fun x hx => by dsimp [β]; rw [poolSize_zero] at hx; simp [hx], ?_⟩
      intro C hC
      simp only [buildG_aux, Finset.mem_insert, Finset.mem_singleton] at hC
      rcases hC with rfl | rfl | rfl | rfl | rfl | rfl
      · exact ⟨e, Finset.mem_union_right _ heE, by
          have := hE e heE; dsimp [β]; have hnot : ¬ (base ≤ e.var ∧ e.var < base + 5) := by omega
          simp [hnot, hαe]⟩
      · exact ⟨(posLit (base + 2)).neg, by simp, by dsimp [β, posLit, Lit.neg]; simp⟩
      · exact ⟨(posLit base).neg, by simp, by dsimp [β, posLit, Lit.neg]; simp⟩
      · exact ⟨(posLit (base + 3)).neg, by simp, by dsimp [β, posLit, Lit.neg]; simp⟩
      · exact ⟨(posLit (base + 1)).neg, by simp, by dsimp [β, posLit, Lit.neg]; simp⟩
      · exact ⟨(posLit (base + 4)).neg, by simp, by dsimp [β, posLit, Lit.neg]; simp⟩
    · -- Base Part (2): three models `(1,1,1,0,0)`, `(0,1,0,1,0)`, `(1,0,0,0,1)` cover all `(v, val)`!
      intro α hαt v hlo hhi val
      simp only [poolSize] at hhi
      -- Helper verifying any of the 3 tuples satisfies `buildG_aux 0 t E base`:
      have hcheck : ∀ (vy vz va vb vc : Bool),
          (vy = true ∨ vz = true ∨ va = true) →
          (va = false ∨ vy = true) →
          (vb = false ∨ vy = false) →
          (vc = false ∨ vz = false) →
          let β : ℕ → Bool := fun x =>
            if x = base then vy
            else if x = base + 1 then vz
            else if x = base + 2 then va
            else if x = base + 3 then vb
            else if x = base + 4 then vc
            else α x
          (∀ x, ¬ (base ≤ x ∧ x < base + 5) → β x = α x) ∧
          (buildG_aux 0 t E base).Sat β := by
        intro vy vz va vb vc h1 h2 h3 h4 β
        have hagree : ∀ x, ¬ (base ≤ x ∧ x < base + 5) → β x = α x := fun x hx => by
          dsimp [β]
          have h0 : x ≠ base := by omega
          have h1' : x ≠ base + 1 := by omega
          have h2' : x ≠ base + 2 := by omega
          have h3' : x ≠ base + 3 := by omega
          have h4' : x ≠ base + 4 := by omega
          simp [h0, h1', h2', h3', h4']
        refine ⟨hagree, fun C hC => ?_⟩
        simp only [buildG_aux, Finset.mem_insert, Finset.mem_singleton] at hC
        have hβt : β t.var = t.pol := by rw [hagree t.var (by omega)]; exact hαt
        rcases hC with rfl | rfl | rfl | rfl | rfl | rfl
        · rcases h1 with hy | hz | ha
          · exact ⟨posLit base, by simp, by dsimp [β, posLit]; simp [hy]⟩
          · exact ⟨posLit (base + 1), by simp, by dsimp [β, posLit]; simp [hz]⟩
          · exact ⟨posLit (base + 2), by simp, by dsimp [β, posLit]; simp [ha]⟩
        · rcases h2 with ha | hy
          · exact ⟨(posLit (base + 2)).neg, by simp, by dsimp [β, posLit, Lit.neg]; simp [ha]⟩
          · exact ⟨posLit base, by simp, by dsimp [β, posLit]; simp [hy]⟩
        · exact ⟨t, by simp, hβt⟩
        · rcases h3 with hb | hy
          · exact ⟨(posLit (base + 3)).neg, by simp, by dsimp [β, posLit, Lit.neg]; simp [hb]⟩
          · exact ⟨(posLit base).neg, by simp, by dsimp [β, posLit, Lit.neg]; simp [hy]⟩
        · exact ⟨t, by simp, hβt⟩
        · rcases h4 with hc | hz
          · exact ⟨(posLit (base + 4)).neg, by simp, by dsimp [β, posLit, Lit.neg]; simp [hc]⟩
          · exact ⟨(posLit (base + 1)).neg, by simp, by dsimp [β, posLit, Lit.neg]; simp [hz]⟩
      have hv : v = base ∨ v = base + 1 ∨ v = base + 2 ∨ v = base + 3 ∨ v = base + 4 := by omega
      rcases hv with rfl | rfl | rfl | rfl | rfl <;> cases val
      · have h := hcheck false true false true false (by decide) (by decide) (by decide) (by decide)
        exact ⟨_, h.1, by simp, h.2⟩
      · have h := hcheck true true true false false (by decide) (by decide) (by decide) (by decide)
        exact ⟨_, h.1, by simp, h.2⟩
      · have h := hcheck true false false false true (by decide) (by decide) (by decide) (by decide)
        exact ⟨_, h.1, by simp, h.2⟩
      · have h := hcheck true true true false false (by decide) (by decide) (by decide) (by decide)
        exact ⟨_, h.1, by simp, h.2⟩
      · have h := hcheck false true false true false (by decide) (by decide) (by decide) (by decide)
        exact ⟨_, h.1, by simp, h.2⟩
      · have h := hcheck true true true false false (by decide) (by decide) (by decide) (by decide)
        exact ⟨_, h.1, by simp, h.2⟩
      · have h := hcheck true true true false false (by decide) (by decide) (by decide) (by decide)
        exact ⟨_, h.1, by simp, h.2⟩
      · have h := hcheck false true false true false (by decide) (by decide) (by decide) (by decide)
        exact ⟨_, h.1, by simp, h.2⟩
      · have h := hcheck true true true false false (by decide) (by decide) (by decide) (by decide)
        exact ⟨_, h.1, by simp, h.2⟩
      · have h := hcheck true false false false true (by decide) (by decide) (by decide) (by decide)
        exact ⟨_, h.1, by simp, h.2⟩
  | succ m ih =>
    intro t E base ht hE
    have hp := poolSize_succ m
    have hpool_pos : 1 ≤ poolSize m := by unfold poolSize; have : 1 ≤ 2 ^ (m + 1) := Nat.one_le_two_pow; omega
    let GL := buildG_aux m (posLit base) (insert t E) (base + 1)
    let GR := buildG_aux m (posLit base).neg {t} (base + 1 + poolSize m)
    have hL_ih := ih (posLit base) (insert t E) (base + 1) (by dsimp [posLit]; omega)
      (fun l hl => by rcases Finset.mem_insert.mp hl with rfl | hlE; omega; have := hE l hlE; omega)
    have hR_ih := ih (posLit base).neg {t} (base + 1 + poolSize m) (by dsimp [posLit]; omega)
      (fun l hl => by rw [Finset.mem_singleton] at hl; subst hl; omega)
    have hGL_lt : ∀ x ∈ GL.vars, x < base + 1 + poolSize m := by
      intro x hx
      rcases buildG_vars_subset m _ _ _ x hx with h1 | h2 | h3
      · dsimp [posLit] at h1; omega
      · rcases Finset.mem_image.mp h2 with ⟨l, hl, rfl⟩
        rcases Finset.mem_insert.mp hl with rfl | hlE
        · omega
        · have := hE l hlE; omega
      · omega
    -- Helper: combining left and right solutions cleanly via threading `α₁ → β₁ → β₂`!
    have hthread : ∀ (α₁ β₁ β₂ : ℕ → Bool),
        (∀ x, ¬ (base + 1 ≤ x ∧ x < base + 1 + poolSize m) → β₁ x = α₁ x) →
        GL.Sat β₁ →
        (∀ x, ¬ (base + 1 + poolSize m ≤ x ∧ x < base + 1 + poolSize m + poolSize m) → β₂ x = β₁ x) →
        GR.Sat β₂ →
        (buildG_aux (m + 1) t E base).Sat β₂ := by
      intro α₁ β₁ β₂ _ hsatL hagrR hsatR C hC
      rcases Finset.mem_union.mp hC with hCL | hCR
      · have hGL_sat₂ : GL.Sat β₂ :=
          (CNF.sat_congr_vars fun x hx => (hagrR x (by have := hGL_lt x hx; omega)).symm).mp hsatL
        exact hGL_sat₂ C hCL
      · exact hsatR C hCR
    constructor
    · -- Step Part (1): set `y := false` (`α₁ := update α base false`)!
      intro α _ ⟨e, heE, hαe⟩
      let α₁ := Function.update α base false
      obtain ⟨β₁, hagrL, hsatL⟩ := hL_ih.1 α₁ (by dsimp [α₁, posLit]; simp)
        ⟨e, Finset.mem_insert_of_mem heE, by
          have := hE e heE; dsimp [α₁]; rw [Function.update_of_ne (by omega)]; exact hαe⟩
      obtain ⟨β₂, hagrR, _, hsatR⟩ := hR_ih.2 β₁
        (by dsimp [posLit, Lit.neg]; rw [hagrL base (by omega)]; dsimp [α₁]; simp)
        (base + 1 + poolSize m) le_rfl (by omega) true
      refine ⟨β₂, fun x hx => ?_, hthread α₁ β₁ β₂ hagrL hsatL hagrR hsatR⟩
      rw [hagrR x (by omega), hagrL x (by omega)]
      dsimp [α₁]; rw [Function.update_of_ne (by omega)]
    · -- Step Part (2): `α t.var = t.pol`, pick `y` depending on where `v` lies!
      intro α hαt v hlo hhi val
      by_cases hvb : v = base
      · -- Subcase `v = base`: set `y := val`!
        subst hvb
        let α₁ := Function.update α v val
        cases val
        · -- `val = false`: `L` uses Part (1) (since `t = true`), `R` uses Part (2) (since `y.neg = true`)!
          obtain ⟨β₁, hagrL, hsatL⟩ := hL_ih.1 α₁ (by dsimp [α₁, posLit]; simp)
            ⟨t, Finset.mem_insert_self t E, by dsimp [α₁]; rw [Function.update_of_ne (by omega)]; exact hαt⟩
          obtain ⟨β₂, hagrR, _, hsatR⟩ := hR_ih.2 β₁
            (by dsimp [posLit, Lit.neg]; rw [hagrL v (by omega)]; dsimp [α₁]; simp)
            (v + 1 + poolSize m) le_rfl (by omega) true
          refine ⟨β₂, fun x hx => ?_, ?_, hthread α₁ β₁ β₂ hagrL hsatL hagrR hsatR⟩
          · rw [hagrR x (by omega), hagrL x (by omega)]
            dsimp [α₁]; rw [Function.update_of_ne (by omega)]
          · rw [hagrR v (by omega), hagrL v (by omega)]; dsimp [α₁]; simp
        · -- `val = true`: `L` uses Part (2) (since `y = true`), `R` uses Part (1) (since `t = true`)!
          obtain ⟨β₁, hagrL, _, hsatL⟩ := hL_ih.2 α₁ (by dsimp [α₁, posLit]; simp)
            (v + 1) le_rfl (by omega) true
          obtain ⟨β₂, hagrR, hsatR⟩ := hR_ih.1 β₁
            (by dsimp [posLit, Lit.neg]; rw [hagrL v (by omega)]; dsimp [α₁]; simp)
            ⟨t, Finset.mem_singleton_self t, by
              rw [hagrL t.var (by omega)]; dsimp [α₁]; rw [Function.update_of_ne (by omega)]; exact hαt⟩
          refine ⟨β₂, fun x hx => ?_, ?_, hthread α₁ β₁ β₂ hagrL hsatL hagrR hsatR⟩
          · rw [hagrR x (by omega), hagrL x (by omega)]
            dsimp [α₁]; rw [Function.update_of_ne (by omega)]
          · rw [hagrR v (by omega), hagrL v (by omega)]; dsimp [α₁]; simp
      · by_cases hvL : v < base + 1 + poolSize m
        · -- Subcase `v ∈ L`: set `y := true`, use `L` Part (2) on `(v, val)` and `R` Part (1)!
          let α₁ := Function.update α base true
          obtain ⟨β₁, hagrL, hβ₁v, hsatL⟩ := hL_ih.2 α₁ (by dsimp [α₁, posLit]; simp)
            v (by omega) hvL val
          obtain ⟨β₂, hagrR, hsatR⟩ := hR_ih.1 β₁
            (by dsimp [posLit, Lit.neg]; rw [hagrL base (by omega)]; dsimp [α₁]; simp)
            ⟨t, Finset.mem_singleton_self t, by
              rw [hagrL t.var (by omega)]; dsimp [α₁]; rw [Function.update_of_ne (by omega)]; exact hαt⟩
          refine ⟨β₂, fun x hx => ?_, ?_, hthread α₁ β₁ β₂ hagrL hsatL hagrR hsatR⟩
          · rw [hagrR x (by omega), hagrL x (by omega)]
            dsimp [α₁]; rw [Function.update_of_ne (by omega)]
          · rw [hagrR v (by omega), hβ₁v]
        · -- Subcase `v ∈ R`: set `y := false`, use `L` Part (1) and `R` Part (2) on `(v, val)`!
          let α₁ := Function.update α base false
          obtain ⟨β₁, hagrL, hsatL⟩ := hL_ih.1 α₁ (by dsimp [α₁, posLit]; simp)
            ⟨t, Finset.mem_insert_self t E, by dsimp [α₁]; rw [Function.update_of_ne (by omega)]; exact hαt⟩
          obtain ⟨β₂, hagrR, hβ₂v, hsatR⟩ := hR_ih.2 β₁
            (by dsimp [posLit, Lit.neg]; rw [hagrL base (by omega)]; dsimp [α₁]; simp)
            v (by omega) (by omega) val
          refine ⟨β₂, fun x hx => ?_, hβ₂v, hthread α₁ β₁ β₂ hagrL hsatL hagrR hsatR⟩
          rw [hagrR x (by omega), hagrL x (by omega)]
          dsimp [α₁]; rw [Function.update_of_ne (by omega)]

/-- Restricting `buildG_aux m t E base` by falsifying a unique literal `e ∈ E` removes `e` from `E`. -/
lemma buildG_restrict_remove_lit (m : ℕ) :
    ∀ (t : Lit) (E : Finset Lit) (base : ℕ) (e : Lit),
      t.var < base → (∀ l ∈ E, l.var < base) →
      e.var < base → e.var ≠ t.var → (∀ l ∈ E, l.var = e.var → l = e) →
      (buildG_aux m t E base).restrict (singlePart e.var (!e.pol)) =
      buildG_aux m t (E.erase e) base := by
  induction m with
  | zero =>
    intro t E base e ht hE he het heuniq
    let ρ := singlePart e.var (!e.pol)
    have hnotSat_noE : ∀ C : Clause, (∀ l ∈ C, l.var ≠ e.var) →
        ¬ C.isSatBy ρ ∧ C.restrict ρ = C := by
      intro C hC
      refine ⟨?_, ?_⟩
      · rintro ⟨l, hlC, hl⟩
        have hne := hC l hlC
        simp [ρ, singlePart, hne] at hl
      · ext l; simp only [Clause.restrict, Finset.mem_filter, and_iff_left_iff_imp]
        intro hlC
        have hne := hC l hlC
        simp [ρ, singlePart, hne]
    have hc1_nsat : ¬ Clause.isSatBy ρ ({posLit base, posLit (base + 1), posLit (base + 2)} ∪ E) := by
      rintro ⟨l, hl, hρl⟩
      rcases Finset.mem_union.mp hl with h1 | hlE
      · simp only [Finset.mem_insert, Finset.mem_singleton] at h1
        rcases h1 with rfl | rfl | rfl <;>
          (dsimp [ρ, singlePart, posLit] at hρl;
           split_ifs at hρl; omega)
      · by_cases hve : l.var = e.var
        · have hle : l = e := heuniq l hlE hve
          subst hle
          simp only [ρ, singlePart, ↓reduceIte, Option.some.injEq] at hρl
          cases hlp : l.pol <;> simp [hlp] at hρl
        · simp [ρ, singlePart, hve] at hρl
    have hc1_res : Clause.restrict ρ ({posLit base, posLit (base + 1), posLit (base + 2)} ∪ E) =
        {posLit base, posLit (base + 1), posLit (base + 2)} ∪ E.erase e := by
      ext l
      simp only [Clause.restrict, Finset.mem_filter, Finset.mem_union, Finset.mem_erase,
        Finset.mem_insert, Finset.mem_singleton]
      constructor
      · rintro ⟨(rfl | rfl | rfl) | hlE, hnf⟩
        · exact Or.inl (Or.inl rfl)
        · exact Or.inl (Or.inr (Or.inl rfl))
        · exact Or.inl (Or.inr (Or.inr rfl))
        · refine Or.inr ⟨?_, hlE⟩
          rintro rfl; exact hnf (by simp [ρ, singlePart])
      · rintro ((rfl | rfl | rfl) | ⟨hne, hlE⟩)
        · exact ⟨Or.inl (Or.inl rfl), by dsimp [ρ, singlePart, posLit]; simp [show base ≠ e.var by omega]⟩
        · exact ⟨Or.inl (Or.inr (Or.inl rfl)), by dsimp [ρ, singlePart, posLit]; simp [show base + 1 ≠ e.var by omega]⟩
        · exact ⟨Or.inl (Or.inr (Or.inr rfl)), by dsimp [ρ, singlePart, posLit]; simp [show base + 2 ≠ e.var by omega]⟩
        · refine ⟨Or.inr hlE, ?_⟩
          by_cases hve : l.var = e.var
          · exact absurd (heuniq l hlE hve) hne
          · simp [ρ, singlePart, hve]
    have h2 := hnotSat_noE {(posLit (base + 2)).neg, posLit base}
      (fun l hl => by simp only [Finset.mem_insert, Finset.mem_singleton] at hl; rcases hl with rfl | rfl <;> (dsimp [posLit, Lit.neg]; omega))
    have h3 := hnotSat_noE {(posLit base).neg, t, posLit (base + 3)}
      (fun l hl => by simp only [Finset.mem_insert, Finset.mem_singleton] at hl; rcases hl with rfl | rfl | rfl <;> first | exact het.symm | (dsimp [posLit, Lit.neg]; omega))
    have h4 := hnotSat_noE {(posLit (base + 3)).neg, (posLit base).neg}
      (fun l hl => by simp only [Finset.mem_insert, Finset.mem_singleton] at hl; rcases hl with rfl | rfl <;> (dsimp [posLit, Lit.neg]; omega))
    have h5 := hnotSat_noE {(posLit (base + 1)).neg, t, posLit (base + 4)}
      (fun l hl => by simp only [Finset.mem_insert, Finset.mem_singleton] at hl; rcases hl with rfl | rfl | rfl <;> first | exact het.symm | (dsimp [posLit, Lit.neg]; omega))
    have h6 := hnotSat_noE {(posLit (base + 4)).neg, (posLit (base + 1)).neg}
      (fun l hl => by simp only [Finset.mem_insert, Finset.mem_singleton] at hl; rcases hl with rfl | rfl <;> (dsimp [posLit, Lit.neg]; omega))
    ext D
    simp only [CNF.restrict, buildG_aux, Finset.mem_image, Finset.mem_filter,
      Finset.mem_insert, Finset.mem_singleton]
    constructor
    · rintro ⟨C, ⟨rfl | rfl | rfl | rfl | rfl | rfl, _⟩, rfl⟩
      · exact Or.inl hc1_res
      · exact Or.inr (Or.inl h2.2)
      · exact Or.inr (Or.inr (Or.inl h3.2))
      · exact Or.inr (Or.inr (Or.inr (Or.inl h4.2)))
      · exact Or.inr (Or.inr (Or.inr (Or.inr (Or.inl h5.2))))
      · exact Or.inr (Or.inr (Or.inr (Or.inr (Or.inr h6.2))))
    · rintro (rfl | rfl | rfl | rfl | rfl | rfl)
      · exact ⟨_, ⟨Or.inl rfl, hc1_nsat⟩, hc1_res⟩
      · exact ⟨_, ⟨Or.inr (Or.inl rfl), h2.1⟩, h2.2⟩
      · exact ⟨_, ⟨Or.inr (Or.inr (Or.inl rfl)), h3.1⟩, h3.2⟩
      · exact ⟨_, ⟨Or.inr (Or.inr (Or.inr (Or.inl rfl))), h4.1⟩, h4.2⟩
      · exact ⟨_, ⟨Or.inr (Or.inr (Or.inr (Or.inr (Or.inl rfl)))), h5.1⟩, h5.2⟩
      · exact ⟨_, ⟨Or.inr (Or.inr (Or.inr (Or.inr (Or.inr rfl)))), h6.1⟩, h6.2⟩
  | succ m ih =>
    intro t E base e ht hE he het heuniq
    simp only [buildG_aux, cnf_restrict_union]
    have hL := ih (posLit base) (insert t E) (base + 1) e (by dsimp [posLit]; omega)
      (fun l hl => by rcases Finset.mem_insert.mp hl with rfl | hlE; omega; have := hE l hlE; omega)
      (by omega) (by dsimp [posLit]; omega)
      (fun l hl hve => by
        rcases Finset.mem_insert.mp hl with rfl | hlE
        · exact absurd hve.symm het
        · exact heuniq l hlE hve)
    have hR : (buildG_aux m (posLit base).neg {t} (base + 1 + poolSize m)).restrict
        (singlePart e.var (!e.pol)) = buildG_aux m (posLit base).neg {t} (base + 1 + poolSize m) := by
      have hcongr : (buildG_aux m (posLit base).neg {t} (base + 1 + poolSize m)).restrict
          (singlePart e.var (!e.pol)) =
          (buildG_aux m (posLit base).neg {t} (base + 1 + poolSize m)).restrict emptyPart := by
        apply cnf_restrict_congr
        intro v hv
        rcases buildG_vars_subset m _ _ _ v hv with h1 | h2 | h3
        · dsimp [posLit, Lit.neg] at h1; simp [singlePart, emptyPart, show v ≠ e.var by omega]
        · rcases Finset.mem_image.mp h2 with ⟨l, hl, rfl⟩
          rw [Finset.mem_singleton] at hl; subst hl
          simp [singlePart, emptyPart, het.symm]
        · simp [singlePart, emptyPart, show v ≠ e.var by omega]
      rw [hcongr, cnf_restrict_emptyPart]
    have herase : (insert t E).erase e = insert t (E.erase e) := by
      have hne : t ≠ e := fun h => het (by rw [h])
      ext l
      simp only [Finset.mem_erase, Finset.mem_insert]
      exact ⟨fun ⟨h1, h2⟩ => h2.elim Or.inl (fun h3 => Or.inr ⟨h1, h3⟩),
             fun h => h.elim (fun h1 => ⟨h1 ▸ hne, Or.inl h1⟩) (fun ⟨h1, h2⟩ => ⟨h1, Or.inr h2⟩)⟩
    rw [hL, herase, hR]

/-- **Lemma 3 (`PROOF.md` §4.2, Reduction to `F_{d-1}` under Every Single-Literal Assignment):**
For every `m : ℕ`, every variable `v ∈ (buildF_aux (m + 1)).vars`, and every `val : Bool`,
there exist a partial assignment `ρ` with `ρ v = some val` and a shift `s : ℕ` such that
`(buildF_aux (m + 1)).restrict ρ = (buildF_aux m).mapVar (· + s)`. -/
theorem F_single_restrict_reduces (m : ℕ) (v : ℕ) (hv : v ∈ (buildF_aux (m + 1)).vars) (val : Bool) :
    ∃ (ρ : ℕ → Option Bool) (s : ℕ),
      ρ v = some val ∧
      (buildF_aux (m + 1)).restrict ρ = (buildF_aux m).mapVar (· + s) := by
  let p1 := poolSize (m + 1)
  let Gp := buildG_aux (m + 1) (posLit 1) ∅ 2
  let Gn := buildG_aux (m + 1) (negLit 1) ∅ (2 + p1)
  have hGp_vars : ∀ x ∈ Gp.vars, x = 1 ∨ (2 ≤ x ∧ x < 2 + p1) := by
    intro x hx
    rcases buildG_vars_subset (m + 1) _ _ _ x hx with h1 | h2 | h3
    · exact Or.inl h1
    · simp at h2
    · exact Or.inr h3
  have hGn_vars : ∀ x ∈ Gn.vars, x = 1 ∨ (2 + p1 ≤ x ∧ x < 2 + p1 + p1) := by
    intro x hx
    rcases buildG_vars_subset (m + 1) _ _ _ x hx with h1 | h2 | h3
    · exact Or.inl h1
    · simp at h2
    · exact Or.inr h3
  have hv_bound : v = 1 ∨ (2 ≤ v ∧ v < 2 + p1) ∨ (2 + p1 ≤ v ∧ v < 2 + p1 + p1) := by
    simp only [buildF_aux, CNF.vars_union, Finset.mem_union] at hv
    rcases hv with hL | hR
    · rcases hGp_vars v hL with h1 | h2; exact Or.inl h1; exact Or.inr (Or.inl h2)
    · rcases hGn_vars v hR with h1 | h2; exact Or.inl h1; exact Or.inr (Or.inr h2)
  have hGp_red : Gp.restrict (singlePart 1 false) = (buildF_aux m).mapVar (· + 1) := by
    change (buildG_aux m (posLit 2) {posLit 1} 3 ∪
            buildG_aux m (posLit 2).neg {posLit 1} (3 + poolSize m)).restrict
              (singlePart (posLit 1).var (!(posLit 1).pol)) = _
    rw [cnf_restrict_union,
      buildG_restrict_remove_lit m (posLit 2) {posLit 1} 3 (posLit 1)
        (by dsimp [posLit]; omega)
        (by simp only [Finset.mem_singleton, forall_eq]; dsimp [posLit]; omega)
        (by dsimp [posLit]; omega) (by dsimp [posLit]; omega)
        (fun l hl _ => Finset.mem_singleton.mp hl),
      buildG_restrict_remove_lit m (posLit 2).neg {posLit 1} (3 + poolSize m) (posLit 1)
        (by dsimp [posLit, Lit.neg]; omega)
        (by simp only [Finset.mem_singleton, forall_eq]; dsimp [posLit]; omega)
        (by dsimp [posLit]; omega) (by dsimp [posLit, Lit.neg]; omega)
        (fun l hl _ => Finset.mem_singleton.mp hl),
      Finset.erase_singleton, buildF_mapVar_add m 1]
    rfl
  have hGn_red : Gn.restrict (singlePart 1 true) = (buildF_aux m).mapVar (· + (1 + p1)) := by
    change (buildG_aux m (posLit (2 + p1)) {negLit 1} (2 + p1 + 1) ∪
            buildG_aux m (posLit (2 + p1)).neg {negLit 1} (2 + p1 + 1 + poolSize m)).restrict
              (singlePart (negLit 1).var (!(negLit 1).pol)) = _
    rw [cnf_restrict_union,
      buildG_restrict_remove_lit m (posLit (2 + p1)) {negLit 1} (2 + p1 + 1) (negLit 1)
        (by dsimp [posLit]; omega)
        (by simp only [Finset.mem_singleton, forall_eq]; dsimp [negLit]; omega)
        (by dsimp [negLit]; omega) (by dsimp [posLit, negLit]; omega)
        (fun l hl _ => Finset.mem_singleton.mp hl),
      buildG_restrict_remove_lit m (posLit (2 + p1)).neg {negLit 1} (2 + p1 + 1 + poolSize m) (negLit 1)
        (by dsimp [posLit, Lit.neg]; omega)
        (by simp only [Finset.mem_singleton, forall_eq]; dsimp [negLit]; omega)
        (by dsimp [negLit]; omega) (by dsimp [posLit, negLit, Lit.neg]; omega)
        (fun l hl _ => Finset.mem_singleton.mp hl),
      Finset.erase_singleton, buildF_mapVar_add m (1 + p1)]
    have ha : 1 + (1 + p1) = 2 + p1 := by omega
    have hb : 2 + (1 + p1) = 2 + p1 + 1 := by omega
    rw [ha, hb]
    rfl
  have hp1_pos : 1 ≤ p1 := by
    dsimp [p1]; unfold poolSize
    have : 1 ≤ 2 ^ (m + 1 + 1) := Nat.one_le_two_pow
    omega
  have hGp_flex := (buildG_flexibility (m + 1) (posLit 1) ∅ 2 (by simp [posLit]) (by simp)).2
  have hGn_flex := (buildG_flexibility (m + 1) (negLit 1) ∅ (2 + p1) (by dsimp [negLit]; omega) (by simp)).2
  -- Helper: kill `Gn` via `β` (with `β 1 = false`), leaving `Gp | (1=false) = F_m + 1`!
  have hkill_Gn : ∀ (u : ℕ), 2 + p1 ≤ u → u < 2 + p1 + p1 → ∀ b_u : Bool,
      ∃ ρ : ℕ → Option Bool, ρ 1 = some false ∧ ρ u = some b_u ∧
        (buildF_aux (m + 1)).restrict ρ = (buildF_aux m).mapVar (· + 1) := by
    intro u hu1 hu2 b_u
    obtain ⟨β, hagr, hβu, hsat⟩ := hGn_flex (fun _ => false) rfl u hu1 hu2 b_u
    have hβ1 : β 1 = false := hagr 1 (by omega)
    let ρ : ℕ → Option Bool := fun x =>
      if x = 1 ∨ (2 + p1 ≤ x ∧ x < 2 + p1 + p1) then some (β x) else none
    refine ⟨ρ, by dsimp [ρ]; simp [hβ1],
      by dsimp [ρ]; simp [hu1, hu2, hβu], ?_⟩
    change (Gp ∪ Gn).restrict ρ = (buildF_aux m).mapVar (· + 1)
    rw [cnf_restrict_union]
    have hGn_emp : Gn.restrict ρ = ∅ :=
      cnf_restrict_eq_empty_of_sat hsat fun x hx => by
        dsimp [ρ]; simp only [hGn_vars x hx, ↓reduceIte]
    have hGp_eq : Gp.restrict ρ = Gp.restrict (singlePart 1 false) := by
      apply cnf_restrict_congr
      intro x hx
      rcases hGp_vars x hx with rfl | h2
      · simp [ρ, singlePart, hβ1]
      · dsimp [ρ, singlePart]; split_ifs <;> first | rfl | omega
    rw [hGn_emp, Finset.union_empty, hGp_eq, hGp_red]
  -- Helper: kill `Gp` via `β` (with `β 1 = true`), leaving `Gn | (1=true) = F_m + (1 + p1)`!
  have hkill_Gp : ∀ (u : ℕ), 2 ≤ u → u < 2 + p1 → ∀ b_u : Bool,
      ∃ ρ : ℕ → Option Bool, ρ 1 = some true ∧ ρ u = some b_u ∧
        (buildF_aux (m + 1)).restrict ρ = (buildF_aux m).mapVar (· + (1 + p1)) := by
    intro u hu1 hu2 b_u
    obtain ⟨β, hagr, hβu, hsat⟩ := hGp_flex (fun _ => true) rfl u hu1 hu2 b_u
    have hβ1 : β 1 = true := hagr 1 (by omega)
    let ρ : ℕ → Option Bool := fun x =>
      if x = 1 ∨ (2 ≤ x ∧ x < 2 + p1) then some (β x) else none
    refine ⟨ρ, by dsimp [ρ]; simp [hβ1],
      by dsimp [ρ]; simp [hu1, hu2, hβu], ?_⟩
    change (Gp ∪ Gn).restrict ρ = (buildF_aux m).mapVar (· + (1 + p1))
    rw [cnf_restrict_union]
    have hGp_emp : Gp.restrict ρ = ∅ :=
      cnf_restrict_eq_empty_of_sat hsat fun x hx => by
        dsimp [ρ]; simp only [hGp_vars x hx, ↓reduceIte]
    have hGn_eq : Gn.restrict ρ = Gn.restrict (singlePart 1 true) := by
      apply cnf_restrict_congr
      intro x hx
      rcases hGn_vars x hx with rfl | h2
      · simp [ρ, singlePart, hβ1]
      · dsimp [ρ, singlePart]; split_ifs <;> first | rfl | omega
    rw [hGp_emp, Finset.empty_union, hGn_eq, hGn_red]
  rcases hv_bound with rfl | ⟨h1, h2⟩ | ⟨h1, h2⟩
  · cases val
    · obtain ⟨ρ, hρ1, _, hred⟩ := hkill_Gn (2 + p1) le_rfl (by omega) true
      exact ⟨ρ, 1, hρ1, hred⟩
    · obtain ⟨ρ, hρ1, _, hred⟩ := hkill_Gp 2 le_rfl (by omega) true
      exact ⟨ρ, 1 + p1, hρ1, hred⟩
  · obtain ⟨ρ, _, hρv, hred⟩ := hkill_Gp v h1 h2 val
    exact ⟨ρ, 1 + p1, hρv, hred⟩
  · obtain ⟨ρ, _, hρv, hred⟩ := hkill_Gn v h1 h2 val
    exact ⟨ρ, 1, hρv, hred⟩

/-! ### Base Case `d = 1`: Exact Proof `∀ T, Refutes (buildF_aux 0) T → 3 ≤ T.hts` -/

/-- Helper partial assignment from an explicit association list. -/
private def partOfList : List (ℕ × Bool) → ℕ → Option Bool
  | [], _ => none
  | (v, b) :: rest, x => if x = v then some b else partOfList rest x

/-- Explicit unit-free witness partial assignments for all 22 single-literal restrictions of `F_1`
(`PROOF.md` L108–114). -/
private def f1Witness (v : ℕ) (b : Bool) : List (ℕ × Bool) :=
  match v, b with
  | 1, false => [(1, false)]
  | 1, true  => [(1, true)]
  | 2, false => [(2, false), (4, false), (3, true), (6, false), (1, true)]
  | 2, true  => [(2, true), (5, false), (1, true)]
  | 3, false => [(3, false)]
  | 3, true  => [(3, true), (6, false), (1, true)]
  | 4, false => [(4, false)]
  | 4, true  => [(4, true), (2, true), (5, false), (1, true)]
  | 5, false => [(5, false)]
  | 5, true  => [(5, true), (2, false), (4, false), (3, true), (6, false), (1, true)]
  | 6, false => [(6, false)]
  | 6, true  => [(6, true), (3, false)]
  | 7, false => [(7, false), (9, false), (8, true), (11, false), (1, false)]
  | 7, true  => [(7, true), (10, false), (1, false)]
  | 8, false => [(8, false)]
  | 8, true  => [(8, true), (11, false), (1, false)]
  | 9, false => [(9, false)]
  | 9, true  => [(9, true), (7, true), (10, false), (1, false)]
  | 10, false => [(10, false)]
  | 10, true  => [(10, true), (7, false), (9, false), (8, true), (11, false), (1, false)]
  | 11, false => [(11, false)]
  | 11, true  => [(11, true), (8, false)]
  | _, _ => []

private lemma f1_all22_unitFree :
    ∀ v ∈ Finset.Ico 1 12, ∀ b : Bool,
      partOfList (f1Witness v b) v = some b ∧
      IsUnitFree ((buildF_aux 0).restrict (partOfList (f1Witness v b))) := by
  decide

/-- Base case (`d = 1`): every permissive (hence every strict) tree-resolution refutation of
`F_1 = buildF_aux 0` has `hts ≥ 3`. -/
theorem F1_hts_ge_3 (T : ResTree) (href : PermissiveRefutes (buildF_aux 0) T) : 3 ≤ T.hts := by
  by_contra hlt
  have hle2 : T.hts ≤ 2 := by omega
  cases T with
  | leaf C =>
    have := buildF_unitFree 0 C href.1
    have hC : C = ∅ := href.2
    rw [hC] at this; simp at this
  | res l T₁ T₂ =>
    have h1sub : T₁.clause ⊆ {l} := by
      intro x hx; rw [Finset.mem_singleton]; by_contra hne
      have : x ∈ (ResTree.res l T₁ T₂).clause := Finset.mem_union_left _ (Finset.mem_erase.mpr ⟨hne, hx⟩)
      rw [href.2] at this; exact Finset.notMem_empty x this
    have h2sub : T₂.clause ⊆ {l.neg} := by
      intro x hx; rw [Finset.mem_singleton]; by_contra hne
      have : x ∈ (ResTree.res l T₁ T₂).clause := Finset.mem_union_right _ (Finset.mem_erase.mpr ⟨hne, hx⟩)
      rw [href.2] at this; exact Finset.notMem_empty x this
    have hl_in_vars : l.var ∈ Finset.Ico 1 12 := by
      have hv := ResTree.clause_vars_subset href.1.1 l href.1.2.2.1
      simp only [buildF_aux, CNF.vars_union, Finset.mem_union] at hv
      rw [Finset.mem_Ico]
      rcases hv with hL | hR
      · rcases buildG_vars_subset 0 _ _ _ l.var hL with h1 | h2 | h3
        · dsimp [posLit] at h1; omega
        · simp at h2
        · simp only [poolSize] at h3; omega
      · rcases buildG_vars_subset 0 _ _ _ l.var hR with h1 | h2 | h3
        · dsimp [negLit] at h1; omega
        · simp at h2
        · simp only [poolSize] at h3; omega
    have hle1 : T₁.hts ≤ 1 ∨ T₂.hts ≤ 1 := by
      simp only [ResTree.hts] at hle2
      split_ifs at hle2 <;> omega
    rcases hle1 with h1 | h2
    · -- `T₁` derives `{l}` with `hts ≤ 1`: restrict by `f1Witness l.var (!l.pol)`!
      obtain ⟨hρl, huf⟩ := f1_all22_unitFree l.var hl_in_vars (!l.pol)
      let ρ := partOfList (f1Witness l.var (!l.pol))
      have hnsat : ¬ T₁.clause.isSatBy ρ := by
        rintro ⟨x, hx, hρx⟩
        have hxl : x = l := Finset.mem_singleton.mp (h1sub hx)
        subst hxl
        rw [show ρ x.var = some (!x.pol) from hρl] at hρx
        cases hxp : x.pol <;> simp [hxp] at hρx
      obtain ⟨T₁', hv₁', hsub₁', hhts₁', _, _⟩ := restrict_resTree (buildF_aux 0) ρ T₁ href.1.1 hnsat
      have hemp₁' : T₁'.clause = ∅ := by
        ext x; simp only [Finset.notMem_empty, iff_false]
        intro hx
        rcases Finset.mem_filter.mp (hsub₁' hx) with ⟨hxT₁, hnf⟩
        have hxl : x = l := Finset.mem_singleton.mp (h1sub hxT₁)
        subst hxl; exact hnf hρl
      exact no_hts1_of_unitFree huf ⟨T₁', ⟨hv₁', hemp₁'⟩, le_trans hhts₁' h1⟩
    · -- `T₂` derives `{l.neg}` with `hts ≤ 1`: restrict by `f1Witness l.var l.pol`!
      obtain ⟨hρl, huf⟩ := f1_all22_unitFree l.var hl_in_vars l.pol
      let ρ := partOfList (f1Witness l.var l.pol)
      have hnsat : ¬ T₂.clause.isSatBy ρ := by
        rintro ⟨x, hx, hρx⟩
        have hxl : x = l.neg := Finset.mem_singleton.mp (h2sub hx)
        subst hxl
        simp only [Lit.neg_var, Lit.neg_pol] at hρx
        rw [show ρ l.var = some l.pol from hρl] at hρx
        cases hlp : l.pol <;> simp [hlp] at hρx
      obtain ⟨T₂', hv₂', hsub₂', hhts₂', _, _⟩ := restrict_resTree (buildF_aux 0) ρ T₂ href.1.2.1 hnsat
      have hemp₂' : T₂'.clause = ∅ := by
        ext x; simp only [Finset.notMem_empty, iff_false]
        intro hx
        rcases Finset.mem_filter.mp (hsub₂' hx) with ⟨hxT₂, hnf⟩
        have hxl : x = l.neg := Finset.mem_singleton.mp (h2sub hxT₂)
        subst hxl
        simp only [Lit.neg_var, Lit.neg_pol, Bool.not_not] at hnf
        exact hnf hρl
      exact no_hts1_of_unitFree huf ⟨T₂', ⟨hv₂', hemp₂'⟩, le_trans hhts₂' h2⟩

/-- **Theorem 2 (`PROOF.md` §4.3):** For every `m : ℕ` and every permissive (hence every strict)
tree-resolution refutation `T` of `buildF_aux m`, `m + 3 ≤ T.hts`. -/
theorem buildF_hts_lower_bound (m : ℕ) :
    ∀ T : ResTree, PermissiveRefutes (buildF_aux m) T → m + 3 ≤ T.hts := by
  induction m with
  | zero => exact F1_hts_ge_3
  | succ m ih =>
    intro T href
    cases T with
    | leaf C =>
      have := buildF_unitFree (m + 1) C href.1
      have hC : C = ∅ := href.2
      rw [hC] at this; simp at this
    | res l T₁ T₂ =>
      have h1sub : T₁.clause ⊆ {l} := by
        intro x hx; rw [Finset.mem_singleton]; by_contra hne
        have : x ∈ (ResTree.res l T₁ T₂).clause := Finset.mem_union_left _ (Finset.mem_erase.mpr ⟨hne, hx⟩)
        rw [href.2] at this; exact Finset.notMem_empty x this
      have h2sub : T₂.clause ⊆ {l.neg} := by
        intro x hx; rw [Finset.mem_singleton]; by_contra hne
        have : x ∈ (ResTree.res l T₁ T₂).clause := Finset.mem_union_right _ (Finset.mem_erase.mpr ⟨hne, hx⟩)
        rw [href.2] at this; exact Finset.notMem_empty x this
      have hl_var : l.var ∈ (buildF_aux (m + 1)).vars :=
        ResTree.clause_vars_subset href.1.1 l href.1.2.2.1
      -- Left subtree `T₁` derives `{l}`: apply Lemma 3 with `(l.var, !l.pol)`!
      obtain ⟨ρ₀, s₀, hρ₀, hred₀⟩ := F_single_restrict_reduces m l.var hl_var (!l.pol)
      have hnsat₁ : ¬ T₁.clause.isSatBy ρ₀ := by
        rintro ⟨x, hx, hρx⟩
        have hxl : x = l := Finset.mem_singleton.mp (h1sub hx)
        subst hxl; rw [hρ₀] at hρx; cases hxp : x.pol <;> simp [hxp] at hρx
      obtain ⟨T₁', hv₁', hsub₁', hhts₁', _, _⟩ := restrict_resTree (buildF_aux (m + 1)) ρ₀ T₁ href.1.1 hnsat₁
      have hemp₁' : T₁'.clause = ∅ := by
        ext x; simp only [Finset.notMem_empty, iff_false]; intro hx
        rcases Finset.mem_filter.mp (hsub₁' hx) with ⟨hxT₁, hnf⟩
        have hxl : x = l := Finset.mem_singleton.mp (h1sub hxT₁)
        subst hxl; exact hnf hρ₀
      rw [hred₀] at hv₁'
      obtain ⟨T₁'', href₁'', hhts₁''⟩ := refutation_unshift (buildF_aux m) s₀ T₁' ⟨hv₁', hemp₁'⟩
      have h1_ge : m + 3 ≤ T₁.hts := by have := ih T₁'' href₁''; omega
      -- Right subtree `T₂` derives `{l.neg}`: apply Lemma 3 with `(l.var, l.pol)`!
      obtain ⟨ρ₁, s₁, hρ₁, hred₁⟩ := F_single_restrict_reduces m l.var hl_var l.pol
      have hnsat₂ : ¬ T₂.clause.isSatBy ρ₁ := by
        rintro ⟨x, hx, hρx⟩
        have hxl : x = l.neg := Finset.mem_singleton.mp (h2sub hx)
        subst hxl; simp only [Lit.neg_var, Lit.neg_pol] at hρx
        rw [hρ₁] at hρx; cases hlp : l.pol <;> simp [hlp] at hρx
      obtain ⟨T₂', hv₂', hsub₂', hhts₂', _, _⟩ := restrict_resTree (buildF_aux (m + 1)) ρ₁ T₂ href.1.2.1 hnsat₂
      have hemp₂' : T₂'.clause = ∅ := by
        ext x; simp only [Finset.notMem_empty, iff_false]; intro hx
        rcases Finset.mem_filter.mp (hsub₂' hx) with ⟨hxT₂, hnf⟩
        have hxl : x = l.neg := Finset.mem_singleton.mp (h2sub hxT₂)
        subst hxl; simp only [Lit.neg_var, Lit.neg_pol, Bool.not_not] at hnf; exact hnf hρ₁
      rw [hred₁] at hv₂'
      obtain ⟨T₂'', href₂'', hhts₂''⟩ := refutation_unshift (buildF_aux m) s₁ T₂' ⟨hv₂', hemp₂'⟩
      have h2_ge : m + 3 ≤ T₂.hts := by have := ih T₂'' href₂''; omega
      simp only [ResTree.hts]
      split_ifs <;> omega

theorem F_family_hts_lower_bound (d : ℕ) (hd : 1 ≤ d) (T : ResTree)
    (href : PermissiveRefutes (F_family d) T) : d + 2 ≤ T.hts := by
  have h := buildF_hts_lower_bound (d - 1) T href
  omega

theorem F_family_not_inU_d1 (d : ℕ) (hd : 1 ≤ d) : ¬ InU (d + 1) (F_family d) := by
  rw [inU_iff_usat_refutes (F_family_usat d) (d + 1)]
  rintro ⟨T, ⟨hnt, hemp⟩, hhts⟩
  have := F_family_hts_lower_bound d hd T ⟨ResTree.nonTautValid_imp_valid hnt, hemp⟩
  omega

end LowerBoundTheorem2

/-! ## Section 5: Main Theorem (`con:diffw2u2`), Anti-Vacuity Sanity Checks & Axiom Audit -/

section MainTheoremAndSanity

/-- **Main Theorem (Settles Gwynne–Kullmann `Conjecture con:diffw2u2`, `arXiv:1310.5746v2` L2094–2096):**
For EVERY `k : ℕ`, there exists a complement-free unsatisfiable CNF clause-set `F` with
`F ∈ W_2 ∩ USAT` (`InW 2 F ∧ USAT F`) yet `F ∉ U_k` (`¬ InU k F`). -/
theorem settle_con_diffw2u2 (k : ℕ) :
    ∃ F : CNF, F.NonTaut ∧ InW 2 F ∧ USAT F ∧ ¬ InU k F := by
  let d := max 1 k
  have hd : 1 ≤ d := le_max_left 1 k
  refine ⟨F_family d, buildF_nonTaut (d - 1), F_family_inW2 d, F_family_usat d, ?_⟩
  rw [inU_iff_usat_refutes (F_family_usat d) k]
  rintro ⟨T, ⟨hnt, hemp⟩, hhts⟩
  have hge := F_family_hts_lower_bound d hd T ⟨ResTree.nonTautValid_imp_valid hnt, hemp⟩
  have hkd : k ≤ d := le_max_right 1 k
  omega

/-- Direct negation of `W_2 ⊆ U_k` for every `k : ℕ`. -/
theorem refute_W2_subset_Uk (k : ℕ) :
    ¬ (∀ F : CNF, InW 2 F → InU k F) := by
  intro hsub
  obtain ⟨F, _, hW2, _, hnUk⟩ := settle_con_diffw2u2 k
  exact hnUk (hsub F hW2)

/-! ### Anti-Vacuity Sanity Checks -/

/-- **Sanity Check 1 (`Example exp:diffw2u2`):** `F_1 = exp_diffw2u2` has `11` variables, `12` clauses,
exact `whd = 2` (`InW 2 ∧ ¬ InW 1`), and exact `hd = 3` (`InU 3 ∧ ¬ InU 2`). -/
theorem sanity_F1_exact_U3_not_U2 :
    F_family 1 = exp_diffw2u2 ∧
    (F_family 1).vars.card = 11 ∧
    (F_family 1).card = 12 ∧
    InW 2 (F_family 1) ∧
    ¬ InW 1 (F_family 1) ∧
    InU 3 (F_family 1) ∧
    ¬ InU 2 (F_family 1) :=
  ⟨F_1_eq_exp_diffw2u2,
   by simpa using F_family_vars_card 1 le_rfl,
   by simpa using F_family_card 1 le_rfl,
   F_family_inW2 1,
   F_family_not_inW1 1,
   F_family_inU_d2 1 le_rfl,
   F_family_not_inU_d1 1 le_rfl⟩

/-- **Sanity Check 2 (Exact sharpness for every `d ≥ 1`):** `whd(F_d) = 2` and `hd(F_d) = d + 2`. -/
theorem sanity_F_exact_hardness_and_whardness (d : ℕ) (hd : 1 ≤ d) :
    InW 2 (F_family d) ∧ ¬ InW 1 (F_family d) ∧
    InU (d + 2) (F_family d) ∧ ¬ InU (d + 1) (F_family d) :=
  ⟨F_family_inW2 d, F_family_not_inW1 d, F_family_inU_d2 d hd, F_family_not_inU_d1 d hd⟩

/-- **Sanity Check 3 (`U_0` characterization):** For every unsatisfiable `F`, `InU 0 F ↔ ∅ ∈ F`. -/
theorem sanity_inU_zero_iff (F : CNF) (husat : USAT F) :
    InU 0 F ↔ ∅ ∈ F := by
  rw [inU_iff_usat_refutes husat 0]
  constructor
  · rintro ⟨T, ⟨hval, hemp⟩, hhts⟩
    cases T with
    | leaf C => change C = ∅ at hemp; rw [hemp] at hval; exact hval.1
    | res _ T₁ T₂ => simp only [ResTree.hts] at hhts; split_ifs at hhts <;> omega
  · intro hmem
    exact ⟨ResTree.leaf ∅, ⟨⟨hmem, fun l hl => absurd hl (Finset.notMem_empty l)⟩, rfl⟩, le_rfl⟩

end MainTheoremAndSanity

#print axioms usat_of_refutation
#print axioms restrict_resTree
#print axioms inU_iff_usat_refutes
#print axioms inW_iff_usat_kres
#print axioms refutation_unshift
#print axioms F_1_eq_exp_diffw2u2
#print axioms F_family_card
#print axioms F_family_vars_card
#print axioms buildTreeG_spec
#print axioms buildTreeF_spec
#print axioms F_family_usat
#print axioms F_family_inW2
#print axioms F_family_not_inW1
#print axioms F_family_inU_d2
#print axioms buildG_flexibility
#print axioms F_single_restrict_reduces
#print axioms F1_hts_ge_3
#print axioms buildF_hts_lower_bound
#print axioms F_family_hts_lower_bound
#print axioms F_family_not_inU_d1
#print axioms settle_con_diffw2u2
#print axioms refute_W2_subset_Uk
#print axioms sanity_F1_exact_U3_not_U2
#print axioms sanity_F_exact_hardness_and_whardness
#print axioms sanity_inU_zero_iff

end OpenMath.Gwynne2013W2NotUck
