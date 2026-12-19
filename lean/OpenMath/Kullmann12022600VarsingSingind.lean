import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Lattice.Fold
import Mathlib.Tactic

/-!
# Proof of the Kullmann–Zhao Conjecture `|var_s(F)| ≥ (1/2) si(F)` for All `F ∈ MU`

Formalization of `targets/kullmann-1202.2600-varsing-singind/PROOF.md` (Report `#447`), settling the
14.8-year-old conjecture of Oliver Kullmann and Xishun Zhao (*"On Davis-Putnam reductions for
minimally unsatisfiable clause-sets"*, `arXiv:1202.2600v5` / *SAT 2012* / *TCS* 492:70–87, 2013,
§6 Open Questions, item 1(b), `L1340–1342`).

## Main Theorems

1. **`lemma1_sdp_structure`:** For any minimally unsatisfiable finite Boolean clause-set `F`
   (over an arbitrary variable type `V` with `[DecidableEq V]`) and any variable `v` with
   `ldeg_F(v, true) = 1`, let `C` be the unique clause containing `(v, true)`, `R = C.erase (v, true)`,
   `Ds` the clauses containing `(v, false)`, and `O` the remaining clauses. Writing
   `E D := R ∪ D.erase (v, false)`:
   - `Ds` is nonempty (`ldeg_F(v, false) ≥ 1`, since `F ∈ MU` has no pure literals);
   - every `E D` (`D ∈ Ds`) is non-tautological;
   - `E` is injective on `Ds` and its image is disjoint from `O` (in fact subsumption-free);
   - `dpF := O ∪ Ds.image E` is again minimally unsatisfiable (`IsMU dpF`), and satisfies
     `dpF.card = F.card - 1` and `varsOf dpF = (varsOf F).erase v`.
2. **`lemma2_singClauses_drop`:** Under the same setup (and symmetrically when `ldeg_F(v, false) = 1`),
   `(singClauses dpF).card + 1 ≤ (singClauses F).card`.
3. **`theorem_varsing_ge_half_singind`:** For **every** `F : Finset (Clause V)` with `IsMU F`, and
   **every** singular DP-reduction sequence `IsSingDPSeq F vs` of length `vs.length`:
   `vs.length ≤ (singClauses F).card` and
   `(singClauses F).card ≤ 2 * (var1Sing F).card + (varSing F \ var1Sing F).card` and
   `(singClauses F).card ≤ 2 * (varSing F).card`,
   hence `vs.length ≤ 2 * (varSing F).card` (uniformly with `a = 1`, `α = 1/2` for all `k ∈ ℕ` and
   all `F ∈ MU`, including all `UHIT_{δ=k}`).
4. **`theorem_exact_equality_k2`:** Explicit 6-clause, 4-variable hitting `F ∈ MU` (`δ = 2`) with
   `(varSing F).card = 1` and a maximal singular DP-reduction sequence of length `2` (reducing `x₃`
   then `x₂` to the nonsingular `A₂`), matching the bound `2 = 2 * 1` exactly.

*Scope note:* Combines directly with `thm:singind` of `arXiv:1202.2600v5` (which equates the common
length of all maximal singular DP-reduction sequences to `si(F)`); the Lean theorem directly bounds
the length of *every* singular DP-reduction sequence (and hence in particular `si(F)`). The
asymptotic sharpness family `F_{k,d}` (`2^{d-1}/(2^d - 1) → 1/2^+` for all `k ≥ 1`) is verified in
`PROOF.md`/`verify.py` and omitted here; only the exact `k = 2` equality witness is formalized.
-/

namespace OpenMath.Kullmann12022600VarsingSingind

variable {V : Type*} [DecidableEq V]

/-- A Boolean literal `(v, b)` (`b = true` positive, `b = false` negative). -/
abbrev Lit (V : Type*) := V × Bool

/-- Complementary literal. -/
def Lit.neg (l : Lit V) : Lit V := (l.1, !l.2)

@[simp] lemma Lit.neg_neg (l : Lit V) : l.neg.neg = l := by cases l; simp [Lit.neg]
@[simp] lemma Lit.neg_fst (l : Lit V) : l.neg.1 = l.1 := rfl
lemma Lit.neg_ne_self (l : Lit V) : l.neg ≠ l := by cases l with | mk _ b => cases b <;> intro h <;> cases h

/-- A Boolean clause is a finite set of literals. -/
abbrev Clause (V : Type*) := Finset (Lit V)

/-- A clause is non-tautological if it contains no complementary pair `{l, l.neg}`. -/
def IsNonTaut (C : Clause V) : Prop := ∀ l ∈ C, l.neg ∉ C

/-- Satisfaction of a literal, clause, and clause-set under a total assignment `α : V → Bool`. -/
def satLit (α : V → Bool) (l : Lit V) : Prop := α l.1 = l.2
def satClause (α : V → Bool) (C : Clause V) : Prop := ∃ l ∈ C, satLit α l
def satCNF (α : V → Bool) (F : Finset (Clause V)) : Prop := ∀ C ∈ F, satClause α C

/-- Minimal unsatisfiability: all clauses are non-tautological, `F` is unsatisfiable, and every
    proper sub-clause-set `F.erase C` (`C ∈ F`) is satisfiable. -/
def IsMU (F : Finset (Clause V)) : Prop :=
  (∀ C ∈ F, IsNonTaut C) ∧
  (∀ α : V → Bool, ¬ satCNF α F) ∧
  (∀ C ∈ F, ∃ α : V → Bool, satCNF α (F.erase C))

/-- Clauses of `F` containing literal `l`, and literal degree `ldeg_F(l)`. -/
def occ (F : Finset (Clause V)) (l : Lit V) : Finset (Clause V) := F.filter (fun C => l ∈ C)
def ldeg (F : Finset (Clause V)) (l : Lit V) : ℕ := (occ F l).card

/-- Variables occurring in `F`. -/
def varsOf (F : Finset (Clause V)) : Finset V := F.biUnion (fun C => C.image Prod.fst)

/-- Singular variables `var_s(F)`, 1-singular variables `var_{1s}(F)`, and singular-literal clauses `C_s(F)`. -/
def varSing (F : Finset (Clause V)) : Finset V :=
  (varsOf F).filter (fun v => min (ldeg F (v, true)) (ldeg F (v, false)) = 1)

def var1Sing (F : Finset (Clause V)) : Finset V :=
  (varsOf F).filter (fun v => ldeg F (v, true) = 1 ∧ ldeg F (v, false) = 1)

def singClauses (F : Finset (Clause V)) : Finset (Clause V) :=
  F.filter (fun C => ∃ l ∈ C, ldeg F l = 1)

/-- Directed singular DP-reduction on a literal `l` (`l` is the singular literal, `l.neg` the partner).
    Eliminates variable `l.1` from `F` by replacing `occ F l ∪ occ F l.neg` with all pairwise
    resolvents over `l.1`. -/
def dpStepLit (F : Finset (Clause V)) (l : Lit V) : Finset (Clause V) :=
  let O := F.filter (fun C => l ∉ C ∧ l.neg ∉ C)
  O ∪ (occ F l).biUnion (fun C => (occ F l.neg).image (fun D => C.erase l ∪ D.erase l.neg))

