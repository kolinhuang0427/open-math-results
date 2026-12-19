import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Nat.GCD.Basic
import Mathlib.Tactic

/-!
# Three Letters Are Strictly Necessary for `(A ∩ B) · C` (General Complete DFAs)

Formalization of Theorem 1 of `targets/caron-1707.03174-abintc-3letters/PROOF.md` (Report `#458`),
answering the alphabet-optimality question in Section 6 (`Conclusion`, `arxiv.tex` L2102–2104) for
`(A ∩ B) · C` (Theorem at L1888) of Pascal Caron, Jean-Gabriel Luque, and Bruno Patrou,
*"State complexity of catenation combined with boolean operations"*, `arXiv:1707.03174v1`
(CAI 2017 / *Theor. Comput. Sci.* 800:15–30, 2019, `doi:10.1016/j.tcs.2019.10.013`).

## Main Theorem (`theorem1_three_letters_necessary_abintc`)

For **every** finite alphabet `Σ` with `Fintype.card Σ ≤ 2`, **every** `m, n, p : ℕ` with
`2 ≤ m`, `2 ≤ n`, `2 ≤ p`, and `1 < Nat.gcd m n`, and **every** triple of complete DFAs
`A` on `Fin m`, `B` on `Fin n`, `C` on `Fin p` over `Σ` (with arbitrary initial states, arbitrary
accepting sets, and **no** Brzozowski restriction):

there exists a complete DFA `M` on a finite type `Q` recognizing `(L(A) ∩ L(B)) · L(C)` with
`Fintype.card Q < (m * n - 1) * 2 ^ p + 2 ^ (p - 1)` (the exact operational state complexity
`U(m, n, p)` for `m, n, p ≥ 3`). In particular, any minimal complete DFA for
`(L(A) ∩ L(B)) · L(C)` has strictly fewer than `U(m, n, p)` states, so `1707.03174`'s 3-letter
witness is alphabet-optimal even among arbitrary complete DFAs.

*Scope note:* Proposition 2's 13 finite coprime sharpness instances (`(2,3,2)..(3,7,3)`) are
verified via exact BFS + Moore minimization in `verify.py` and omitted here; whether 2 letters
suffice for *all* coprime `(m, n)` remains open.
-/

namespace OpenMath.Caron170703174Abintc3letters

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

/-- Language `(L_A ∩ L_B) · L_C`. -/
def langAbIntC {Alph : Type*} (LA LB LC : List Alph → Prop) (w : List Alph) : Prop :=
  ∃ u v : List Alph, u ++ v = w ∧ LA u ∧ LB u ∧ LC v

lemma DFA.run_append {Q Alph : Type*} (M : DFA Q Alph) (q : Q) (u v : List Alph) :
    M.run q (u ++ v) = M.run (M.run q u) v := by
  induction u generalizing q with
  | nil => rfl
  | cons σ u ih => exact ih (M.delta q σ)

/-- Eventually periodic orbit bound on a finite type `α`: there exist `t₀ : ℕ` and `L ≥ 1` with
    `t₀ + L ≤ Fintype.card α` and `f^[t + L] x = f^[t] x` for all `t ≥ t₀`. -/
private lemma orbit_preperiod_period {α : Type*} [Fintype α] (f : α → α) (x : α) :
    ∃ t₀ L : ℕ, 1 ≤ L ∧ t₀ + L ≤ Fintype.card α ∧ ∀ t ≥ t₀, f^[t + L] x = f^[t] x := by
  have hnotinj : ¬ Function.Injective (fun i : Fin (Fintype.card α + 1) => f^[i.val] x) := fun hinj => by
    have := Fintype.card_le_of_injective _ hinj; simp at this
  simp only [Function.Injective, not_forall] at hnotinj
  rcases hnotinj with ⟨i, j, heq, hne⟩
  have hij : i.val < j.val ∨ j.val < i.val := Nat.lt_or_gt_of_ne (fun h => hne (Fin.ext h))
  have hpair : ∀ a b : ℕ, a < b → b ≤ Fintype.card α → f^[a] x = f^[b] x →
      ∃ t₀ L : ℕ, 1 ≤ L ∧ t₀ + L ≤ Fintype.card α ∧ ∀ t ≥ t₀, f^[t + L] x = f^[t] x := by
    intro a b hab hb heq'
    refine ⟨a, b - a, by omega, by omega, fun t ht => ?_⟩
    rw [show t + (b - a) = (t - a) + b by omega, Function.iterate_add_apply, ← heq',
        ← Function.iterate_add_apply, show (t - a) + a = t by omega]
  rcases hij with h | h
  · exact hpair i.val j.val h (by omega) heq
  · exact hpair j.val i.val h (by omega) heq.symm

private lemma iterate_add_mul {α : Type*} (f : α → α) (x : α) (t₀ L : ℕ)
    (hper : ∀ t ≥ t₀, f^[t + L] x = f^[t] x) (k : ℕ) :
    ∀ t ≥ t₀, f^[t + k * L] x = f^[t] x := by
  induction k with
  | zero => intro t _; simp
  | succ k ih =>
    intro t ht
    rw [Nat.succ_mul, ← add_assoc, hper (t + k * L) (by omega), ih t ht]

