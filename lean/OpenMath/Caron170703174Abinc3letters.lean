import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Prod
import Mathlib.Tactic

/-!
# Three Letters Are Strictly Optimal for `A · (B ∩ C)` (General Complete DFAs)

Formalization of Theorem 1 of `targets/caron-1707.03174-abinc-3letters/PROOF.md` (Report `#460`),
answering the alphabet-optimality question in Section 6 (`Conclusion`, `arxiv.tex` L2102–2104) for
`A · (B ∩ C)` (Theorem at L1377) of Pascal Caron, Jean-Gabriel Luque, and Bruno Patrou,
*"State complexity of catenation combined with boolean operations"*, `arXiv:1707.03174v1`
(CAI 2017 / *Theor. Comput. Sci.* 800:15–30, 2019, `doi:10.1016/j.tcs.2019.10.013`).

## Main Theorem (`theorem1_three_letters_necessary_abinc`)

For **every** finite alphabet `Alph` with `Fintype.card Alph ≤ 2`, **every** `m, n, p : ℕ` with
`2 ≤ m`, `2 ≤ n`, `2 ≤ p` (no `gcd` restriction!), and **every** triple of complete DFAs
`A` on `Fin m`, `B` on `Fin n`, `C` on `Fin p` over `Alph` (arbitrary initial states, arbitrary
accepting sets, and **no** Brzozowski restriction):

there exists a complete DFA `M` on a finite type `Q` recognizing `L(A) · (L(B) ∩ L(C))` with
`Fintype.card Q < (m - 1) * 2 ^ (n * p) + 2 ^ (n * p - 1)` (the exact operational state complexity
`U(m, n, p)` for `m, n, p ≥ 3`). Combined with Caron–Luque–Patrou's 3-letter witness attaining
`U(m, n, p)` for all `m, n, p ≥ 3`, alphabet size `3` is strictly optimal even among arbitrary
complete DFAs.
-/

namespace OpenMath.Caron170703174Abinc3letters

/-- A complete deterministic finite automaton over alphabet `Alph` with state type `Q`. -/
structure DFA (Q Alph : Type*) where
  delta : Q → Alph → Q
  start : Q
  accept : Q → Prop

/-- Extended transition function `δ*(q, w)`. -/
def DFA.run {Q Alph : Type*} (M : DFA Q Alph) : Q → List Alph → Q
  | q, [] => q
  | q, σ :: w => M.run (M.delta q σ) w

/-- Language accepted by `M`. -/
def DFA.accepts {Q Alph : Type*} (M : DFA Q Alph) (w : List Alph) : Prop :=
  M.accept (M.run M.start w)

/-- Language `L_A · (L_B ∩ L_C)`. -/
def langABInC {Alph : Type*} (LA LB LC : List Alph → Prop) (w : List Alph) : Prop :=
  ∃ u v : List Alph, u ++ v = w ∧ LA u ∧ LB v ∧ LC v

lemma DFA.run_append {Q Alph : Type*} (M : DFA Q Alph) (q : Q) (u v : List Alph) :
    M.run q (u ++ v) = M.run (M.run q u) v := by
  induction u generalizing q with
  | nil => rfl
  | cons σ u ih => exact ih (M.delta q σ)

/-- **Main Theorem 1 (`PROOF.md`):** For `|Alph| ≤ 2`, `m, n, p ≥ 2`, and ANY complete DFAs
    `A` (`m` states), `B` (`n` states), `C` (`p` states), there exists a complete DFA recognizing
    `L(A) · (L(B) ∩ L(C))` with strictly fewer than `(m - 1) * 2^(np) + 2^(np - 1)` states. -/