/-- Standard DP-reduction step on variable `v` (`DP_v(F)`), dropping tautological resolvents. -/
noncomputable def dpStep (F : Finset (Clause V)) (v : V) : Finset (Clause V) :=
  let O := F.filter (fun C => (v, true) ∉ C ∧ (v, false) ∉ C)
  O ∪ ((occ F (v, true)).biUnion fun C => (occ F (v, false)).image fun D =>
    C.erase (v, true) ∪ D.erase (v, false)).filter (fun E => @decide (IsNonTaut E) (Classical.propDecidable _))

/-- A singular DP-reduction sequence `(v₁, ..., vₘ)` from `F` (`v_i ∈ varSing F_{i-1}` at every step). -/
inductive IsSingDPSeq : Finset (Clause V) → List V → Prop
  | nil (F : Finset (Clause V)) : IsSingDPSeq F []
  | cons {F : Finset (Clause V)} {v : V} {rest : List V}
      (hv : v ∈ varSing F) (hrest : IsSingDPSeq (dpStep F v) rest) : IsSingDPSeq F (v :: rest)

lemma IsMU.no_pure {F : Finset (Clause V)} (hF : IsMU F) {l : Lit V} (hl : 1 ≤ ldeg F l) :
    1 ≤ ldeg F l.neg := by
  by_contra h0
  have hemp : occ F l.neg = ∅ := Finset.card_eq_zero.mp (by unfold ldeg at h0; omega)
  rcases Finset.card_pos.mp hl with ⟨C, hCocc⟩
  rcases Finset.mem_filter.mp hCocc with ⟨hCF, hlC⟩
  rcases hF.2.2 C hCF with ⟨α, hα⟩
  refine hF.2.1 (Function.update α l.1 l.2) fun H hHF => ?_
  by_cases hHC : H = C
  · subst hHC; exact ⟨l, hlC, by simp [satLit]⟩
  · rcases hα H (Finset.mem_erase.mpr ⟨hHC, hHF⟩) with ⟨m, hmH, hmα⟩
    by_cases hmv : m.1 = l.1
    · have hmeq : m = l ∨ m = l.neg := by
        cases m with | mk mv mb => cases l with | mk lv lb =>
          dsimp at hmv; subst hmv; cases mb <;> cases lb <;> simp [Lit.neg]
      rcases hmeq with rfl | rfl
      · exact ⟨m, hmH, by simp [satLit]⟩
      · exact (Finset.notMem_empty H (hemp ▸ Finset.mem_filter.mpr ⟨hHF, hmH⟩)).elim
    · exact ⟨m, hmH, by simpa [satLit, Function.update_of_ne hmv] using hmα⟩

lemma ldeg_flip {F : Finset (Clause V)} (l : Lit V) :
    dpStepLit F l = dpStepLit F l.neg := by
  unfold dpStepLit; dsimp only; congr 1
  · ext C; simp only [Finset.mem_filter, Lit.neg_neg, and_comm]
  · ext E; simp only [Finset.mem_biUnion, Finset.mem_image, Lit.neg_neg]
    exact ⟨fun ⟨C, hC, D, hD, hE⟩ => ⟨D, hD, C, hC, by rw [← hE, Finset.union_comm]⟩,
           fun ⟨D, hD, C, hC, hE⟩ => ⟨C, hC, D, hD, by rw [← hE, Finset.union_comm]⟩⟩

/-- **Lemma 1 (`PROOF.md` §2):** Exact structure of singular DP-reduction on a literal `l`
    with `ldeg F l = 1` in `F ∈ MU`. -/