/-- **Main Theorem 1 (`PROOF.md` §2):** For `|Alph| ≤ 2`, `m, n, p ≥ 2`, `gcd(m, n) > 1`, and ANY
    complete DFAs `A` (`m` states), `B` (`n` states), `C` (`p` states), there exists a complete
    DFA recognizing `(L(A) ∩ L(B)) · L(C)` with strictly fewer than `(mn - 1) * 2^p + 2^(p - 1)`
    states. -/
theorem theorem1_three_letters_necessary_abintc {Alph : Type*} [Fintype Alph] [DecidableEq Alph]
    (hAlph : Fintype.card Alph ≤ 2) {m n p : ℕ} (hm : 2 ≤ m) (hn : 2 ≤ n) (hp : 2 ≤ p)
    (hgcd : 1 < Nat.gcd m n)
    (A : DFA (Fin m) Alph) (B : DFA (Fin n) Alph) (C : DFA (Fin p) Alph) :
    ∃ (Q : Type) (_ : Fintype Q) (M : DFA Q Alph),
      Fintype.card Q < (m * n - 1) * 2 ^ p + 2 ^ (p - 1) ∧
      ∀ w, M.accepts w ↔ langAbIntC A.accepts B.accepts C.accepts w := by
  classical
  have h2p_eq : 2 ^ p = 2 * 2 ^ (p - 1) := by
    conv_lhs => rw [show p = (p - 1) + 1 by omega, pow_succ, mul_comm]
  have h2p1_pos : 1 ≤ 2 ^ (p - 1) := Nat.one_le_two_pow
  have hmn4 : 4 ≤ m * n := Nat.mul_le_mul hm hn
  let FA : Finset (Fin m) := Finset.univ.filter fun i => A.accept i
  let FB : Finset (Fin n) := Finset.univ.filter fun j => B.accept j
  let FC : Finset (Fin p) := Finset.univ.filter fun r => C.accept r
  let F := FA ×ˢ FB
  -- Degenerate case: `F = ∅` or `FC = ∅` → empty language, 1 state.
  by_cases hdeg : F = ∅ ∨ FC = ∅
  · refine ⟨Unit, inferInstance, ⟨fun _ _ => (), (), fun _ => False⟩, by
      have : 1 ≤ 2 ^ p := Nat.one_le_two_pow
      have : m * n - 1 ≤ (m * n - 1) * 2 ^ p := Nat.le_mul_of_pos_right _ this
      simp; omega, fun w => ?_⟩
    refine ⟨False.elim, fun ⟨u, v, _, ha, hb, hc⟩ => hdeg.elim (fun h => ?_) (fun h => ?_)⟩
    · exact Finset.notMem_empty (A.run A.start u, B.run B.start u) (h ▸ Finset.mem_product.mpr ⟨Finset.mem_filter.mpr ⟨Finset.mem_univ _, ha⟩, Finset.mem_filter.mpr ⟨Finset.mem_univ _, hb⟩⟩)
    · exact Finset.notMem_empty (C.run C.start v) (h ▸ Finset.mem_filter.mpr ⟨Finset.mem_univ _, hc⟩)
  push Not at hdeg
  rcases hdeg with ⟨hFne, hFCne⟩
  -- Standard state set `St ⊆ Fin m × Fin n × Finset (Fin p)`.
  let St : Finset (Fin m × Fin n × Finset (Fin p)) :=
    Finset.univ.filter fun q => (q.1, q.2.1) ∈ F → C.start ∈ q.2.2
  have hSt_card : St.card + F.card * 2 ^ (p - 1) = m * n * 2 ^ p := by
    have hfib : St.card = ∑ ij : Fin m × Fin n,
        (Finset.univ.filter fun S : Finset (Fin p) => ij ∈ F → C.start ∈ S).card := by
      rw [Finset.card_eq_sum_card_fiberwise (f := fun q => (q.1, q.2.1)) (t := Finset.univ) (fun _ _ => Finset.mem_univ _)]
      refine Finset.sum_congr rfl fun ij _ => Finset.card_bij (fun q _ => q.2.2)
        (fun q hq => by
          rcases Finset.mem_filter.mp hq with ⟨hS, e⟩
          exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, fun h => (Finset.mem_filter.mp hS).2 (by rwa [e])⟩)
        (fun q₁ h1 q₂ h2 e => by
          have e1 := (Finset.mem_filter.mp h1).2.trans (Finset.mem_filter.mp h2).2.symm
          exact Prod.ext (Prod.mk.inj e1).1 (Prod.ext (Prod.mk.inj e1).2 e))
        (fun S hS => ⟨(ij.1, ij.2, S), Finset.mem_filter.mpr ⟨Finset.mem_filter.mpr ⟨Finset.mem_univ _, (Finset.mem_filter.mp hS).2⟩, rfl⟩, rfl⟩)
    have hinc : (Finset.univ.filter fun S : Finset (Fin p) => C.start ∈ S).card = 2 ^ (p - 1) := by
      have : Finset.univ.filter (fun S : Finset (Fin p) => C.start ∈ S) =
          ((Finset.univ : Finset (Fin p)).erase C.start).powerset.image (insert C.start) := by
        ext S; simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_image, Finset.mem_powerset]
        constructor
        · intro hS; exact ⟨S.erase C.start, fun x hx => Finset.mem_erase.mpr ⟨(Finset.mem_erase.mp hx).1, Finset.mem_univ _⟩, Finset.insert_erase hS⟩
        · rintro ⟨T, _, rfl⟩; exact Finset.mem_insert_self _ _
      rw [this, Finset.card_image_of_injOn (fun T₁ h1 T₂ h2 e => by
            have hn1 : C.start ∉ T₁ := fun h => (Finset.mem_erase.mp (Finset.mem_powerset.mp h1 h)).1 rfl
            have hn2 : C.start ∉ T₂ := fun h => (Finset.mem_erase.mp (Finset.mem_powerset.mp h2 h)).1 rfl
            ext x; by_cases hx : x = C.start
            · subst hx; simp [hn1, hn2]
            · simpa [hx] using Finset.ext_iff.mp e x),
          Finset.card_powerset, Finset.card_erase_of_mem (Finset.mem_univ _), Finset.card_univ, Fintype.card_fin]
    have hterm : ∀ ij : Fin m × Fin n,
        (Finset.univ.filter fun S : Finset (Fin p) => ij ∈ F → C.start ∈ S).card =
        if ij ∈ F then 2 ^ (p - 1) else 2 ^ p := fun ij => by
      split_ifs with hij
      · simpa [hij] using hinc
      · simp [hij]
    rw [hfib, Finset.sum_congr rfl fun ij _ => hterm ij]
    have hadd : ∑ ij : Fin m × Fin n, ((if ij ∈ F then 2 ^ (p - 1) else 2 ^ p) + if ij ∈ F then 2 ^ (p - 1) else 0) =
        ∑ _ij : Fin m × Fin n, 2 ^ p :=
      Finset.sum_congr rfl fun ij _ => by split_ifs <;> omega
    rw [Finset.sum_add_distrib, Finset.sum_ite_mem, Finset.univ_inter, Finset.sum_const, smul_eq_mul,
        Finset.sum_const, Finset.card_univ, Fintype.card_prod, Fintype.card_fin, smul_eq_mul] at hadd
    simpa [Fintype.card_fin] using hadd
  have hU_eq : (m * n - 1) * 2 ^ p + 2 ^ (p - 1) = m * n * 2 ^ p - 2 ^ (p - 1) := by
    have hle : 2 ^ p ≤ m * n * 2 ^ p := Nat.le_mul_of_pos_left _ (by omega)
    rw [Nat.sub_mul, one_mul]; omega
  -- Standard subset DFA `R` on `Fin m × Fin n × Finset (Fin p)`.
  let R : DFA (Fin m × Fin n × Finset (Fin p)) Alph :=
    { delta := fun q σ =>
        let i' := A.delta q.1 σ
        let j' := B.delta q.2.1 σ
        let S1 := q.2.2.image fun r => C.delta r σ
        (i', j', if (i', j') ∈ F then insert C.start S1 else S1)
      start := (A.start, B.start, if (A.start, B.start) ∈ F then {C.start} else ∅)
      accept := fun q => ∃ r ∈ q.2.2, C.accept r }
  have hR_closed : ∀ q ∈ St, ∀ σ, R.delta q σ ∈ St := fun q _ σ =>
    Finset.mem_filter.mpr ⟨Finset.mem_univ _, fun h => by dsimp only [R] at h ⊢; rw [if_pos h]; exact Finset.mem_insert_self _ _⟩
  have hR_start : R.start ∈ St :=
    Finset.mem_filter.mpr ⟨Finset.mem_univ _, fun h => by dsimp only [R] at h ⊢; rw [if_pos h]; exact Finset.mem_singleton_self _⟩
  have hR_lang : ∀ w : List Alph, R.accepts w ↔ langAbIntC A.accepts B.accepts C.accepts w := by
    have hinv : ∀ (v : List Alph) (i : Fin m) (j : Fin n) (S : Finset (Fin p)) (r : Fin p),
        r ∈ (R.run (i, j, S) v).2.2 ↔
          (∃ r₀ ∈ S, C.run r₀ v = r) ∨
          (∃ u₁ u₂ : List Alph, u₁ ++ u₂ = v ∧ u₁ ≠ [] ∧ A.accept (A.run i u₁) ∧ B.accept (B.run j u₁) ∧ C.run C.start u₂ = r) := by
      intro v; induction v with
      | nil =>
        intro i j S r; simp only [DFA.run]
        exact ⟨fun hr => Or.inl ⟨r, hr, rfl⟩, fun h => h.elim (fun ⟨_, hr₀, e⟩ => e ▸ hr₀)
          (fun ⟨_, _, e, hne, _⟩ => absurd (List.append_eq_nil_iff.mp e).1 hne)⟩
      | cons σ v ih =>
        intro i j S r; simp only [DFA.run, R, ih]
        constructor
        · rintro (⟨r₀, hr₀, e⟩ | ⟨u₁, u₂, heq, hne, ha, hb, ec⟩)
          · split_ifs at hr₀ with hF
            · rcases Finset.mem_insert.mp hr₀ with rfl | hr'
              · exact Or.inr ⟨[σ], v, rfl, List.cons_ne_nil _ _, (Finset.mem_filter.mp (Finset.mem_product.mp hF).1).2,
                  (Finset.mem_filter.mp (Finset.mem_product.mp hF).2).2, e⟩
              · rcases Finset.mem_image.mp hr' with ⟨s, hs, rfl⟩; exact Or.inl ⟨s, hs, e⟩
            · rcases Finset.mem_image.mp hr₀ with ⟨s, hs, rfl⟩; exact Or.inl ⟨s, hs, e⟩
          · exact Or.inr ⟨σ :: u₁, u₂, by rw [List.cons_append, heq], List.cons_ne_nil _ _, ha, hb, ec⟩
        · rintro (⟨s, hs, e⟩ | ⟨u₁, u₂, heq, hne, ha, hb, ec⟩)
          · left; refine ⟨C.delta s σ, ?_, e⟩
            split_ifs; exact Finset.mem_insert_of_mem (Finset.mem_image_of_mem _ hs); exact Finset.mem_image_of_mem _ hs
          · cases u₁ with
            | nil => exact absurd rfl hne
            | cons σ' u₁' =>
                injection heq with eσ erest; subst eσ
                cases u₁' with
                | nil =>
                  subst erest; left
                  have hF' : (A.delta i σ', B.delta j σ') ∈ F := Finset.mem_product.mpr ⟨Finset.mem_filter.mpr ⟨Finset.mem_univ _, ha⟩, Finset.mem_filter.mpr ⟨Finset.mem_univ _, hb⟩⟩
                  exact ⟨C.start, by simp only [hF', ↓reduceIte, Finset.mem_insert_self], ec⟩
                | cons σ'' u₁'' => exact Or.inr ⟨σ'' :: u₁'', u₂, erest, List.cons_ne_nil _ _, ha, hb, ec⟩
    intro w; simp only [DFA.accepts, R, hinv]
    constructor
    · rintro ⟨r, hr, hrc⟩
      rcases hr with ⟨r₀, hr₀, ec⟩ | ⟨u₁, u₂, heq, _, ha, hb, ec⟩
      · split_ifs at hr₀ with hF
        · rw [Finset.mem_singleton.mp hr₀] at ec
          exact ⟨[], w, rfl, (Finset.mem_filter.mp (Finset.mem_product.mp hF).1).2,
            (Finset.mem_filter.mp (Finset.mem_product.mp hF).2).2, show C.accept (C.run C.start w) by rwa [ec]⟩
        · cases hr₀
      · exact ⟨u₁, u₂, heq, ha, hb, show C.accept (C.run C.start u₂) by rwa [ec]⟩
    · rintro ⟨u₁, u₂, heq, ha, hb, hc⟩
      refine ⟨C.run C.start u₂, ?_, hc⟩
      cases u₁ with
      | nil =>
        subst heq; left
        have hF' : (A.start, B.start) ∈ F := Finset.mem_product.mpr ⟨Finset.mem_filter.mpr ⟨Finset.mem_univ _, ha⟩, Finset.mem_filter.mpr ⟨Finset.mem_univ _, hb⟩⟩
        exact ⟨C.start, by simp only [hF', ↓reduceIte, Finset.mem_singleton_self], rfl⟩
      | cons σ u₁' => exact Or.inr ⟨σ :: u₁', u₂, heq, List.cons_ne_nil _ _, ha, hb, rfl⟩
  -- Case `F.card ≥ 2`: `R` restricted to `St` already has `< U(m, n, p)` states!
  by_cases hF2 : 2 ≤ F.card
  · let M : DFA {q // q ∈ St} Alph :=
      ⟨fun q σ => ⟨R.delta q.1 σ, hR_closed q.1 q.2 σ⟩, ⟨R.start, hR_start⟩, fun q => R.accept q.1⟩
    refine ⟨{q // q ∈ St}, inferInstance, M, ?_, fun w => ?_⟩
    · have h2 : 2 * 2 ^ (p - 1) ≤ F.card * 2 ^ (p - 1) := Nat.mul_le_mul_right _ hF2
      rw [Fintype.card_coe, hU_eq]; omega
    · have hr : ∀ (v : List Alph) (q : Fin m × Fin n × Finset (Fin p)) (hq : q ∈ St),
          (M.run ⟨q, hq⟩ v).1 = R.run q v := by
        intro v; induction v with
        | nil => intros; rfl
        | cons σ v ih => intro q hq; exact ih _ _
      exact (show R.accept (M.run ⟨R.start, hR_start⟩ w).1 ↔ _ by rw [hr w R.start hR_start]; exact hR_lang w)
  -- Now `F.card = 1`: `F = {(fA, fB)}`.
  have hF1 : F.card = 1 := le_antisymm (by omega) (Finset.card_pos.mpr hFne)
  rcases Finset.card_eq_one.mp hF1 with ⟨⟨fA, fB⟩, hFeq⟩
  have hSt_eq : St.card = (m * n - 1) * 2 ^ p + 2 ^ (p - 1) := by rw [hF1, one_mul] at hSt_card; rw [hU_eq]; omega
  let qStar : Fin m × Fin n × Finset (Fin p) := (fA, fB, Finset.univ)
  -- Case 1: every letter acts bijectively on `Fin p` → all `(i, j, univ)` collapse into `qStar`!
  by_cases hall_bij : ∀ σ : Alph, Function.Bijective (fun r => C.delta r σ)
  · have hstep_u : ∀ i j σ, (R.delta (i, j, Finset.univ) σ).2.2 = Finset.univ := fun i j σ => by
      have himg : (Finset.univ : Finset (Fin p)).image (fun r => C.delta r σ) = Finset.univ :=
        Finset.eq_univ_of_forall fun y => by rcases (hall_bij σ).2 y with ⟨r, rfl⟩; exact Finset.mem_image_of_mem _ (Finset.mem_univ _)
      dsimp only [R]; rw [himg]; split_ifs; exact Finset.insert_eq_of_mem (Finset.mem_univ _); rfl
    have hrun_u : ∀ (v : List Alph) i j, (R.run (i, j, Finset.univ) v).2.2 = Finset.univ := by
      intro v; induction v with
      | nil => intros; rfl
      | cons σ v ih => intro i j; change (R.run (R.delta (i, j, Finset.univ) σ) v).2.2 = Finset.univ; rw [show R.delta (i, j, Finset.univ) σ = ((R.delta (i, j, Finset.univ) σ).1, (R.delta (i, j, Finset.univ) σ).2.1, Finset.univ) from Prod.ext rfl (Prod.ext rfl (hstep_u i j σ))]; exact ih _ _
    rcases (Finset.card_pos.mp (by rw [Finset.card_erase_of_mem (Finset.mem_univ _)]; simp; omega) : ((Finset.univ : Finset (Fin m)).erase fA).Nonempty) with ⟨fA', hfA'⟩
    have hfA'ne : fA' ≠ fA := (Finset.mem_erase.mp hfA').1
    let pBad : Fin m × Fin n × Finset (Fin p) := (fA', fB, Finset.univ)
    have hpBad_in : pBad ∈ St := Finset.mem_filter.mpr ⟨Finset.mem_univ _, fun _ => Finset.mem_univ _⟩
    have hqStar_in : qStar ∈ St := Finset.mem_filter.mpr ⟨Finset.mem_univ _, fun _ => Finset.mem_univ _⟩
    have hne_pq : qStar ≠ pBad := fun e => hfA'ne (congrArg Prod.fst e).symm
    let Qs := St.erase pBad
    let norm : Fin m × Fin n × Finset (Fin p) → Fin m × Fin n × Finset (Fin p) := fun q => if q = pBad then qStar else q
    have hnm : ∀ q ∈ St, norm q ∈ Qs := fun q hq => by
      dsimp only [norm, Qs]; split_ifs with h
      · exact Finset.mem_erase.mpr ⟨hne_pq, hqStar_in⟩
      · exact Finset.mem_erase.mpr ⟨h, hq⟩
    let M : DFA {q // q ∈ Qs} Alph :=
      ⟨fun q σ => ⟨norm (R.delta q.1 σ), hnm _ (hR_closed q.1 (Finset.mem_of_mem_erase q.2) σ)⟩,
       ⟨norm R.start, hnm _ hR_start⟩, fun q => R.accept q.1⟩
    have heq_acc : ∀ v, R.accept (R.run qStar v) ↔ R.accept (R.run pBad v) := fun v => by
      rcases hFCne with ⟨r₀, hr₀⟩; have hrc := (Finset.mem_filter.mp hr₀).2
      dsimp only [R]; rw [hrun_u v fA fB, hrun_u v fA' fB]
    have hM_run : ∀ (w v : List Alph) (q : Fin m × Fin n × Finset (Fin p)) (hq : q ∈ St),
        R.accept (R.run (M.run ⟨norm q, hnm q hq⟩ w).1 v) ↔ R.accept (R.run q (w ++ v)) := by
      intro w; induction w with
      | nil =>
        intro v q _; dsimp only [M, DFA.run, List.nil_append, norm]; split_ifs with h
        · subst h; exact heq_acc v
        · rfl
      | cons σ w ih =>
        intro v q hq
        rw [show (M.run ⟨norm q, hnm q hq⟩ (σ :: w)).1 = (M.run ⟨norm (R.delta (norm q) σ), hnm _ (hR_closed _ (Finset.mem_of_mem_erase (hnm q hq)) σ)⟩ w).1 from rfl,
            ih v _ (hR_closed _ (Finset.mem_of_mem_erase (hnm q hq)) σ)]
        change R.accept (R.run (norm q) (σ :: (w ++ v))) ↔ R.accept (R.run q (σ :: (w ++ v)))
        dsimp only [norm]; split_ifs with h
        · subst h; exact heq_acc _
        · rfl
    refine ⟨{q // q ∈ Qs}, inferInstance, M, ?_, fun w => by
      have h := hM_run w [] R.start hR_start; simp only [List.append_nil, DFA.run] at h
      exact h.trans (hR_lang w)⟩
    rw [Fintype.card_coe, Finset.card_erase_of_mem hpBad_in, hSt_eq]
    have := Finset.card_pos.mpr ⟨pBad, hpBad_in⟩; omega
  -- Case 2: some letter `b` is NOT bijective on `Fin p`! Restrict `R` to reachable states `Reach ⊆ St` and show `Reach.card < St.card`!
  push Not at hall_bij
  rcases hall_bij with ⟨b, hb_nbij⟩
  have hclaim : ∀ σ, ¬ Function.Bijective (fun r => C.delta r σ) →
      ∀ q : Fin m × Fin n × Finset (Fin p), (R.delta q σ).2.2 = Finset.univ → R.delta q σ = qStar := by
    intro σ hnb q hu
    have hnot_surj : ¬ Function.Surjective (fun r => C.delta r σ) := fun hs =>
      hnb ⟨Finite.injective_iff_surjective.mpr hs, hs⟩
    have himg_lt : (q.2.2.image fun r => C.delta r σ).card < p := by
      have hsub : (q.2.2.image fun r => C.delta r σ) ⊆ Finset.univ.image fun r => C.delta r σ :=
        Finset.image_subset_image (Finset.subset_univ _)
      have hne : (Finset.univ.image fun r => C.delta r σ) ≠ Finset.univ := fun he =>
        hnot_surj fun y => by have := Finset.mem_image.mp (he.symm ▸ Finset.mem_univ y); rcases this with ⟨r, _, e⟩; exact ⟨r, e⟩
      have := Finset.card_lt_card (Finset.ssubset_iff_subset_ne.mpr ⟨Finset.subset_univ _, hne⟩)
      simp only [Finset.card_univ, Fintype.card_fin] at this
      exact (Finset.card_le_card hsub).trans_lt this
    dsimp only [R] at hu ⊢
    by_cases hF' : (A.delta q.1 σ, B.delta q.2.1 σ) ∈ F
    · rw [hFeq, Finset.mem_singleton, Prod.mk.injEq] at hF'
      exact Prod.ext hF'.1 (Prod.ext hF'.2 hu)
    · rw [if_neg hF'] at hu; rw [hu, Finset.card_univ, Fintype.card_fin] at himg_lt; omega
  have hstart_nu : R.start.2.2 ≠ Finset.univ := fun he => by
    dsimp only [R] at he; have hle : (if (A.start, B.start) ∈ F then ({C.start} : Finset (Fin p)) else ∅).card ≤ 1 := by split_ifs <;> simp
    rw [he, Finset.card_univ, Fintype.card_fin] at hle; omega
  -- Helper: show NOT all `q ∈ St` are reachable from `R.start`!
  let isReach : Fin m × Fin n × Finset (Fin p) → Prop := fun q => ∃ w : List Alph, R.run R.start w = q
  let Reach := St.filter isReach
  suffices hnot_all : ∃ q ∈ St, ¬ isReach q by
    rcases hnot_all with ⟨qMiss, hqMiss, hqNR⟩
    have hR_st : ∀ w, R.run R.start w ∈ Reach := fun w =>
      Finset.mem_filter.mpr ⟨by
        have h : ∀ (v : List Alph) (q : Fin m × Fin n × Finset (Fin p)), q ∈ St → R.run q v ∈ St := by
          intro v; induction v with | nil => intros _ h; exact h | cons σ v ih => intro q hq; exact ih _ (hR_closed q hq σ)
        exact h w R.start hR_start, w, rfl⟩
    have hRc : ∀ q ∈ Reach, ∀ σ, R.delta q σ ∈ Reach := fun q hq σ => by
      rcases Finset.mem_filter.mp hq with ⟨_, w, rfl⟩
      rw [show R.delta (R.run R.start w) σ = R.run R.start (w ++ [σ]) from (R.run_append R.start w [σ]).symm]
      exact hR_st (w ++ [σ])
    let M : DFA {q // q ∈ Reach} Alph :=
      ⟨fun q σ => ⟨R.delta q.1 σ, hRc q.1 q.2 σ⟩, ⟨R.start, hR_st []⟩, fun q => R.accept q.1⟩
    have hr : ∀ (v : List Alph) (q : Fin m × Fin n × Finset (Fin p)) (hq : q ∈ Reach),
        (M.run ⟨q, hq⟩ v).1 = R.run q v := by
      intro v; induction v with | nil => intros; rfl | cons σ v ih => intro q hq; exact ih _ _
    refine ⟨{q // q ∈ Reach}, inferInstance, M, ?_, fun w => by simpa [DFA.accepts, M, hr w R.start (hR_st [])] using hR_lang w⟩
    have hss : Reach ⊂ St := Finset.ssubset_iff_subset_ne.mpr ⟨Finset.filter_subset _ _, fun he => hqNR (Finset.mem_filter.mp (he.symm ▸ hqMiss)).2⟩
    rw [Fintype.card_coe, ← hSt_eq]; exact Finset.card_lt_card hss
  by_contra hall_reach
  push Not at hall_reach
  by_cases ha_ex : ∃ a : Alph, a ≠ b ∧ Function.Bijective (fun r => C.delta r a)
  · rcases ha_ex with ⟨a, hab, ha_bij⟩
    have hAlph_eq : ∀ σ : Alph, σ = a ∨ σ = b := by
      intro σ; by_contra h; push Not at h
      have h3 : ({σ, a, b} : Finset Alph).card = 3 := by
        rw [Finset.card_insert_of_notMem (by simp [h.1, h.2]), Finset.card_pair hab]
      have := Finset.card_le_univ ({σ, a, b} : Finset Alph); omega
    -- Subcase 2b: every reachable `(i, j, univ)` has a `b`-free path from `qStar`, hence equals `(α^t fA, β^t fB, univ)`!
    have hstep_a_u : ∀ i j, R.delta (i, j, Finset.univ) a = (A.delta i a, B.delta j a, Finset.univ) := fun i j => by
      have himg : (Finset.univ : Finset (Fin p)).image (fun r => C.delta r a) = Finset.univ :=
        Finset.eq_univ_of_forall fun y => by rcases ha_bij.2 y with ⟨r, rfl⟩; exact Finset.mem_image_of_mem _ (Finset.mem_univ _)
      dsimp only [R]; rw [himg]; split_ifs; exact Prod.ext rfl (Prod.ext rfl (Finset.insert_eq_of_mem (Finset.mem_univ _))); rfl
    have henter : ∀ q : Fin m × Fin n × Finset (Fin p), ∀ σ,
        (R.delta q σ).2.2 = Finset.univ → (σ = b ∨ q.2.2 ≠ Finset.univ) → R.delta q σ = qStar := by
      intro q σ hu hcond
      rcases hcond with hσb | hnu
      · rw [hσb] at hu ⊢; exact hclaim b hb_nbij q hu
      · rcases hAlph_eq σ with hσa | hσb
        · rw [hσa] at hu ⊢
          have hlt : (q.2.2.image fun r => C.delta r a).card < p := by
            rw [Finset.card_image_of_injective _ ha_bij.1]
            have := Finset.card_lt_card (Finset.ssubset_iff_subset_ne.mpr ⟨Finset.subset_univ _, hnu⟩)
            simpa using this
          dsimp only [R] at hu ⊢
          by_cases hF' : (A.delta q.1 a, B.delta q.2.1 a) ∈ F
          · rw [hFeq, Finset.mem_singleton, Prod.mk.injEq] at hF'
            exact Prod.ext hF'.1 (Prod.ext hF'.2 hu)
          · rw [if_neg hF'] at hu; rw [hu, Finset.card_univ, Fintype.card_fin] at hlt; omega
        · rw [hσb] at hu ⊢; exact hclaim b hb_nbij q hu
    have hiter_a : ∀ t : ℕ, R.run qStar (List.replicate t a) = ((fun i => A.delta i a)^[t] fA, (fun j => B.delta j a)^[t] fB, Finset.univ) := by
      intro t; induction t with
      | zero => rfl
      | succ t ih =>
        rw [List.replicate_succ', R.run_append, ih]
        simp only [DFA.run, hstep_a_u, Function.iterate_succ_apply']
    have hreach_a : ∀ w : List Alph, ∀ q : Fin m × Fin n × Finset (Fin p),
        (q.2.2 ≠ Finset.univ ∨ ∃ t, R.run qStar (List.replicate t a) = q) →
        (R.run q w).2.2 ≠ Finset.univ ∨ ∃ t, R.run qStar (List.replicate t a) = R.run q w := by
      intro w; induction w with
      | nil => intro _ h; exact h
      | cons σ w ih =>
        intro q hq
        refine ih (R.delta q σ) ?_
        by_cases hu : (R.delta q σ).2.2 = Finset.univ
        · rcases hAlph_eq σ with hσa | hσb
          · rcases hq with hnu | ⟨t, ht⟩
            · exact Or.inr ⟨0, (henter q σ hu (Or.inr hnu)).symm⟩
            · right; refine ⟨t + 1, ?_⟩
              rw [List.replicate_succ', R.run_append, ht, hσa]; rfl
          · exact Or.inr ⟨0, (henter q σ hu (Or.inl hσb)).symm⟩
        · exact Or.inl hu
    -- Every `(i, j) : Fin m × Fin n` lies in the `a`-orbit of `(fA, fB)`!
    let α := fun i => A.delta i a
    let β := fun j => B.delta j a
    rcases orbit_preperiod_period α fA with ⟨tA, LA, hLA1, hLAle, hAper⟩
    rcases orbit_preperiod_period β fB with ⟨tB, LB, hLB1, hLBle, hBper⟩
    rw [Fintype.card_fin] at hLAle hLBle
    let T₀ := max tA tB
    let L := Nat.lcm LA LB
    have hLpos : 1 ≤ L := Nat.pos_of_ne_zero (Nat.lcm_ne_zero (by omega) (by omega))
    have hcov : (Finset.univ : Finset (Fin m × Fin n)) ⊆
        (Finset.range (T₀ + L)).image fun t => (α^[t] fA, β^[t] fB) := by
      intro ⟨i, j⟩ _
      rcases hall_reach (i, j, Finset.univ) (Finset.mem_filter.mpr ⟨Finset.mem_univ _, fun _ => Finset.mem_univ _⟩) with ⟨w, hw⟩
      rcases hreach_a w R.start (Or.inl hstart_nu) with hnu | ⟨t, ht⟩
      · exact absurd (by rw [hw]) hnu
      · rw [hw, hiter_a t] at ht
        injection ht with ei e2; injection e2 with ej _
        have hred : ∀ s : ℕ, ∃ r < T₀ + L, α^[r] fA = α^[s] fA ∧ β^[r] fB = β^[s] fB := by
          intro s
          by_cases hs : s < T₀
          · exact ⟨s, by omega, rfl, rfl⟩
          · let r := T₀ + (s - T₀) % L
            let q := (s - T₀) / L
            have hdm := Nat.div_add_mod (s - T₀) L
            have hcm : q * L = L * q := mul_comm _ _
            have hs_eq : s = r + q * L := by dsimp [r]; rw [hcm]; dsimp [q] at *; omega
            rcases Nat.dvd_lcm_left LA LB with ⟨kA, hkA⟩
            rcases Nat.dvd_lcm_right LA LB with ⟨kB, hkB⟩
            refine ⟨r, by dsimp [r]; have := Nat.mod_lt (s - T₀) (by omega : 0 < L); omega, ?_, ?_⟩
            · rw [hs_eq, show q * L = (q * kA) * LA by dsimp [L]; rw [hkA]; ring]
              exact (iterate_add_mul α fA tA LA hAper (q * kA) r (by dsimp [r, T₀]; omega)).symm
            · rw [hs_eq, show q * L = (q * kB) * LB by dsimp [L]; rw [hkB]; ring]
              exact (iterate_add_mul β fB tB LB hBper (q * kB) r (by dsimp [r, T₀]; omega)).symm
        rcases hred t with ⟨r, hr, ea, eb⟩
        exact Finset.mem_image.mpr ⟨r, Finset.mem_range.mpr hr, Prod.ext (ea.trans ei) (eb.trans ej)⟩
    have hcard : m * n ≤ T₀ + L := by
      have := (Finset.card_le_card hcov).trans Finset.card_image_le
      simpa using this
    have hL_le : L ≤ LA * LB := Nat.le_of_dvd (Nat.mul_pos (by omega) (by omega)) (Nat.lcm_dvd_mul LA LB)
    have htA0 : tA = 0 := by
      by_contra hne
      rcases le_or_gt tB tA with h | h
      · have hT : T₀ = tA := max_eq_left h
        have h1 : LA * LB ≤ (m - tA) * n := Nat.mul_le_mul (by omega) (by omega)
        have h2 : (m - tA) * n + tA * n = m * n := by rw [← Nat.add_mul, Nat.sub_add_cancel (by omega)]
        have h3 : 2 * tA ≤ tA * n := by rw [mul_comm]; exact Nat.mul_le_mul_left tA hn
        omega
      · have hT : T₀ = tB := max_eq_right h.le
        have h1 : LA * LB ≤ m * (n - tB) := Nat.mul_le_mul (by omega) (by omega)
        have h2 : m * (n - tB) + m * tB = m * n := by rw [← Nat.mul_add, Nat.sub_add_cancel (by omega)]
        have h3 : 2 * tB ≤ m * tB := Nat.mul_le_mul_right tB hm
        omega
    have htB0 : tB = 0 := by
      by_contra hne
      have hT : T₀ = tB := by dsimp [T₀]; omega
      have h1 : LA * LB ≤ m * (n - tB) := Nat.mul_le_mul (by omega) (by omega)
      have h2 : m * (n - tB) + m * tB = m * n := by rw [← Nat.mul_add, Nat.sub_add_cancel (by omega)]
      have h3 : 2 * tB ≤ m * tB := Nat.mul_le_mul_right tB hm
      omega
    have hT0 : T₀ = 0 := by dsimp [T₀]; omega
    have hLA_eq : LA = m := by
      by_contra hne
      have h1 : LA * LB ≤ (m - 1) * n := Nat.mul_le_mul (by omega) (by omega)
      have h2 : (m - 1) * n + n = m * n := by rw [Nat.sub_mul, one_mul, Nat.sub_add_cancel (Nat.le_mul_of_pos_left _ (by omega))]
      omega
    have hLB_eq : LB = n := by
      by_contra hne
      have h1 : LA * LB ≤ m * (n - 1) := Nat.mul_le_mul (by omega) (by omega)
      have h2 : m * (n - 1) + m = m * n := by rw [Nat.mul_sub, mul_one, Nat.sub_add_cancel (Nat.le_mul_of_pos_right _ (by omega))]
      omega
    have hgcd_l : Nat.gcd m n * L = m * n := by rw [← hLA_eq, ← hLB_eq]; exact Nat.gcd_mul_lcm LA LB
    have h2L : 2 * L ≤ Nat.gcd m n * L := Nat.mul_le_mul_right L (by omega)
    omega
  · -- Subcase 2a: NO letter is bijective on `Fin p` → only `qStar` in `Q` can be reached!
    push Not at ha_ex
    rcases (Finset.card_pos.mp (by rw [Finset.card_erase_of_mem (Finset.mem_univ _)]; simp; omega) : ((Finset.univ : Finset (Fin m)).erase fA).Nonempty) with ⟨fA', hfA'⟩
    have hfA'ne : fA' ≠ fA := (Finset.mem_erase.mp hfA').1
    rcases hall_reach (fA', fB, Finset.univ) (Finset.mem_filter.mpr ⟨Finset.mem_univ _, fun _ => Finset.mem_univ _⟩) with ⟨w, hw⟩
    rcases w.eq_nil_or_concat with rfl | ⟨u, σ, rfl⟩
    · exact hstart_nu (congrArg (fun q => q.2.2) hw)
    · rw [List.concat_eq_append, R.run_append] at hw
      have hnb : ¬ Function.Bijective (fun r => C.delta r σ) :=
        if h : σ = b then h ▸ hb_nbij else ha_ex σ h
      have hq := hclaim σ hnb (R.run R.start u) (congrArg (fun q => q.2.2) hw)
      exact hfA'ne (congrArg Prod.fst (hw.symm.trans hq))

end OpenMath.Caron170703174Abintc3letters