theorem theorem1_three_letters_necessary_abinc {Alph : Type*} [Fintype Alph] [DecidableEq Alph]
    (hAlph : Fintype.card Alph ≤ 2) {m n p : ℕ} (hm : 2 ≤ m) (hn : 2 ≤ n) (hp : 2 ≤ p)
    (A : DFA (Fin m) Alph) (B : DFA (Fin n) Alph) (C : DFA (Fin p) Alph) :
    ∃ (Q : Type) (_ : Fintype Q) (M : DFA Q Alph),
      Fintype.card Q < (m - 1) * 2 ^ (n * p) + 2 ^ (n * p - 1) ∧
      ∀ w, M.accepts w ↔ langABInC A.accepts B.accepts C.accepts w := by
  classical
  let N := n * p
  have hN4 : 4 ≤ N := Nat.mul_le_mul hn hp
  have h2N_eq : 2 ^ N = 2 * 2 ^ (N - 1) := by
    conv_lhs => rw [show N = (N - 1) + 1 by omega, pow_succ, mul_comm]
  have h2N1_pos : 1 ≤ 2 ^ (N - 1) := Nat.one_le_two_pow
  let FA : Finset (Fin m) := Finset.univ.filter fun i => A.accept i
  let FBC : Finset (Fin n × Fin p) := Finset.univ.filter fun x => B.accept x.1 ∧ C.accept x.2
  let x₀ : Fin n × Fin p := (B.start, C.start)
  let stepBC : Fin n × Fin p → Alph → Fin n × Fin p := fun x σ => (B.delta x.1 σ, C.delta x.2 σ)
  -- Degenerate case: `FA = ∅` or `FBC = ∅` → empty language, 1 state.
  by_cases hdeg : FA = ∅ ∨ FBC = ∅
  · refine ⟨Unit, inferInstance, ⟨fun _ _ => (), (), fun _ => False⟩, by
      have h1 : 1 ≤ 2 ^ N := Nat.one_le_two_pow
      have h2 : m - 1 ≤ (m - 1) * 2 ^ N := Nat.le_mul_of_pos_right _ h1
      simp only [Fintype.card_unit]; dsimp only [N] at h2 h2N1_pos; omega, fun w => ?_⟩
    refine ⟨False.elim, fun ⟨u, v, _, ha, hb, hc⟩ => hdeg.elim (fun h => ?_) (fun h => ?_)⟩
    · exact Finset.notMem_empty (A.run A.start u) (h ▸ Finset.mem_filter.mpr ⟨Finset.mem_univ _, ha⟩)
    · exact Finset.notMem_empty (B.run B.start v, C.run C.start v) (h ▸ Finset.mem_filter.mpr ⟨Finset.mem_univ _, hb, hc⟩)
  push Not at hdeg
  rcases hdeg with ⟨hFAne, hFBCne⟩
  let St : Finset (Fin m × Finset (Fin n × Fin p)) :=
    Finset.univ.filter fun q => q.1 ∈ FA → x₀ ∈ q.2
  have hSt_card : St.card + FA.card * 2 ^ (N - 1) = m * 2 ^ N := by
    have hfib : St.card = ∑ i : Fin m,
        (Finset.univ.filter fun S : Finset (Fin n × Fin p) => i ∈ FA → x₀ ∈ S).card := by
      rw [Finset.card_eq_sum_card_fiberwise (f := Prod.fst) (t := Finset.univ) (fun _ _ => Finset.mem_univ _)]
      refine Finset.sum_congr rfl fun i _ => Finset.card_bij (fun q _ => q.2)
        (fun q hq => by rcases Finset.mem_filter.mp hq with ⟨hS, e⟩; exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, fun h => (Finset.mem_filter.mp hS).2 (by rwa [e])⟩)
        (fun q₁ h1 q₂ h2 e => Prod.ext ((Finset.mem_filter.mp h1).2.trans (Finset.mem_filter.mp h2).2.symm) e)
        (fun S hS => ⟨(i, S), Finset.mem_filter.mpr ⟨Finset.mem_filter.mpr ⟨Finset.mem_univ _, (Finset.mem_filter.mp hS).2⟩, rfl⟩, rfl⟩)
    have hinc : (Finset.univ.filter fun S : Finset (Fin n × Fin p) => x₀ ∈ S).card = 2 ^ (N - 1) := by
      have : Finset.univ.filter (fun S : Finset (Fin n × Fin p) => x₀ ∈ S) =
          ((Finset.univ : Finset (Fin n × Fin p)).erase x₀).powerset.image (insert x₀) := by
        ext S; simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_image, Finset.mem_powerset]
        exact ⟨fun hS => ⟨S.erase x₀, fun x hx => Finset.mem_erase.mpr ⟨(Finset.mem_erase.mp hx).1, Finset.mem_univ _⟩, Finset.insert_erase hS⟩,
               fun ⟨_, _, e⟩ => e ▸ Finset.mem_insert_self _ _⟩
      rw [this, Finset.card_image_of_injOn (fun T₁ h1 T₂ h2 e => by
            have hn1 : x₀ ∉ T₁ := fun h => (Finset.mem_erase.mp (Finset.mem_powerset.mp h1 h)).1 rfl
            have hn2 : x₀ ∉ T₂ := fun h => (Finset.mem_erase.mp (Finset.mem_powerset.mp h2 h)).1 rfl
            ext x; by_cases hx : x = x₀ <;> [subst hx; skip]
            · simp [hn1, hn2]
            · simpa [hx] using Finset.ext_iff.mp e x),
          Finset.card_powerset, Finset.card_erase_of_mem (Finset.mem_univ _), Finset.card_univ, Fintype.card_prod, Fintype.card_fin, Fintype.card_fin]
    have hterm : ∀ i : Fin m,
        (Finset.univ.filter fun S : Finset (Fin n × Fin p) => i ∈ FA → x₀ ∈ S).card =
        if i ∈ FA then 2 ^ (N - 1) else 2 ^ N := fun i => by
      split_ifs with hi
      · simpa [hi] using hinc
      · simp [hi, N]
    rw [hfib, Finset.sum_congr rfl fun i _ => hterm i]
    have hadd : ∑ i : Fin m, ((if i ∈ FA then 2 ^ (N - 1) else 2 ^ N) + if i ∈ FA then 2 ^ (N - 1) else 0) =
        ∑ _i : Fin m, 2 ^ N := Finset.sum_congr rfl fun i _ => by split_ifs <;> omega
    rw [Finset.sum_add_distrib, Finset.sum_ite_mem, Finset.univ_inter, Finset.sum_const, smul_eq_mul,
        Finset.sum_const, Finset.card_univ, Fintype.card_fin, smul_eq_mul] at hadd
    exact hadd
  have hU_eq : (m - 1) * 2 ^ N + 2 ^ (N - 1) = m * 2 ^ N - 2 ^ (N - 1) := by
    have hle : 2 ^ N ≤ m * 2 ^ N := Nat.le_mul_of_pos_left _ (by omega)
    rw [Nat.sub_mul, one_mul]; omega
  let D : DFA (Fin m × Finset (Fin n × Fin p)) Alph :=
    { delta := fun q σ =>
        let i' := A.delta q.1 σ
        let S1 := q.2.image fun x => stepBC x σ
        (i', if i' ∈ FA then insert x₀ S1 else S1)
      start := (A.start, if A.start ∈ FA then {x₀} else ∅)
      accept := fun q => ∃ x ∈ q.2, B.accept x.1 ∧ C.accept x.2 }
  have hD_closed : ∀ q ∈ St, ∀ σ, D.delta q σ ∈ St := fun q _ σ =>
    Finset.mem_filter.mpr ⟨Finset.mem_univ _, fun h => by dsimp only [D] at h ⊢; simp only [h, ↓reduceIte, Finset.mem_insert_self]⟩
  have hD_start : D.start ∈ St :=
    Finset.mem_filter.mpr ⟨Finset.mem_univ _, fun h => by dsimp only [D] at h ⊢; simp only [h, ↓reduceIte, Finset.mem_singleton_self]⟩
  have hD_lang : ∀ w : List Alph, D.accepts w ↔ langABInC A.accepts B.accepts C.accepts w := by
    have hinv : ∀ (v : List Alph) (i : Fin m) (S : Finset (Fin n × Fin p)) (x : Fin n × Fin p),
        x ∈ (D.run (i, S) v).2 ↔
          (∃ s ∈ S, B.run s.1 v = x.1 ∧ C.run s.2 v = x.2) ∨
          (∃ u₁ u₂ : List Alph, u₁ ++ u₂ = v ∧ u₁ ≠ [] ∧ A.accept (A.run i u₁) ∧ B.run B.start u₂ = x.1 ∧ C.run C.start u₂ = x.2) := by
      intro v; induction v with
      | nil =>
        intro i S x; simp only [DFA.run]
        exact ⟨fun hx => Or.inl ⟨x, hx, rfl, rfl⟩, fun h => h.elim (fun ⟨_, hs, e1, e2⟩ => (Prod.ext e1 e2) ▸ hs)
          (fun ⟨_, _, e, hne, _⟩ => absurd (List.append_eq_nil_iff.mp e).1 hne)⟩
      | cons σ v ih =>
        intro i S x; simp only [DFA.run, D, ih]
        constructor
        · rintro (⟨s, hs, eb, ec⟩ | ⟨u₁, u₂, heq, _, ha, eb, ec⟩)
          · split_ifs at hs with hF
            · rcases Finset.mem_insert.mp hs with rfl | hs'
              · exact Or.inr ⟨[σ], v, rfl, List.cons_ne_nil _ _, (Finset.mem_filter.mp hF).2, eb, ec⟩
              · rcases Finset.mem_image.mp hs' with ⟨y, hy, rfl⟩; exact Or.inl ⟨y, hy, eb, ec⟩
            · rcases Finset.mem_image.mp hs with ⟨y, hy, rfl⟩; exact Or.inl ⟨y, hy, eb, ec⟩
          · exact Or.inr ⟨σ :: u₁, u₂, by rw [List.cons_append, heq], List.cons_ne_nil _ _, ha, eb, ec⟩
        · rintro (⟨y, hy, eb, ec⟩ | ⟨u₁, u₂, heq, hne, ha, eb, ec⟩)
          · left; refine ⟨stepBC y σ, ?_, eb, ec⟩
            split_ifs
            · exact Finset.mem_insert_of_mem (Finset.mem_image_of_mem _ hy)
            · exact Finset.mem_image_of_mem _ hy
          · cases u₁ with
            | nil => exact absurd rfl hne
            | cons σ' u₁' =>
              injection heq with eσ erest; subst eσ
              cases u₁' with
              | nil =>
                subst erest; left
                have hF' : A.delta i σ' ∈ FA := Finset.mem_filter.mpr ⟨Finset.mem_univ _, ha⟩
                exact ⟨x₀, by simp only [hF', ↓reduceIte, Finset.mem_insert_self], eb, ec⟩
              | cons σ'' u₁'' => exact Or.inr ⟨σ'' :: u₁'', u₂, erest, List.cons_ne_nil _ _, ha, eb, ec⟩
    intro w; simp only [DFA.accepts, D, hinv]
    constructor
    · rintro ⟨x, hx, hbx, hcx⟩
      rcases hx with ⟨s, hs, eb, ec⟩ | ⟨u₁, u₂, heq, _, ha, eb, ec⟩
      · split_ifs at hs with hF
        · rw [Finset.mem_singleton.mp hs] at eb ec
          exact ⟨[], w, rfl, (Finset.mem_filter.mp hF).2, show B.accept (B.run B.start w) by rwa [eb],
            show C.accept (C.run C.start w) by rwa [ec]⟩
        · cases hs
      · exact ⟨u₁, u₂, heq, ha, show B.accept (B.run B.start u₂) by rwa [eb],
          show C.accept (C.run C.start u₂) by rwa [ec]⟩
    · rintro ⟨u₁, u₂, heq, ha, hb, hc⟩
      refine ⟨(B.run B.start u₂, C.run C.start u₂), ?_, hb, hc⟩
      cases u₁ with
      | nil =>
        subst heq; left
        have hF' : A.start ∈ FA := Finset.mem_filter.mpr ⟨Finset.mem_univ _, ha⟩
        exact ⟨x₀, by simp only [hF', ↓reduceIte, Finset.mem_singleton_self], rfl, rfl⟩
      | cons σ u₁' => exact Or.inr ⟨σ :: u₁', u₂, heq, List.cons_ne_nil _ _, ha, rfl, rfl⟩
  by_cases hFA2 : 2 ≤ FA.card
  · let M : DFA {q // q ∈ St} Alph :=
      ⟨fun q σ => ⟨D.delta q.1 σ, hD_closed q.1 q.2 σ⟩, ⟨D.start, hD_start⟩, fun q => D.accept q.1⟩
    refine ⟨{q // q ∈ St}, inferInstance, M, ?_, fun w => ?_⟩
    · have h2 : 2 * 2 ^ (N - 1) ≤ FA.card * 2 ^ (N - 1) := Nat.mul_le_mul_right _ hFA2
      rw [Fintype.card_coe]; dsimp only [N] at hSt_card hU_eq h2 h2N1_pos ⊢; omega
    · have hr : ∀ (v : List Alph) (q : Fin m × Finset (Fin n × Fin p)) (hq : q ∈ St), (M.run ⟨q, hq⟩ v).1 = D.run q v := by
        intro v; induction v with | nil => intros; rfl | cons σ v ih => intro q hq; exact ih _ _
      exact show D.accept (M.run ⟨D.start, hD_start⟩ w).1 ↔ _ by rw [hr w D.start hD_start]; exact hD_lang w
  have hFA1 : FA.card = 1 := le_antisymm (by omega) (Finset.card_pos.mpr hFAne)
  rcases Finset.card_eq_one.mp hFA1 with ⟨fA, hFAeq⟩
  have hSt_eq : St.card = (m - 1) * 2 ^ N + 2 ^ (N - 1) := by rw [hFA1, one_mul] at hSt_card; rw [hU_eq]; omega
  rcases (Finset.card_pos.mp (by rw [Finset.card_erase_of_mem (Finset.mem_univ _)]; simp; omega) : ((Finset.univ : Finset (Fin m)).erase fA).Nonempty) with ⟨fA', hfA'⟩
  have hfA'ne : fA' ≠ fA := (Finset.mem_erase.mp hfA').1
  -- Case 1: every letter acts bijectively on `Fin n × Fin p`.
  by_cases hall_bij : ∀ σ : Alph, Function.Bijective (fun x => stepBC x σ)
  · have hstep_u : ∀ i σ, (D.delta (i, Finset.univ) σ).2 = Finset.univ := fun i σ => by
      have himg : (Finset.univ : Finset (Fin n × Fin p)).image (fun x => stepBC x σ) = Finset.univ :=
        Finset.eq_univ_of_forall fun y => by rcases (hall_bij σ).2 y with ⟨x, rfl⟩; exact Finset.mem_image_of_mem _ (Finset.mem_univ _)
      dsimp only [D]; rw [himg]; split_ifs; exact Finset.insert_eq_of_mem (Finset.mem_univ _); rfl
    have hrun_u : ∀ (v : List Alph) i, (D.run (i, Finset.univ) v).2 = Finset.univ := by
      intro v; induction v with
      | nil => intros; rfl
      | cons σ v ih => intro i; change (D.run (D.delta (i, Finset.univ) σ) v).2 = Finset.univ; rw [show D.delta (i, Finset.univ) σ = ((D.delta (i, Finset.univ) σ).1, Finset.univ) from Prod.ext rfl (hstep_u i σ)]; exact ih _
    let pBad : Fin m × Finset (Fin n × Fin p) := (fA', Finset.univ)
    let pGood : Fin m × Finset (Fin n × Fin p) := (fA, Finset.univ)
    have hpBad_in : pBad ∈ St := Finset.mem_filter.mpr ⟨Finset.mem_univ _, fun _ => Finset.mem_univ _⟩
    have hpGood_in : pGood ∈ St := Finset.mem_filter.mpr ⟨Finset.mem_univ _, fun _ => Finset.mem_univ _⟩
    let Qs := St.erase pBad
    let norm : Fin m × Finset (Fin n × Fin p) → Fin m × Finset (Fin n × Fin p) := fun q => if q = pBad then pGood else q
    have hnm : ∀ q ∈ St, norm q ∈ Qs := fun q hq => by
      dsimp only [norm, Qs]; split_ifs with h
      · exact Finset.mem_erase.mpr ⟨fun e => hfA'ne (congrArg Prod.fst e).symm, hpGood_in⟩
      · exact Finset.mem_erase.mpr ⟨h, hq⟩
    let M : DFA {q // q ∈ Qs} Alph :=
      ⟨fun q σ => ⟨norm (D.delta q.1 σ), hnm _ (hD_closed q.1 (Finset.mem_of_mem_erase q.2) σ)⟩,
       ⟨norm D.start, hnm _ hD_start⟩, fun q => D.accept q.1⟩
    have heq_acc : ∀ v, D.accept (D.run pGood v) ↔ D.accept (D.run pBad v) := fun v => by
      dsimp only [D]; rw [hrun_u v fA, hrun_u v fA']
    have hM_run : ∀ (w v : List Alph) (q : Fin m × Finset (Fin n × Fin p)) (hq : q ∈ St),
        D.accept (D.run (M.run ⟨norm q, hnm q hq⟩ w).1 v) ↔ D.accept (D.run q (w ++ v)) := by
      intro w; induction w with
      | nil =>
        intro v q _; dsimp only [M, DFA.run, List.nil_append, norm]; split_ifs with h
        · subst h; exact heq_acc v
        · rfl
      | cons σ w ih =>
        intro v q hq
        rw [show (M.run ⟨norm q, hnm q hq⟩ (σ :: w)).1 = (M.run ⟨norm (D.delta (norm q) σ), hnm _ (hD_closed _ (Finset.mem_of_mem_erase (hnm q hq)) σ)⟩ w).1 from rfl,
            ih v _ (hD_closed _ (Finset.mem_of_mem_erase (hnm q hq)) σ)]
        change D.accept (D.run (norm q) (σ :: (w ++ v))) ↔ D.accept (D.run q (σ :: (w ++ v)))
        dsimp only [norm]; split_ifs with h
        · subst h; exact heq_acc _
        · rfl
    refine ⟨{q // q ∈ Qs}, inferInstance, M, ?_, fun w => by
      have h := hM_run w [] D.start hD_start; simp only [List.append_nil, DFA.run] at h
      exact h.trans (hD_lang w)⟩
    rw [Fintype.card_coe, Finset.card_erase_of_mem hpBad_in]
    have := Finset.card_pos.mpr ⟨pBad, hpBad_in⟩; dsimp only [N] at hSt_eq ⊢; omega
  -- Case 2: some letter `b` is NOT bijective on `Fin n × Fin p` → `|univ · b| ≤ N - 2`!
  push Not at hall_bij
  rcases hall_bij with ⟨b, hb_nbij⟩
  have hnb_img : ∀ σ, ¬ Function.Bijective (fun x => stepBC x σ) →
      ((Finset.univ : Finset (Fin n × Fin p)).image fun x => stepBC x σ).card ≤ N - 2 := by
    intro σ hnb
    have hprod : ((Finset.univ : Finset (Fin n × Fin p)).image fun x => stepBC x σ) =
        ((Finset.univ : Finset (Fin n)).image fun j => B.delta j σ) ×ˢ
        ((Finset.univ : Finset (Fin p)).image fun r => C.delta r σ) := by
      ext ⟨j, r⟩; simp only [Finset.mem_image, Finset.mem_product, Finset.mem_univ, true_and, Prod.exists, stepBC, Prod.mk.injEq]
      exact ⟨fun ⟨x, y, e1, e2⟩ => ⟨⟨x, e1⟩, ⟨y, e2⟩⟩, fun ⟨⟨x, e1⟩, ⟨y, e2⟩⟩ => ⟨x, y, e1, e2⟩⟩
    rw [hprod, Finset.card_product]
    have hleB : ((Finset.univ : Finset (Fin n)).image fun j => B.delta j σ).card ≤ n := (Finset.card_le_univ _).trans (by simp)
    have hleC : ((Finset.univ : Finset (Fin p)).image fun r => C.delta r σ).card ≤ p := (Finset.card_le_univ _).trans (by simp)
    have hor : ((Finset.univ : Finset (Fin n)).image fun j => B.delta j σ).card < n ∨
               ((Finset.univ : Finset (Fin p)).image fun r => C.delta r σ).card < p := by
      by_contra h; push Not at h
      have hB_s : Function.Surjective (fun j => B.delta j σ) := fun y => by
        have he : Finset.univ.image (fun j => B.delta j σ) = Finset.univ := Finset.eq_univ_of_card _ (by simp; omega)
        rcases Finset.mem_image.mp (he.symm ▸ Finset.mem_univ y) with ⟨j, _, e⟩; exact ⟨j, e⟩
      have hC_s : Function.Surjective (fun r => C.delta r σ) := fun y => by
        have he : Finset.univ.image (fun r => C.delta r σ) = Finset.univ := Finset.eq_univ_of_card _ (by simp; omega)
        rcases Finset.mem_image.mp (he.symm ▸ Finset.mem_univ y) with ⟨r, _, e⟩; exact ⟨r, e⟩
      have hs : Function.Surjective (fun x => stepBC x σ) := fun ⟨y, z⟩ => by
        rcases hB_s y with ⟨j, rfl⟩; rcases hC_s z with ⟨r, rfl⟩; exact ⟨(j, r), rfl⟩
      exact hnb ⟨Finite.injective_iff_surjective.mpr hs, hs⟩
    rcases hor with hltB | hltC
    · have h1 : ((Finset.univ : Finset (Fin n)).image fun j => B.delta j σ).card *
          ((Finset.univ : Finset (Fin p)).image fun r => C.delta r σ).card ≤ (n - 1) * p :=
        Nat.mul_le_mul (by omega) hleC
      have h2 : (n - 1) * p + p = N := by dsimp [N]; rw [Nat.sub_mul, one_mul, Nat.sub_add_cancel (Nat.le_mul_of_pos_left _ (by omega))]
      omega
    · have h1 : ((Finset.univ : Finset (Fin n)).image fun j => B.delta j σ).card *
          ((Finset.univ : Finset (Fin p)).image fun r => C.delta r σ).card ≤ n * (p - 1) :=
        Nat.mul_le_mul hleB (by omega)
      have h2 : n * (p - 1) + n = N := by dsimp [N]; rw [Nat.mul_sub, mul_one, Nat.sub_add_cancel (Nat.le_mul_of_pos_right _ (by omega))]
      omega
  have hnb_delta : ∀ σ, ¬ Function.Bijective (fun x => stepBC x σ) →
      ∀ q : Fin m × Finset (Fin n × Fin p),
        ((D.delta q σ).1 ≠ fA → (D.delta q σ).2.card ≤ N - 2) ∧ (D.delta q σ).2.card ≤ N - 1 := by
    intro σ hnb q
    have himg : (q.2.image fun x => stepBC x σ).card ≤ N - 2 :=
      (Finset.card_le_card (Finset.image_subset_image (Finset.subset_univ _))).trans (hnb_img σ hnb)
    dsimp only [D]; split_ifs with hF
    · have hFA_eq : A.delta q.1 σ = fA := Finset.mem_singleton.mp (by rw [← hFAeq]; exact hF)
      exact ⟨fun h => absurd hFA_eq h, (Finset.card_insert_le _ _).trans (by omega)⟩
    · exact ⟨fun _ => himg, by omega⟩
  have hstart_le : D.start.2.card ≤ 1 := by dsimp only [D]; split_ifs <;> simp
  let isReach : Fin m × Finset (Fin n × Fin p) → Prop := fun q => ∃ w : List Alph, D.run D.start w = q
  let Reach := St.filter isReach
  suffices hnot_all : ∃ q ∈ St, ¬ isReach q by
    rcases hnot_all with ⟨qMiss, hqMiss, hqNR⟩
    have hD_st : ∀ w, D.run D.start w ∈ Reach := fun w =>
      Finset.mem_filter.mpr ⟨by
        have h : ∀ (v : List Alph) (q : Fin m × Finset (Fin n × Fin p)), q ∈ St → D.run q v ∈ St := by
          intro v; induction v with | nil => intros _ h; exact h | cons σ v ih => intro q hq; exact ih _ (hD_closed q hq σ)
        exact h w D.start hD_start, w, rfl⟩
    have hRc : ∀ q ∈ Reach, ∀ σ, D.delta q σ ∈ Reach := fun q hq σ => by
      rcases Finset.mem_filter.mp hq with ⟨_, w, rfl⟩
      rw [show D.delta (D.run D.start w) σ = D.run D.start (w ++ [σ]) from (D.run_append D.start w [σ]).symm]
      exact hD_st (w ++ [σ])
    let M : DFA {q // q ∈ Reach} Alph :=
      ⟨fun q σ => ⟨D.delta q.1 σ, hRc q.1 q.2 σ⟩, ⟨D.start, hD_st []⟩, fun q => D.accept q.1⟩
    have hr : ∀ (v : List Alph) (q : Fin m × Finset (Fin n × Fin p)) (hq : q ∈ Reach), (M.run ⟨q, hq⟩ v).1 = D.run q v := by
      intro v; induction v with | nil => intros; rfl | cons σ v ih => intro q hq; exact ih _ _
    refine ⟨{q // q ∈ Reach}, inferInstance, M, ?_, fun w => by simpa [DFA.accepts, M, hr w D.start (hD_st [])] using hD_lang w⟩
    have hss : Reach ⊂ St := Finset.ssubset_iff_subset_ne.mpr ⟨Finset.filter_subset _ _, fun he => hqNR (Finset.mem_filter.mp (he.symm ▸ hqMiss)).2⟩
    rw [Fintype.card_coe]; dsimp [N] at hSt_eq; rw [← hSt_eq]; exact Finset.card_lt_card hss
  by_contra hall_reach
  push Not at hall_reach
  have hcard_univ_BC : (Finset.univ : Finset (Fin n × Fin p)).card = N := by simp [N]
  by_cases ha_ex : ∃ a : Alph, a ≠ b ∧ Function.Bijective (fun x => stepBC x a)
  · rcases ha_ex with ⟨a, hab, ha_bij⟩
    have hAlph_eq : ∀ σ : Alph, σ = a ∨ σ = b := by
      intro σ; by_contra h; push Not at h
      have h3 : ({σ, a, b} : Finset Alph).card = 3 := by rw [Finset.card_insert_of_notMem (by simp [h.1, h.2]), Finset.card_pair hab]
      have := Finset.card_le_univ ({σ, a, b} : Finset Alph); omega
    -- Every reachable `(i, univ)` equals `((A.delta · a)^[t] fA, univ)`.
    have hstep_a_u : ∀ i, D.delta (i, Finset.univ) a = (A.delta i a, Finset.univ) := fun i => by
      have himg : (Finset.univ : Finset (Fin n × Fin p)).image (fun x => stepBC x a) = Finset.univ :=
        Finset.eq_univ_of_forall fun y => by rcases ha_bij.2 y with ⟨x, rfl⟩; exact Finset.mem_image_of_mem _ (Finset.mem_univ _)
      dsimp only [D]; rw [himg]; split_ifs; exact Prod.ext rfl (Finset.insert_eq_of_mem (Finset.mem_univ _)); rfl
    have hreach_u : ∀ w : List Alph, ∀ q : Fin m × Finset (Fin n × Fin p),
        (q.2 ≠ Finset.univ ∨ ∃ t, (fun i => A.delta i a)^[t] fA = q.1) →
        (D.run q w).2 ≠ Finset.univ ∨ ∃ t, (fun i => A.delta i a)^[t] fA = (D.run q w).1 := by
      intro w; induction w with
      | nil => intro _ h; exact h
      | cons σ w ih =>
        intro q hq; refine ih (D.delta q σ) ?_
        by_cases hu : (D.delta q σ).2 = Finset.univ
        · rcases hAlph_eq σ with hσa | hσb
          · rw [hσa] at hu ⊢
            rcases hq with hnu | ⟨t, ht⟩
            · right; refine ⟨0, ?_⟩
              dsimp only [D] at hu ⊢
              have hlt : (q.2.image fun x => stepBC x a).card < N := by
                rw [Finset.card_image_of_injective _ ha_bij.1, ← hcard_univ_BC]
                exact Finset.card_lt_card (Finset.ssubset_iff_subset_ne.mpr ⟨Finset.subset_univ _, hnu⟩)
              by_cases hF' : A.delta q.1 a ∈ FA
              · rw [hFAeq] at hF'; exact (Finset.mem_singleton.mp hF').symm
              · simp only [hF', ↓reduceIte] at hu; rw [hu, hcard_univ_BC] at hlt; omega
            · exact Or.inr ⟨t + 1, by simp [D, Function.iterate_succ_apply', ht]⟩
          · rw [hσb] at hu
            have := (hnb_delta b hb_nbij q).2; rw [hu, hcard_univ_BC] at this; omega
        · exact Or.inl hu
    have hsurj_A : Function.Surjective (fun i => A.delta i a) := by
      have hcov : ∀ i : Fin m, ∃ t : ℕ, (fun j => A.delta j a)^[t] fA = i := fun i => by
        rcases hall_reach (i, Finset.univ) (Finset.mem_filter.mpr ⟨Finset.mem_univ _, fun _ => Finset.mem_univ _⟩) with ⟨w, hw⟩
        rcases hreach_u w D.start (Or.inl fun h => by rw [h, hcard_univ_BC] at hstart_le; omega) with hnu | ⟨t, ht⟩
        · exact absurd (by rw [hw]) hnu
        · exact ⟨t, by rwa [hw] at ht⟩
      intro i
      rcases hcov i with ⟨t, rfl⟩
      cases t with
      | succ t => exact ⟨(fun j => A.delta j a)^[t] fA, (Function.iterate_succ_apply' (fun j => A.delta j a) t fA).symm⟩
      | zero =>
        by_contra hno_pre; push Not at hno_pre
        let Bimg := insert x₀ ((Finset.univ : Finset (Fin n × Fin p)).image fun x => stepBC x b)
        have hBimg_le : Bimg.card ≤ N - 1 := by
          have := Finset.card_insert_le x₀ ((Finset.univ : Finset (Fin n × Fin p)).image fun x => stepBC x b)
          have := hnb_img b hb_nbij; dsimp only [Bimg]; omega
        let cands := (Finset.univ : Finset (Fin n × Fin p)).erase x₀
        have hcands_card : cands.card = N - 1 := by rw [Finset.card_erase_of_mem (Finset.mem_univ _), hcard_univ_BC]
        rcases (Finset.card_pos.mp (by omega : 0 < cands.card) : cands.Nonempty) with ⟨y₁, hy₁⟩
        rcases (Finset.card_pos.mp (by rw [Finset.card_erase_of_mem hy₁]; omega : 0 < (cands.erase y₁).card) : (cands.erase y₁).Nonempty) with ⟨y₂, hy₂⟩
        have hex_miss : ∃ y ∈ cands, ¬ (Finset.univ : Finset (Fin n × Fin p)).erase y ⊆ Bimg := by
          by_contra hall; push Not at hall
          have h1 := hall y₁ hy₁; have h2 := hall y₂ (Finset.mem_of_mem_erase hy₂)
          have h12 : y₁ ≠ y₂ := (Finset.mem_erase.mp hy₂).1.symm
          have hun : (Finset.univ : Finset (Fin n × Fin p)) ⊆ Bimg := fun z _ => by
            by_cases hz : z = y₁
            · exact h2 (Finset.mem_erase.mpr ⟨hz ▸ h12, Finset.mem_univ _⟩)
            · exact h1 (Finset.mem_erase.mpr ⟨hz, Finset.mem_univ _⟩)
          have := Finset.card_le_card hun; rw [hcard_univ_BC] at this; omega
        rcases hex_miss with ⟨y, hy, hnsub⟩
        have hyne : y ≠ x₀ := (Finset.mem_erase.mp hy).1
        let qMiss := (fA, (Finset.univ : Finset (Fin n × Fin p)).erase y)
        rcases hall_reach qMiss (Finset.mem_filter.mpr ⟨Finset.mem_univ _, fun _ => Finset.mem_erase.mpr ⟨hyne.symm, Finset.mem_univ _⟩⟩) with ⟨w, hw⟩
        rcases w.eq_nil_or_concat with rfl | ⟨u, σ, rfl⟩
        · have hs := congrArg (fun q => q.2.card) hw; dsimp only [DFA.run, qMiss] at hs
          rw [Finset.card_erase_of_mem (Finset.mem_univ _), hcard_univ_BC] at hs; omega
        · rw [List.concat_eq_append, D.run_append] at hw
          rcases hAlph_eq σ with hσa | hσb
          · rw [hσa] at hw; exact hno_pre (D.run D.start u).1 (congrArg Prod.fst hw)
          · rw [hσb] at hw
            apply hnsub; rw [show Finset.univ.erase y = (D.delta (D.run D.start u) b).2 from (congrArg Prod.snd hw).symm]
            generalize D.run D.start u = q₀
            dsimp only [D]; split_ifs
            · exact Finset.insert_subset_insert x₀ (Finset.image_subset_image (Finset.subset_univ _))
            · exact (Finset.image_subset_image (Finset.subset_univ _)).trans (Finset.subset_insert _ _)
    have hbij_A : Function.Bijective (fun i => A.delta i a) := ⟨Finite.injective_iff_surjective.mpr hsurj_A, hsurj_A⟩
    have hstep_ne : A.delta fA a ≠ fA := by
      intro hfix
      have hconst : ∀ t, (fun j => A.delta j a)^[t] fA = fA := by
        intro t; induction t with | zero => rfl | succ t ih => rw [Function.iterate_succ_apply', ih, hfix]
      rcases hall_reach (fA', Finset.univ) (Finset.mem_filter.mpr ⟨Finset.mem_univ _, fun _ => Finset.mem_univ _⟩) with ⟨w, hw⟩
      rcases hreach_u w D.start (Or.inl fun h => by rw [h, hcard_univ_BC] at hstart_le; omega) with hnu | ⟨t, ht⟩
      · exact absurd (by rw [hw]) hnu
      · rw [hw, hconst t] at ht; exact hfA'ne ht.symm
    let u₁ := (A.delta fA a, (Finset.univ : Finset (Fin n × Fin p)).erase (stepBC x₀ a))
    have hu₁_in : u₁ ∈ St := Finset.mem_filter.mpr ⟨Finset.mem_univ _, fun h =>
      absurd (Finset.mem_singleton.mp (by rw [← hFAeq]; exact h)) hstep_ne⟩
    have hu₁_card : u₁.2.card = N - 1 := by rw [Finset.card_erase_of_mem (Finset.mem_univ _), hcard_univ_BC]
    have hreach_st : ∀ w, D.run D.start w ∈ St := fun w => by
      have h : ∀ (v : List Alph) (q : Fin m × Finset (Fin n × Fin p)), q ∈ St → D.run q v ∈ St := by
        intro v; induction v with | nil => intros _ h; exact h | cons σ v ih => intro q hq; exact ih _ (hD_closed q hq σ)
      exact h w D.start hD_start
    rcases hall_reach u₁ hu₁_in with ⟨w, hw⟩
    rcases w.eq_nil_or_concat with rfl | ⟨u, σ, rfl⟩
    · have hs := congrArg (fun q => q.2.card) hw; dsimp only [DFA.run] at hs; omega
    · rw [List.concat_eq_append, D.run_append] at hw
      change D.delta (D.run D.start u) σ = u₁ at hw
      rcases hAlph_eq σ with hσa | hσb
      · rw [hσa] at hw
        have hq₀_st : D.run D.start u ∈ St := hreach_st u
        generalize D.run D.start u = q₀ at hw hq₀_st
        have hi_eq : q₀.1 = fA := hbij_A.1 (congrArg Prod.fst hw)
        have hS_eq := congrArg Prod.snd hw
        have hnotFA : A.delta fA a ∉ FA := fun h => hstep_ne (Finset.mem_singleton.mp (hFAeq ▸ h))
        dsimp only [D] at hS_eq; rw [hi_eq] at hS_eq; simp only [hnotFA, ↓reduceIte] at hS_eq
        have hx₀_in : x₀ ∈ q₀.2 := (Finset.mem_filter.mp hq₀_st).2 (by rw [hi_eq, hFAeq]; exact Finset.mem_singleton_self _)
        have hmem : stepBC x₀ a ∈ u₁.2 := hS_eq ▸ Finset.mem_image_of_mem _ hx₀_in
        exact (Finset.mem_erase.mp hmem).1 rfl
      · rw [hσb] at hw
        have hle := (hnb_delta b hb_nbij (D.run D.start u)).1 (by rw [hw]; exact hstep_ne)
        rw [hw] at hle; omega
  · -- Subcase 2a: no letter is bijective on `Fin n × Fin p` → `(fA, univ)` is unreachable!
    push Not at ha_ex
    rcases hall_reach (fA, Finset.univ) (Finset.mem_filter.mpr ⟨Finset.mem_univ _, fun _ => Finset.mem_univ _⟩) with ⟨w, hw⟩
    rcases w.eq_nil_or_concat with rfl | ⟨u, σ, rfl⟩
    · have hs := congrArg (fun q => q.2.card) hw; dsimp only [DFA.run] at hs; rw [hcard_univ_BC] at hs; omega
    · rw [List.concat_eq_append, D.run_append] at hw
      have hnb : ¬ Function.Bijective (fun x => stepBC x σ) := if h : σ = b then h ▸ hb_nbij else ha_ex σ h
      have hle := (hnb_delta σ hnb (D.run D.start u)).2
      rw [show (D.delta (D.run D.start u) σ) = (fA, Finset.univ) from hw, hcard_univ_BC] at hle; omega

end OpenMath.Caron170703174Abinc3letters