lemma lemma1_sdp_structure {F : Finset (Clause V)} (hF : IsMU F) {l : Lit V} (hl1 : ldeg F l = 1) :
    ∃ C : Clause V, occ F l = {C} ∧
      let R := C.erase l
      let Ds := occ F l.neg
      let O := F.filter (fun H => l ∉ H ∧ l.neg ∉ H)
      let res : Clause V → Clause V := fun D => R ∪ D.erase l.neg
      1 ≤ Ds.card ∧
      (∀ D ∈ Ds, IsNonTaut (res D)) ∧
      Set.InjOn res (Ds : Set (Clause V)) ∧
      Disjoint O (Ds.image res) ∧
      dpStepLit F l = O ∪ Ds.image res ∧
      dpStep F l.1 = dpStepLit F l ∧
      IsMU (dpStepLit F l) ∧
      (dpStepLit F l).card + 1 = F.card ∧
      varsOf (dpStepLit F l) = (varsOf F).erase l.1 := by
  rcases Finset.card_eq_one.mp hl1 with ⟨C, hCeq⟩
  have hCocc : C ∈ occ F l := hCeq ▸ Finset.mem_singleton_self C
  rcases Finset.mem_filter.mp hCocc with ⟨hCF, hlC⟩
  have hCnt : IsNonTaut C := hF.1 C hCF
  have hlnC : l.neg ∉ C := hCnt l hlC
  set R := C.erase l
  set Ds := occ F l.neg
  set O := F.filter (fun H => l ∉ H ∧ l.neg ∉ H)
  let res : Clause V → Clause V := fun D => R ∪ D.erase l.neg
  have hDs_pos : 1 ≤ Ds.card := hF.no_pure (by omega)
  -- For each `D ∈ Ds`, witness `α` satisfying `F.erase D` falsifies `D` AND `R`!
  have hwit : ∀ D ∈ Ds, ∃ α : V → Bool, satCNF α (F.erase D) ∧
      (∀ m ∈ D, ¬ satLit α m) ∧ (∀ m ∈ R, ¬ satLit α m) ∧ α l.1 = l.2 := by
    intro D hD
    rcases Finset.mem_filter.mp hD with ⟨hDF, hlnD⟩
    rcases hF.2.2 D hDF with ⟨α, hα⟩
    have hα_nD : ∀ m ∈ D, ¬ satLit α m := fun m hmD hmα => hF.2.1 α fun H hHF =>
      if h : H = D then h ▸ ⟨m, hmD, hmα⟩ else hα H (Finset.mem_erase.mpr ⟨h, hHF⟩)
    have hαl : α l.1 = l.2 := by
      have := hα_nD l.neg hlnD; cases l with | mk v b => cases b <;> cases h : α v <;> simp_all [satLit, Lit.neg]
    let α' := Function.update α l.1 (!l.2)
    have hα'_nC : ∀ m ∈ C, ¬ satLit α' m := fun m hmC hmα' => by
      refine hF.2.1 α' fun H hHF => ?_
      by_cases hHC : H = C
      · exact hHC ▸ ⟨m, hmC, hmα'⟩
      · by_cases hlnH : l.neg ∈ H
        · exact ⟨l.neg, hlnH, by simp [α', satLit, Lit.neg]⟩
        · have hHD : H ≠ D := fun h => hlnH (h ▸ hlnD)
          have hlH : l ∉ H := fun h => hHC (Finset.mem_singleton.mp (hCeq ▸ Finset.mem_filter.mpr ⟨hHF, h⟩))
          rcases hα H (Finset.mem_erase.mpr ⟨hHD, hHF⟩) with ⟨q, hqH, hqα⟩
          have hqv : q.1 ≠ l.1 := fun h => by
            cases q with | mk qv qb => cases l with | mk lv lb =>
              dsimp at h; subst h; cases qb <;> cases lb <;> simp_all [Lit.neg]
          exact ⟨q, hqH, by simpa [α', satLit, Function.update_of_ne hqv] using hqα⟩
    have hα_nR : ∀ m ∈ R, ¬ satLit α m := fun m hmR hmα => by
      rcases Finset.mem_erase.mp hmR with ⟨hml, hmC⟩
      have hmv : m.1 ≠ l.1 := fun h => by
        cases m with | mk mv mb => cases l with | mk lv lb =>
          dsimp at h; subst h; cases mb <;> cases lb <;> simp_all [Lit.neg]
      exact hα'_nC m hmC (by simpa [α', satLit, Function.update_of_ne hmv] using hmα)
    exact ⟨α, hα, hα_nD, hα_nR, hαl⟩
  have hnt : ∀ D ∈ Ds, IsNonTaut (res D) := by
    intro D hD m hm hmn
    rcases hwit D hD with ⟨α, _, hαD, hαR, _⟩
    have hnf : ∀ q ∈ res D, ¬ satLit α q := fun q hq =>
      (Finset.mem_union.mp hq).elim (hαR q) fun h => hαD q (Finset.mem_of_mem_erase h)
    have h1 := hnf m hm; have h2 := hnf m.neg hmn
    cases m with | mk v b => cases b <;> cases h : α v <;> simp_all [satLit, Lit.neg]
  have hinj : Set.InjOn res (Ds : Set (Clause V)) := by
    intro D₁ hD₁ D₂ hD₂ heq
    by_contra hne
    rcases hwit D₁ hD₁ with ⟨α, hα, hαD₁, hαR, hαl⟩
    have hD₂F : D₂ ∈ F := (Finset.mem_filter.mp hD₂).1
    rcases hα D₂ (Finset.mem_erase.mpr ⟨Ne.symm hne, hD₂F⟩) with ⟨m, hmD₂, hmα⟩
    have hmln : m ≠ l.neg := fun h => by
      rw [h] at hmα; cases l with | mk v b => cases b <;> simp_all [satLit, Lit.neg]
    have hmres : m ∈ res D₁ := heq ▸ Finset.mem_union_right _ (Finset.mem_erase.mpr ⟨hmln, hmD₂⟩)
    rcases Finset.mem_union.mp hmres with h | h
    · exact hαR m h hmα
    · exact hαD₁ m (Finset.mem_of_mem_erase h) hmα
  have hdisj : Disjoint O (Ds.image res) := by
    rw [Finset.disjoint_left]; intro H hHO hHim
    rcases Finset.mem_image.mp hHim with ⟨D, hD, hDH⟩
    rcases hwit D hD with ⟨α, hα, hαD, hαR, _⟩
    rcases Finset.mem_filter.mp hHO with ⟨hHF, _, hlnH⟩
    have hHD : H ≠ D := fun h => hlnH (h ▸ (Finset.mem_filter.mp hD).2)
    rcases hα H (Finset.mem_erase.mpr ⟨hHD, hHF⟩) with ⟨m, hmH, hmα⟩
    rw [← hDH] at hmH
    rcases Finset.mem_union.mp hmH with h | h
    · exact hαR m h hmα
    · exact hαD m (Finset.mem_of_mem_erase h) hmα
  have hdp_eq : dpStepLit F l = O ∪ Ds.image res := by
    dsimp only [dpStepLit]; rw [hCeq, Finset.singleton_biUnion]
  have hdp_std : dpStep F l.1 = dpStepLit F l := by
    cases l with | mk v b =>
      cases b
      · rw [ldeg_flip (v, false)]; unfold dpStep dpStepLit
        dsimp only [Lit.neg, Bool.not_false]
        congr 1; apply Finset.filter_true_of_mem
        intro E hE; rcases Finset.mem_biUnion.mp hE with ⟨A, hA, hE'⟩
        rcases Finset.mem_image.mp hE' with ⟨B, hB, rfl⟩
        have hBC : B = C := Finset.mem_singleton.mp (by rw [← hCeq]; exact hB)
        rw [hBC, Finset.union_comm]
        simp only [decide_eq_true_eq]; exact hnt A hA
      · unfold dpStep dpStepLit; dsimp only [Lit.neg, Bool.not_true]
        congr 1; apply Finset.filter_true_of_mem
        intro E hE; rcases Finset.mem_biUnion.mp hE with ⟨A, hA, hE'⟩
        rcases Finset.mem_image.mp hE' with ⟨B, hB, rfl⟩
        have hAC : A = C := Finset.mem_singleton.mp (by rw [← hCeq]; exact hA)
        rw [hAC]; simp only [decide_eq_true_eq]; exact hnt B hB
  have hpart : F = insert C (O ∪ Ds) := by
    ext H; simp only [Finset.mem_insert, Finset.mem_union, Finset.mem_filter, O, Ds, occ]
    constructor
    · intro hHF
      by_cases hlH : l ∈ H
      · exact Or.inl (Finset.mem_singleton.mp (hCeq ▸ Finset.mem_filter.mpr ⟨hHF, hlH⟩))
      · by_cases hlnH : l.neg ∈ H
        · exact Or.inr (Or.inr ⟨hHF, hlnH⟩)
        · exact Or.inr (Or.inl ⟨hHF, hlH, hlnH⟩)
    · rintro (rfl | ⟨h, _⟩ | ⟨h, _⟩) <;> assumption
  have hC_not_OD : C ∉ O ∪ Ds := by
    simp only [Finset.mem_union, Finset.mem_filter, O, Ds, occ, hlC, hlnC, not_or, not_and]; tauto
  have hdisj_OD : Disjoint O Ds := by
    rw [Finset.disjoint_left]; intro H h1 h2; exact (Finset.mem_filter.mp h1).2.2 (Finset.mem_filter.mp h2).2
  have hcard : (dpStepLit F l).card + 1 = F.card := by
    rw [hdp_eq, Finset.card_union_of_disjoint hdisj, Finset.card_image_of_injOn hinj]
    conv_rhs => rw [hpart]
    rw [Finset.card_insert_of_notMem hC_not_OD, Finset.card_union_of_disjoint hdisj_OD]
  have hmu : IsMU (dpStepLit F l) := by
    refine ⟨?_, ?_, ?_⟩
    · intro H hH; rw [hdp_eq] at hH
      rcases Finset.mem_union.mp hH with hO | hI
      · exact hF.1 H (Finset.mem_filter.mp hO).1
      · rcases Finset.mem_image.mp hI with ⟨D, hD, rfl⟩; exact hnt D hD
    · intro β hβ
      by_cases hβR : satClause β R
      · rcases hβR with ⟨m, hmR, hmβ⟩
        have hmv : m.1 ≠ l.1 := fun h => by
          rcases Finset.mem_erase.mp hmR with ⟨hml, hmC⟩
          cases m with | mk mv mb => cases l with | mk lv lb =>
            dsimp at h; subst h; cases mb <;> cases lb <;> simp_all [Lit.neg]
        refine hF.2.1 (Function.update β l.1 (!l.2)) fun H hHF => ?_
        rw [hpart] at hHF
        rcases Finset.mem_insert.mp hHF with rfl | hOD
        · exact ⟨m, Finset.mem_of_mem_erase hmR, by simpa [satLit, Function.update_of_ne hmv] using hmβ⟩
        · rcases Finset.mem_union.mp hOD with hO | hD
          · rcases hβ H (hdp_eq ▸ Finset.mem_union_left _ hO) with ⟨q, hqH, hqβ⟩
            have hqv : q.1 ≠ l.1 := fun h => by
              have ⟨_, h1, h2⟩ := Finset.mem_filter.mp hO
              cases q with | mk qv qb => cases l with | mk lv lb =>
                dsimp at h; subst h; cases qb <;> cases lb <;> simp_all [Lit.neg]
            exact ⟨q, hqH, by simpa [satLit, Function.update_of_ne hqv] using hqβ⟩
          · exact ⟨l.neg, (Finset.mem_filter.mp hD).2, by simp [satLit, Lit.neg]⟩
      · refine hF.2.1 (Function.update β l.1 l.2) fun H hHF => ?_
        rw [hpart] at hHF
        rcases Finset.mem_insert.mp hHF with rfl | hOD
        · exact ⟨l, hlC, by simp [satLit]⟩
        · rcases Finset.mem_union.mp hOD with hO | hD
          · rcases hβ H (hdp_eq ▸ Finset.mem_union_left _ hO) with ⟨q, hqH, hqβ⟩
            have hqv : q.1 ≠ l.1 := fun h => by
              have ⟨_, h1, h2⟩ := Finset.mem_filter.mp hO
              cases q with | mk qv qb => cases l with | mk lv lb =>
                dsimp at h; subst h; cases qb <;> cases lb <;> simp_all [Lit.neg]
            exact ⟨q, hqH, by simpa [satLit, Function.update_of_ne hqv] using hqβ⟩
          · rcases hβ (res H) (hdp_eq ▸ Finset.mem_union_right _ (Finset.mem_image_of_mem _ hD)) with ⟨q, hqE, hqβ⟩
            rcases Finset.mem_union.mp hqE with hqR | hqD
            · exact absurd ⟨q, hqR, hqβ⟩ hβR
            · have hqH := Finset.mem_of_mem_erase hqD
              by_cases hqv : q.1 = l.1
              · have hql : q = l := by
                  have hne := (Finset.mem_erase.mp hqD).1
                  cases q with | mk qv qb => cases l with | mk lv lb =>
                    dsimp at hqv; subst hqv; cases qb <;> cases lb <;> simp_all [Lit.neg]
                exact ⟨q, hqH, by subst hql; simp [satLit]⟩
              · exact ⟨q, hqH, by simpa [satLit, Function.update_of_ne hqv] using hqβ⟩
    · intro K hK; rw [hdp_eq] at hK
      rcases Finset.mem_union.mp hK with hKO | hKI
      · rcases hF.2.2 K (Finset.mem_filter.mp hKO).1 with ⟨α, hα⟩
        refine ⟨α, fun H hH => ?_⟩
        rcases Finset.mem_erase.mp hH with ⟨hHK, hHdp⟩
        rw [hdp_eq] at hHdp
        rcases Finset.mem_union.mp hHdp with hHO | hHI
        · exact hα H (Finset.mem_erase.mpr ⟨hHK, (Finset.mem_filter.mp hHO).1⟩)
        · rcases Finset.mem_image.mp hHI with ⟨D, hD, rfl⟩
          by_cases hαl : α l.1 = l.2
          · have hDK : D ≠ K := fun h => (Finset.mem_filter.mp hKO).2.2 (h ▸ (Finset.mem_filter.mp hD).2)
            rcases hα D (Finset.mem_erase.mpr ⟨hDK, (Finset.mem_filter.mp hD).1⟩) with ⟨m, hmD, hmα⟩
            have hmln : m ≠ l.neg := fun h => by
              rw [h] at hmα; cases l with | mk v b => cases b <;> simp_all [satLit, Lit.neg]
            exact ⟨m, Finset.mem_union_right _ (Finset.mem_erase.mpr ⟨hmln, hmD⟩), hmα⟩
          · have hCK : C ≠ K := fun h => (Finset.mem_filter.mp hKO).2.1 (h ▸ hlC)
            rcases hα C (Finset.mem_erase.mpr ⟨hCK, hCF⟩) with ⟨m, hmC, hmα⟩
            have hml : m ≠ l := fun h => hαl (h ▸ hmα)
            exact ⟨m, Finset.mem_union_left _ (Finset.mem_erase.mpr ⟨hml, hmC⟩), hmα⟩
      · rcases Finset.mem_image.mp hKI with ⟨D, hD, rfl⟩
        rcases hwit D hD with ⟨α, hα, _, _, hαl⟩
        refine ⟨α, fun H hH => ?_⟩
        rcases Finset.mem_erase.mp hH with ⟨hHD, hHdp⟩
        rw [hdp_eq] at hHdp
        rcases Finset.mem_union.mp hHdp with hHO | hHI
        · have hne : H ≠ D := fun h => (Finset.mem_filter.mp hHO).2.2 (h ▸ (Finset.mem_filter.mp hD).2)
          exact hα H (Finset.mem_erase.mpr ⟨hne, (Finset.mem_filter.mp hHO).1⟩)
        · rcases Finset.mem_image.mp hHI with ⟨D', hD', rfl⟩
          have hne : D' ≠ D := fun h => hHD (by rw [h])
          rcases hα D' (Finset.mem_erase.mpr ⟨hne, (Finset.mem_filter.mp hD').1⟩) with ⟨m, hmD', hmα⟩
          have hmln : m ≠ l.neg := fun h => by
            rw [h] at hmα; cases l with | mk v b => cases b <;> simp_all [satLit, Lit.neg]
          exact ⟨m, Finset.mem_union_right _ (Finset.mem_erase.mpr ⟨hmln, hmD'⟩), hmα⟩
  have hvars : varsOf (dpStepLit F l) = (varsOf F).erase l.1 := by
    ext w
    simp only [varsOf, hdp_eq, Finset.mem_biUnion, Finset.mem_union, Finset.mem_image, Finset.mem_erase]
    constructor
    · rintro ⟨H, hHO | ⟨D, hD, rfl⟩, q, hqH, rfl⟩
      · have ⟨hHF, h1, h2⟩ := Finset.mem_filter.mp hHO
        refine ⟨fun h => ?_, H, hHF, q, hqH, rfl⟩
        cases q with | mk qv qb => cases l with | mk lv lb =>
          dsimp at h; subst h; cases qb <;> cases lb <;> simp_all [Lit.neg]
      · rcases Finset.mem_union.mp hqH with hqR | hqD
        · rcases Finset.mem_erase.mp hqR with ⟨hql, hqC⟩
          refine ⟨fun h => ?_, C, hCF, q, hqC, rfl⟩
          cases q with | mk qv qb => cases l with | mk lv lb =>
            dsimp at h; subst h; cases qb <;> cases lb <;> simp_all [Lit.neg]
        · rcases Finset.mem_erase.mp hqD with ⟨hqln, hqD'⟩
          rcases Finset.mem_filter.mp hD with ⟨hDF, hlnD⟩
          have hDnt := hF.1 D hDF l.neg hlnD
          refine ⟨fun h => ?_, D, hDF, q, hqD', rfl⟩
          cases q with | mk qv qb => cases l with | mk lv lb =>
            dsimp at h; subst h; cases qb <;> cases lb <;> simp_all [Lit.neg]
    · rintro ⟨hwl, H, hHF, q, hqH, rfl⟩
      rw [hpart] at hHF
      rcases Finset.mem_insert.mp hHF with rfl | hOD
      · rcases Finset.card_pos.mp hDs_pos with ⟨D, hD⟩
        exact ⟨res D, Or.inr ⟨D, hD, rfl⟩, q, Finset.mem_union_left _ (Finset.mem_erase.mpr ⟨fun h => hwl (congrArg Prod.fst h), hqH⟩), rfl⟩
      · rcases Finset.mem_union.mp hOD with hO | hD
        · exact ⟨H, Or.inl hO, q, hqH, rfl⟩
        · exact ⟨res H, Or.inr ⟨H, hD, rfl⟩, q, Finset.mem_union_right _ (Finset.mem_erase.mpr ⟨fun h => hwl (by rw [h]; rfl), hqH⟩), rfl⟩
  exact ⟨C, hCeq, hDs_pos, hnt, hinj, hdisj, hdp_eq, hdp_std, hmu, hcard, hvars⟩

/-- **Lemma 2 (`PROOF.md` §2):** Every singular DP-reduction strictly decreases `|C_s(F)|`. -/
lemma lemma2_singClauses_drop {F : Finset (Clause V)} (hF : IsMU F) {v : V} (hv : v ∈ varSing F) :
    IsMU (dpStep F v) ∧ (singClauses (dpStep F v)).card + 1 ≤ (singClauses F).card := by
  have hmin : min (ldeg F (v, true)) (ldeg F (v, false)) = 1 := (Finset.mem_filter.mp hv).2
  have hl_ex : ∃ l : Lit V, l.1 = v ∧ ldeg F l = 1 := by
    by_cases h : ldeg F (v, true) = 1
    · exact ⟨(v, true), rfl, h⟩
    · exact ⟨(v, false), rfl, by omega⟩
  rcases hl_ex with ⟨l, rfl, hl1⟩
  rcases lemma1_sdp_structure hF hl1 with ⟨C, hCeq, hDs_pos, _, hinj, hdisj, hdp_eq, hdp_std, hmu, _, _⟩
  rw [hdp_std]
  refine ⟨hmu, ?_⟩
  set R := C.erase l
  set Ds := occ F l.neg
  set O := F.filter (fun H => l ∉ H ∧ l.neg ∉ H)
  let res : Clause V → Clause V := fun D => R ∪ D.erase l.neg
  have hCocc : C ∈ occ F l := hCeq ▸ Finset.mem_singleton_self C
  rcases Finset.mem_filter.mp hCocc with ⟨hCF, hlC⟩
  have hC_sing : C ∈ singClauses F := Finset.mem_filter.mpr ⟨hCF, l, hlC, hl1⟩
  -- For any `m` not in `R` with `m.1 ≠ l.1`, `ldeg (dpStepLit F l) m = ldeg F m`.
  have hldeg_notR : ∀ m : Lit V, m ∉ R → m.1 ≠ l.1 → ldeg (dpStepLit F l) m = ldeg F m := by
    intro m hmR hmv
    have hmC : m ∉ C := fun h => hmR (Finset.mem_erase.mpr ⟨fun e => hmv (congrArg Prod.fst e), h⟩)
    have hmln : m ≠ l.neg := fun e => hmv (by rw [e]; rfl)
    have hlhs : occ (dpStepLit F l) m = occ O m ∪ (occ Ds m).image res := by
      ext H; simp only [occ, hdp_eq, Finset.mem_filter, Finset.mem_union, Finset.mem_image]
      constructor
      · rintro ⟨hO | ⟨D, hD, rfl⟩, hmH⟩
        · exact Or.inl ⟨hO, hmH⟩
        · rcases Finset.mem_union.mp hmH with h | h
          · exact absurd h hmR
          · exact Or.inr ⟨D, ⟨hD, Finset.mem_of_mem_erase h⟩, rfl⟩
      · rintro (⟨hO, hmH⟩ | ⟨D, ⟨hD, hmD⟩, rfl⟩)
        · exact ⟨Or.inl hO, hmH⟩
        · exact ⟨Or.inr ⟨D, hD, rfl⟩, Finset.mem_union_right _ (Finset.mem_erase.mpr ⟨hmln, hmD⟩)⟩
    have hrhs : occ F m = occ O m ∪ occ Ds m := by
      ext H; simp only [occ, O, Ds, Finset.mem_filter, Finset.mem_union]
      constructor
      · rintro ⟨hHF, hmH⟩
        have hlH : l ∉ H := fun h => by
          have hHocc : H ∈ occ F l := Finset.mem_filter.mpr ⟨hHF, h⟩
          exact hmC ((Finset.mem_singleton.mp (by rw [← hCeq]; exact hHocc)) ▸ hmH)
        by_cases hlnH : l.neg ∈ H
        · exact Or.inr ⟨⟨hHF, hlnH⟩, hmH⟩
        · exact Or.inl ⟨⟨hHF, hlH, hlnH⟩, hmH⟩
      · rintro (⟨⟨hHF, _⟩, hmH⟩ | ⟨⟨hHF, _⟩, hmH⟩) <;> exact ⟨hHF, hmH⟩
    have hd1 : Disjoint (occ O m) ((occ Ds m).image res) :=
      hdisj.mono (Finset.filter_subset _ _) (Finset.image_subset_image (Finset.filter_subset _ _))
    have hd2 : Disjoint (occ O m) (occ Ds m) := by
      rw [Finset.disjoint_left]; intro H h1 h2
      exact (Finset.mem_filter.mp (Finset.mem_filter.mp h1).1).2.2 (Finset.mem_filter.mp (Finset.mem_filter.mp h2).1).2
    have hi1 : Set.InjOn res ((occ Ds m) : Set (Clause V)) :=
      hinj.mono (Finset.coe_subset.mpr (Finset.filter_subset _ _))
    unfold ldeg
    rw [hlhs, hrhs, Finset.card_union_of_disjoint hd1, Finset.card_union_of_disjoint hd2,
        Finset.card_image_of_injOn hi1]
  -- For `m ∈ R`, `m ∈ res D` for every `D ∈ Ds`, so `ldeg (dpStepLit F l) m = (occ O m).card + Ds.card`
  -- and `ldeg F m ≥ (occ O m).card + 1`.
  have hldeg_R : ∀ m : Lit V, m ∈ R →
      ldeg (dpStepLit F l) m = (occ O m).card + Ds.card ∧ (occ O m).card + 1 ≤ ldeg F m := by
    intro m hmR
    have hlhs : occ (dpStepLit F l) m = occ O m ∪ Ds.image res := by
      ext H; simp only [occ, hdp_eq, Finset.mem_filter, Finset.mem_union, Finset.mem_image]
      constructor
      · rintro ⟨hO | ⟨D, hD, rfl⟩, hmH⟩
        · exact Or.inl ⟨hO, hmH⟩
        · exact Or.inr ⟨D, hD, rfl⟩
      · rintro (⟨hO, hmH⟩ | ⟨D, hD, rfl⟩)
        · exact ⟨Or.inl hO, hmH⟩
        · exact ⟨Or.inr ⟨D, hD, rfl⟩, Finset.mem_union_left _ hmR⟩
    have hsub : insert C (occ O m) ⊆ occ F m := by
      intro H hH
      rcases Finset.mem_insert.mp hH with rfl | hO
      · exact Finset.mem_filter.mpr ⟨hCF, Finset.mem_of_mem_erase hmR⟩
      · exact Finset.mem_filter.mpr ⟨(Finset.mem_filter.mp (Finset.mem_filter.mp hO).1).1, (Finset.mem_filter.mp hO).2⟩
    have hCnot : C ∉ occ O m := fun h => (Finset.mem_filter.mp (Finset.mem_filter.mp h).1).2.1 hlC
    have hd1 : Disjoint (occ O m) (Ds.image res) := hdisj.mono_left (Finset.filter_subset _ _)
    refine ⟨?_, ?_⟩
    · unfold ldeg; rw [hlhs, Finset.card_union_of_disjoint hd1, Finset.card_image_of_injOn hinj]
    · have := Finset.card_le_card hsub; rwa [Finset.card_insert_of_notMem hCnot] at this
  have hmv_ne : ∀ H ∈ dpStepLit F l, ∀ m ∈ H, m.1 ≠ l.1 := by
    intro H hH m hmH
    have hCnt := hF.1 C hCF l hlC
    rw [hdp_eq] at hH
    rcases Finset.mem_union.mp hH with hO | hI
    · have ⟨_, h1, h2⟩ := Finset.mem_filter.mp hO
      intro h; cases m with | mk mv mb => cases l with | mk lv lb =>
        dsimp at h; subst h; cases mb <;> cases lb <;> simp_all [Lit.neg]
    · rcases Finset.mem_image.mp hI with ⟨D, hD, rfl⟩
      rcases Finset.mem_union.mp hmH with hR | hD'
      · have ⟨h1, h2⟩ := Finset.mem_erase.mp hR
        intro h; cases m with | mk mv mb => cases l with | mk lv lb =>
          dsimp at h; subst h; cases mb <;> cases lb <;> simp_all [Lit.neg]
      · have ⟨h1, h2⟩ := Finset.mem_erase.mp hD'
        have ⟨hDF, hlnD⟩ := Finset.mem_filter.mp hD
        have hDnt := hF.1 D hDF l.neg hlnD
        intro h; cases m with | mk mv mb => cases l with | mk lv lb =>
          dsimp at h; subst h; cases mb <;> cases lb <;> simp_all [Lit.neg]
  by_cases ht1 : Ds.card = 1
  · -- Case 1: `t = 1` (`1`-singular). Both `C` and `D₁` are in `singClauses F`, and `singClauses F' ∩ O ⊆ singClauses F ∩ O`.
    rcases Finset.card_eq_one.mp ht1 with ⟨D₁, hD₁eq⟩
    have hD₁occ : D₁ ∈ Ds := hD₁eq ▸ Finset.mem_singleton_self D₁
    rcases Finset.mem_filter.mp hD₁occ with ⟨hD₁F, hlnD₁⟩
    have hD₁_sing : D₁ ∈ singClauses F := Finset.mem_filter.mpr ⟨hD₁F, l.neg, hlnD₁, ht1⟩
    have hCD₁ : C ≠ D₁ := fun h => hF.1 C hCF l hlC (h ▸ hlnD₁)
    have hsub : singClauses (dpStepLit F l) ⊆ insert (res D₁) ((singClauses F).erase C |>.erase D₁) := by
      intro K hK
      rcases Finset.mem_filter.mp hK with ⟨hKdp, m, hmK, hm1⟩
      rw [hdp_eq] at hKdp
      rcases Finset.mem_union.mp hKdp with hKO | hKI
      · apply Finset.mem_insert_of_mem
        have hKD₁ : K ≠ D₁ := fun h => (Finset.mem_filter.mp hKO).2.2 (h ▸ hlnD₁)
        have hKC : K ≠ C := fun h => (Finset.mem_filter.mp hKO).2.1 (h ▸ hlC)
        refine Finset.mem_erase.mpr ⟨hKD₁, Finset.mem_erase.mpr ⟨hKC, Finset.mem_filter.mpr ⟨(Finset.mem_filter.mp hKO).1, m, hmK, ?_⟩⟩⟩
        by_cases hmR : m ∈ R
        · have ⟨h1, _⟩ := hldeg_R m hmR
          have hposO : 1 ≤ (occ O m).card := Finset.card_pos.mpr ⟨K, Finset.mem_filter.mpr ⟨hKO, hmK⟩⟩
          omega
        · rw [← hldeg_notR m hmR (hmv_ne K (hdp_eq ▸ Finset.mem_union_left _ hKO) m hmK)]; exact hm1
      · rcases Finset.mem_image.mp hKI with ⟨D, hD, rfl⟩
        have hDeq : D = D₁ := Finset.mem_singleton.mp (by rw [← hD₁eq]; exact hD)
        subst hDeq; exact Finset.mem_insert_self _ _
    have hle := Finset.card_le_card hsub
    have hins := Finset.card_insert_le (res D₁) (((singClauses F).erase C).erase D₁)
    have hD₁_in : D₁ ∈ (singClauses F).erase C := Finset.mem_erase.mpr ⟨Ne.symm hCD₁, hD₁_sing⟩
    rw [Finset.card_erase_of_mem hD₁_in, Finset.card_erase_of_mem hC_sing] at hins
    have hge2 : 2 ≤ (singClauses F).card := by
      have := Finset.card_le_card (show ({C, D₁} : Finset (Clause V)) ⊆ singClauses F by
        intro X hX; rcases Finset.mem_insert.mp hX with rfl | h
        · exact hC_sing
        · exact Finset.mem_singleton.mp h ▸ hD₁_sing)
      rwa [Finset.card_pair hCD₁] at this
    omega
  · -- Case 2: `t ≥ 2`. Map `O` by `id` and `res D ↦ D` injectively into `(singClauses F).erase C`.
    have ht2 : 2 ≤ Ds.card := by omega
    have hsub : singClauses (dpStepLit F l) ⊆
        (O ∩ (singClauses F).erase C) ∪ (Ds ∩ (singClauses F).erase C).image res := by
      intro K hK
      rcases Finset.mem_filter.mp hK with ⟨hKdp, m, hmK, hm1⟩
      have hm_notR : m ∉ R := fun hmR => by have ⟨h1, _⟩ := hldeg_R m hmR; omega
      have hmf1 : ldeg F m = 1 := (hldeg_notR m hm_notR (hmv_ne K hKdp m hmK)).symm.trans hm1
      rw [hdp_eq] at hKdp
      rcases Finset.mem_union.mp hKdp with hKO | hKI
      · apply Finset.mem_union_left
        have hKC : K ≠ C := fun h => (Finset.mem_filter.mp hKO).2.1 (h ▸ hlC)
        exact Finset.mem_inter.mpr ⟨hKO, Finset.mem_erase.mpr ⟨hKC, Finset.mem_filter.mpr ⟨(Finset.mem_filter.mp hKO).1, m, hmK, hmf1⟩⟩⟩
      · apply Finset.mem_union_right
        rcases Finset.mem_image.mp hKI with ⟨D, hD, rfl⟩
        have hmD : m ∈ D := by
          rcases Finset.mem_union.mp hmK with h | h
          · exact absurd h hm_notR
          · exact Finset.mem_of_mem_erase h
        have hDC : D ≠ C := fun h => hF.1 C hCF l hlC (h ▸ (Finset.mem_filter.mp hD).2)
        exact Finset.mem_image_of_mem _ (Finset.mem_inter.mpr ⟨hD, Finset.mem_erase.mpr ⟨hDC, Finset.mem_filter.mpr ⟨(Finset.mem_filter.mp hD).1, m, hmD, hmf1⟩⟩⟩)
    have h1 := Finset.card_le_card hsub
    have h2 := Finset.card_union_le (O ∩ (singClauses F).erase C) ((Ds ∩ (singClauses F).erase C).image res)
    have h3 : ((Ds ∩ (singClauses F).erase C).image res).card ≤ (Ds ∩ (singClauses F).erase C).card :=
      Finset.card_image_le
    have hdisj2 : Disjoint (O ∩ (singClauses F).erase C) (Ds ∩ (singClauses F).erase C) := by
      rw [Finset.disjoint_left]; intro H ha hb
      exact (Finset.mem_filter.mp (Finset.mem_inter.mp ha).1).2.2 (Finset.mem_filter.mp (Finset.mem_inter.mp hb).1).2
    have h4 : (O ∩ (singClauses F).erase C) ∪ (Ds ∩ (singClauses F).erase C) ⊆ (singClauses F).erase C :=
      Finset.union_subset Finset.inter_subset_right Finset.inter_subset_right
    have h5 := Finset.card_le_card h4
    rw [Finset.card_union_of_disjoint hdisj2, Finset.card_erase_of_mem hC_sing] at h5
    have hpos : 1 ≤ (singClauses F).card := Finset.card_pos.mpr ⟨C, hC_sing⟩
    omega

/-- **Main Theorem (`PROOF.md` §1, Kullmann–Zhao `arXiv:1202.2600v5` §6 Conj. 1(b)):**
    For every `F ∈ MU` and every singular DP-reduction sequence `vs` from `F`,
    `vs.length ≤ |C_s(F)| ≤ 2 |var_{1s}(F)| + |var_s(F) \ var_{1s}(F)| ≤ 2 |var_s(F)|`. -/
theorem theorem_varsing_ge_half_singind {F : Finset (Clause V)} (hF : IsMU F) :
    (∀ vs : List V, IsSingDPSeq F vs → vs.length ≤ (singClauses F).card) ∧
    (singClauses F).card ≤ 2 * (var1Sing F).card + (varSing F \ var1Sing F).card ∧
    (singClauses F).card ≤ 2 * (varSing F).card ∧
    (∀ vs : List V, IsSingDPSeq F vs → vs.length ≤ 2 * (varSing F).card) := by
  have hlen : ∀ (vs : List V) (G : Finset (Clause V)), IsMU G → IsSingDPSeq G vs →
      vs.length ≤ (singClauses G).card := by
    intro vs; induction vs with
    | nil => intro _ _ _; exact Nat.zero_le _
    | cons v rest ih =>
      intro G hG hseq
      cases hseq with
      | cons hv hrest =>
        have ⟨hmu', hdrop⟩ := lemma2_singClauses_drop hG hv
        have := ih (dpStep G v) hmu' hrest
        simp only [List.length_cons]; omega
  have hcs : (singClauses F).card ≤ 2 * (var1Sing F).card + (varSing F \ var1Sing F).card := by
    have hcov : singClauses F ⊆
        (var1Sing F).biUnion (fun v => occ F (v, true) ∪ occ F (v, false)) ∪
        (varSing F \ var1Sing F).biUnion (fun v =>
          if ldeg F (v, true) = 1 then occ F (v, true) else occ F (v, false)) := by
      intro C hC
      rcases Finset.mem_filter.mp hC with ⟨hCF, ⟨v, b⟩, hvbC, hvb1⟩
      have hv_var : v ∈ varsOf F := Finset.mem_biUnion.mpr ⟨C, hCF, Finset.mem_image.mpr ⟨(v, b), hvbC, rfl⟩⟩
      have hother_pos : 1 ≤ ldeg F (v, !b) := hF.no_pure (l := (v, b)) (by omega)
      have hv_s : v ∈ varSing F := Finset.mem_filter.mpr ⟨hv_var, by cases b <;> simp only [Bool.not_false, Bool.not_true] at hother_pos <;> omega⟩
      by_cases h1s : v ∈ var1Sing F
      · apply Finset.mem_union_left; refine Finset.mem_biUnion.mpr ⟨v, h1s, ?_⟩
        cases b
        · exact Finset.mem_union_right _ (Finset.mem_filter.mpr ⟨hCF, hvbC⟩)
        · exact Finset.mem_union_left _ (Finset.mem_filter.mpr ⟨hCF, hvbC⟩)
      · apply Finset.mem_union_right; refine Finset.mem_biUnion.mpr ⟨v, Finset.mem_sdiff.mpr ⟨hv_s, h1s⟩, ?_⟩
        cases b
        · have htne : ldeg F (v, true) ≠ 1 := fun ht => h1s (Finset.mem_filter.mpr ⟨hv_var, ht, hvb1⟩)
          simp only [htne, ↓reduceIte]; exact Finset.mem_filter.mpr ⟨hCF, hvbC⟩
        · simp only [hvb1, ↓reduceIte]; exact Finset.mem_filter.mpr ⟨hCF, hvbC⟩
    have h1 := Finset.card_le_card hcov
    have h2 := Finset.card_union_le ((var1Sing F).biUnion fun v => occ F (v, true) ∪ occ F (v, false))
      ((varSing F \ var1Sing F).biUnion fun v => if ldeg F (v, true) = 1 then occ F (v, true) else occ F (v, false))
    have h3 : ((var1Sing F).biUnion fun v => occ F (v, true) ∪ occ F (v, false)).card ≤
        2 * (var1Sing F).card := by
      calc _ ≤ ∑ v ∈ var1Sing F, (occ F (v, true) ∪ occ F (v, false)).card := Finset.card_biUnion_le
        _ ≤ ∑ _v ∈ var1Sing F, 2 := Finset.sum_le_sum fun v hv => by
            have ⟨_, ht, hf⟩ := Finset.mem_filter.mp hv
            have := Finset.card_union_le (occ F (v, true)) (occ F (v, false))
            unfold ldeg at ht hf; omega
        _ = 2 * (var1Sing F).card := by simp [mul_comm]
    have h4 : ((varSing F \ var1Sing F).biUnion fun v =>
        if ldeg F (v, true) = 1 then occ F (v, true) else occ F (v, false)).card ≤
        (varSing F \ var1Sing F).card := by
      calc _ ≤ ∑ v ∈ varSing F \ var1Sing F,
              (if ldeg F (v, true) = 1 then occ F (v, true) else occ F (v, false)).card := Finset.card_biUnion_le
        _ ≤ ∑ _v ∈ varSing F \ var1Sing F, 1 := Finset.sum_le_sum fun v hv => by
            have hvs := (Finset.mem_filter.mp (Finset.mem_sdiff.mp hv).1).2
            split_ifs with ht <;> unfold ldeg at hvs ht <;> omega
        _ = (varSing F \ var1Sing F).card := by simp
    omega
  have hsub1 : var1Sing F ⊆ varSing F := fun v hv => by
    rcases Finset.mem_filter.mp hv with ⟨h1, h2, h3⟩
    exact Finset.mem_filter.mpr ⟨h1, by omega⟩
  have hle2 : 2 * (var1Sing F).card + (varSing F \ var1Sing F).card ≤ 2 * (varSing F).card := by
    have := Finset.card_sdiff_add_card_eq_card hsub1; omega
  exact ⟨fun vs hs => hlen vs F hF hs, hcs, hcs.trans hle2, fun vs hs => (hlen vs F hF hs).trans (hcs.trans hle2)⟩

/-- Exact `k = 2` equality witness (`PROOF.md` §3): `F ∈ UHIT_{δ=2}` (`c = 6, n = 4, δ = 2`)
    with `|var_s(F)| = 1` (`var_s(F) = {3}`) and maximal singular DP-reduction sequence `[3, 2]`
    of length `2` reaching nonsingular `A₂` (`var_s(A₂) = ∅`). -/
def witEq : Finset (Clause (Fin 4)) :=
  { {(0, true), (1, true), (2, false)},
    {(0, true), (1, false), (2, false)},
    {(0, true), (2, true), (3, false)},
    {(0, true), (2, true), (3, true)},
    {(0, false), (1, true)},
    {(0, false), (1, false)} }

theorem theorem_exact_equality_k2 :
    IsMU witEq ∧
    witEq.card = 6 ∧
    (varsOf witEq).card = 4 ∧
    (varSing witEq).card = 1 ∧
    IsSingDPSeq witEq [3, 2] ∧
    varSing (dpStep (dpStep witEq 3) 2) = ∅ := by
  have hmu : IsMU witEq := by
    refine ⟨?_, fun α hα => ?_, ?_⟩
    · intro C hC l hl; simp only [witEq, Finset.mem_insert, Finset.mem_singleton] at hC
      rcases hC with rfl | rfl | rfl | rfl | rfl | rfl <;>
        (simp only [Finset.mem_insert, Finset.mem_singleton] at hl; rcases hl with rfl | rfl | rfl <;> decide)
    · have h0 := hα {(0, false), (1, true)} (by decide)
      have h1 := hα {(0, false), (1, false)} (by decide)
      have h2 := hα {(0, true), (1, true), (2, false)} (by decide)
      have h3 := hα {(0, true), (1, false), (2, false)} (by decide)
      have h4 := hα {(0, true), (2, true), (3, false)} (by decide)
      have h5 := hα {(0, true), (2, true), (3, true)} (by decide)
      simp only [satClause, satLit, Finset.mem_insert, Finset.mem_singleton, exists_eq_or_imp,
        exists_eq_left] at h0 h1 h2 h3 h4 h5
      cases e0 : α 0 <;> cases e1 : α 1 <;> cases e2 : α 2 <;> cases e3 : α 3 <;>
        simp [e0, e1, e2, e3] at h0 h1 h2 h3 h4 h5
    · intro C hC
      simp only [witEq, Finset.mem_insert, Finset.mem_singleton] at hC
      rcases hC with rfl | rfl | rfl | rfl | rfl | rfl
      · exact ⟨fun i => match i with | 0 => false | 1 => false | 2 => true | 3 => true, fun H hH => by simp only [Finset.mem_erase, witEq, Finset.mem_insert, Finset.mem_singleton] at hH; rcases hH with ⟨hne, rfl | rfl | rfl | rfl | rfl | rfl⟩ <;> first | exact (hne rfl).elim | simp [satClause, satLit]⟩
      · exact ⟨fun i => match i with | 0 => false | 1 => true | 2 => true | 3 => true, fun H hH => by simp only [Finset.mem_erase, witEq, Finset.mem_insert, Finset.mem_singleton] at hH; rcases hH with ⟨hne, rfl | rfl | rfl | rfl | rfl | rfl⟩ <;> first | exact (hne rfl).elim | simp [satClause, satLit]⟩
      · exact ⟨fun i => match i with | 0 => false | 1 => true | 2 => false | 3 => true, fun H hH => by simp only [Finset.mem_erase, witEq, Finset.mem_insert, Finset.mem_singleton] at hH; rcases hH with ⟨hne, rfl | rfl | rfl | rfl | rfl | rfl⟩ <;> first | exact (hne rfl).elim | simp [satClause, satLit]⟩
      · exact ⟨fun i => match i with | 0 => false | 1 => true | 2 => false | 3 => false, fun H hH => by simp only [Finset.mem_erase, witEq, Finset.mem_insert, Finset.mem_singleton] at hH; rcases hH with ⟨hne, rfl | rfl | rfl | rfl | rfl | rfl⟩ <;> first | exact (hne rfl).elim | simp [satClause, satLit]⟩
      · exact ⟨fun i => match i with | 0 => true | 1 => false | 2 => false | 3 => false, fun H hH => by simp only [Finset.mem_erase, witEq, Finset.mem_insert, Finset.mem_singleton] at hH; rcases hH with ⟨hne, rfl | rfl | rfl | rfl | rfl | rfl⟩ <;> first | exact (hne rfl).elim | simp [satClause, satLit]⟩
      · exact ⟨fun i => match i with | 0 => true | 1 => true | 2 => false | 3 => false, fun H hH => by simp only [Finset.mem_erase, witEq, Finset.mem_insert, Finset.mem_singleton] at hH; rcases hH with ⟨hne, rfl | rfl | rfl | rfl | rfl | rfl⟩ <;> first | exact (hne rfl).elim | simp [satClause, satLit]⟩
  have hdp1 : dpStep witEq 3 = dpStepLit witEq (3, true) :=
    (lemma1_sdp_structure hmu (l := (3, true)) (by decide)).choose_spec.2.2.2.2.2.2.1
  have hmu1 : IsMU (dpStep witEq 3) := (lemma2_singClauses_drop hmu (v := 3) (by decide)).1
  have hvs1 : (2 : Fin 4) ∈ varSing (dpStep witEq 3) := by rw [hdp1]; decide
  have hl2 : ldeg (dpStep witEq 3) (2, true) = 1 := by rw [hdp1]; decide
  have hdp2 : dpStep (dpStep witEq 3) 2 = dpStepLit (dpStepLit witEq (3, true)) (2, true) := by
    rw [(lemma1_sdp_structure hmu1 (l := (2, true)) hl2).choose_spec.2.2.2.2.2.2.1, hdp1]
  have hvs2 : varSing (dpStep (dpStep witEq 3) 2) = ∅ := by rw [hdp2]; decide
  exact ⟨hmu, by decide, by decide, by decide,
    IsSingDPSeq.cons (by decide) (IsSingDPSeq.cons hvs1 (IsSingDPSeq.nil _)), hvs2⟩

end OpenMath.Kullmann12022600VarsingSingind
