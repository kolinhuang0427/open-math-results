import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Sum
import Mathlib.Tactic

/-!
# Nondeterministic Complementation of Factor- and Subword-Convex Languages (`nsc(L^c) ≤ 2^n - 1`)

Formalization of `targets/hospodar-2017-convex-nfa-complement/PROOF.md`, resolving the conjecture of
M. Hospodár, G. Jirásková, and P. Mlynárčik (*"Nondeterministic complexity in subclasses of convex
languages"*, *CIAA 2017* / *Theoretical Computer Science* 787 (2019), 89–110, p. 20):
> *"we conjecture that the upper bound `2^n` cannot be met by any factor-convex language."*

## Main Theorems

1. **`subwordConvex_implies_factorConvex` & `factorConvex_implies_prefix_and_suffix`:**
   Standard hierarchy between `IsSubwordConvex`, `IsFactorConvex`, `IsPrefixConvex`, and
   `IsSuffixConvex`.
2. **`theorem1_prefix_suffix_convex_complement_le`:** For every integer `n ≥ 3`, every alphabet `Σ`,
   and every single-initial-state `n`-state NFA `N` accepting a language `L` that is both
   prefix-convex and suffix-convex, there exists a single-initial-state NFA `M` on `Fin k`
   with `k ≤ 2 ^ n - 1` states accepting `L^c`.
3. **`corollary_factor_and_subword_convex`:** Immediate specialization to all factor-convex and
   all subword-convex regular languages accepted by an `n`-state NFA (`n ≥ 3`).
4. **`theorem_sharpness_n2`:** At `n = 2`, the 2-state ternary NFA `N₂` accepts a subword-convex
   (hence factor-convex) language `L(N₂)` for which every single-initial-state NFA accepting
   `L(N₂)^c` has at least `4 = 2^2` states (proved via an explicit 4-pair fooling set).

*Scope note:* Remark 2's concrete improved lower bounds at `n = 3` (`≥ 6`) and `n = 4` (`≥ 10`) are
not duplicated here; this file formalizes the full main theorem, corollary, and `n = 2` sharpness.
-/

namespace OpenMath.Hospodar2017ConvexNfaComplement

/-! ## Section 1: NFAs, DFAs, Subset/Reversal Constructions, and Convexity Predicates -/

/-- A single-initial-state nondeterministic finite automaton `(Q, Alph, δ, s, F)` (`HM19` §2). -/
structure NFA (Q Alph : Type*) where
  delta : Q → Alph → Finset Q
  start : Q
  accept : Finset Q

def NFA.stepSet {Q Alph : Type*} [DecidableEq Q] (N : NFA Q Alph) (S : Finset Q) (a : Alph) : Finset Q :=
  S.biUnion (fun q => N.delta q a)

def NFA.runSet {Q Alph : Type*} [DecidableEq Q] (N : NFA Q Alph) (S : Finset Q) (w : List Alph) : Finset Q :=
  w.foldl N.stepSet S

def NFA.acceptsFrom {Q Alph : Type*} [DecidableEq Q] (N : NFA Q Alph) (S : Finset Q) (w : List Alph) : Prop :=
  (N.runSet S w ∩ N.accept).Nonempty

def NFA.accepts {Q Alph : Type*} [DecidableEq Q] (N : NFA Q Alph) (w : List Alph) : Prop :=
  N.acceptsFrom {N.start} w

lemma NFA.runSet_nil {Q Alph : Type*} [DecidableEq Q] (N : NFA Q Alph) (S : Finset Q) :
    N.runSet S [] = S := rfl

lemma NFA.runSet_cons {Q Alph : Type*} [DecidableEq Q] (N : NFA Q Alph) (S : Finset Q) (a : Alph) (w : List Alph) :
    N.runSet S (a :: w) = N.runSet (N.stepSet S a) w := rfl

lemma NFA.runSet_append {Q Alph : Type*} [DecidableEq Q] (N : NFA Q Alph) (S : Finset Q) (u v : List Alph) :
    N.runSet S (u ++ v) = N.runSet (N.runSet S u) v :=
  List.foldl_append

lemma NFA.mem_stepSet {Q Alph : Type*} [DecidableEq Q] (N : NFA Q Alph) (S : Finset Q) (a : Alph) (q : Q) :
    q ∈ N.stepSet S a ↔ ∃ p ∈ S, q ∈ N.delta p a :=
  Finset.mem_biUnion

/-- Reversed transition relation `q ·_R a = {p ∈ Q | q ∈ p · a}`. -/
def NFA.revDelta {Q Alph : Type*} [Fintype Q] [DecidableEq Q] (N : NFA Q Alph) (q : Q) (a : Alph) : Finset Q :=
  Finset.univ.filter (fun p => q ∈ N.delta p a)

def NFA.revStep {Q Alph : Type*} [Fintype Q] [DecidableEq Q] (N : NFA Q Alph) (T : Finset Q) (a : Alph) :
    Finset Q :=
  T.biUnion (fun q => N.revDelta q a)

def NFA.revRun {Q Alph : Type*} [Fintype Q] [DecidableEq Q] (N : NFA Q Alph) (T : Finset Q) (w : List Alph) :
    Finset Q :=
  w.foldl N.revStep T

lemma NFA.mem_revStep {Q Alph : Type*} [Fintype Q] [DecidableEq Q] (N : NFA Q Alph)
    (T : Finset Q) (a : Alph) (p : Q) :
    p ∈ N.revStep T a ↔ ∃ q ∈ T, q ∈ N.delta p a := by
  simp [NFA.revStep, NFA.revDelta]

lemma NFA.revRun_append {Q Alph : Type*} [Fintype Q] [DecidableEq Q] (N : NFA Q Alph)
    (T : Finset Q) (u v : List Alph) :
    N.revRun T (u ++ v) = N.revRun (N.revRun T u) v :=
  List.foldl_append

lemma NFA.revRun_mem_iff {Q Alph : Type*} [Fintype Q] [DecidableEq Q] (N : NFA Q Alph) :
    ∀ (w : List Alph) (p q : Q), p ∈ N.revRun {q} w ↔ q ∈ N.runSet {p} w.reverse
  | [], p, q => by simp [NFA.revRun, NFA.runSet, eq_comm]
  | a :: rest, p, q => by
    simp only [NFA.revRun, List.foldl_cons, List.reverse_cons, NFA.runSet_append]
    change p ∈ N.revRun (N.revStep {q} a) rest ↔ q ∈ N.stepSet (N.runSet {p} rest.reverse) a
    have hbi : ∀ (u : List Alph) (T : Finset Q) (x : Q),
        x ∈ N.revRun T u ↔ ∃ t ∈ T, x ∈ N.revRun {t} u := by
      intro u
      induction u with
      | nil => intro T x; simp [NFA.revRun]
      | cons b bs ih =>
        intro T x
        change x ∈ N.revRun (N.revStep T b) bs ↔ ∃ t ∈ T, x ∈ N.revRun (N.revStep {t} b) bs
        rw [ih (N.revStep T b)]
        constructor
        · rintro ⟨r, hr, hrx⟩
          rcases (N.mem_revStep T b r).mp hr with ⟨t, ht, hrt⟩
          exact ⟨t, ht, (ih _ x).mpr ⟨r, (N.mem_revStep {t} b r).mpr ⟨t, Finset.mem_singleton_self t, hrt⟩, hrx⟩⟩
        · rintro ⟨t, ht, hx⟩
          rcases (ih _ x).mp hx with ⟨r, hr, hrx⟩
          rcases (N.mem_revStep {t} b r).mp hr with ⟨t', ht', hrt⟩
          rw [Finset.mem_singleton.mp ht'] at hrt
          exact ⟨r, (N.mem_revStep T b r).mpr ⟨t, ht, hrt⟩, hrx⟩
    rw [hbi rest (N.revStep {q} a) p, N.mem_stepSet]
    constructor
    · rintro ⟨r, hr, hpr⟩
      rcases (N.mem_revStep {q} a r).mp hr with ⟨q', hq', hqr⟩
      rw [Finset.mem_singleton.mp hq'] at hqr
      exact ⟨r, (N.revRun_mem_iff rest p r).mp hpr, hqr⟩
    · rintro ⟨r, hpr, hqr⟩
      exact ⟨r, (N.mem_revStep {q} a r).mpr ⟨q, Finset.mem_singleton_self q, hqr⟩,
        (N.revRun_mem_iff rest p r).mpr hpr⟩

lemma NFA.revRun_biUnion_mem {Q Alph : Type*} [Fintype Q] [DecidableEq Q] (N : NFA Q Alph)
    (T : Finset Q) (w : List Alph) (p : Q) :
    p ∈ N.revRun T w ↔ (N.runSet {p} w.reverse ∩ T).Nonempty := by
  induction w generalizing T with
  | nil => simp [NFA.revRun, NFA.runSet, Finset.Nonempty]
  | cons a rest ih =>
    change p ∈ N.revRun (N.revStep T a) rest ↔ _
    rw [ih, List.reverse_cons, NFA.runSet_append]
    change (N.runSet {p} rest.reverse ∩ N.revStep T a).Nonempty ↔
      (N.stepSet (N.runSet {p} rest.reverse) a ∩ T).Nonempty
    constructor
    · rintro ⟨r, hr⟩
      rcases Finset.mem_inter.mp hr with ⟨hr1, hr2⟩
      rcases (N.mem_revStep T a r).mp hr2 with ⟨q, hq, hrq⟩
      exact ⟨q, Finset.mem_inter.mpr ⟨(N.mem_stepSet _ a q).mpr ⟨r, hr1, hrq⟩, hq⟩⟩
    · rintro ⟨q, hq⟩
      rcases Finset.mem_inter.mp hq with ⟨hq1, hq2⟩
      rcases (N.mem_stepSet _ a q).mp hq1 with ⟨r, hr, hrq⟩
      exact ⟨r, Finset.mem_inter.mpr ⟨hr, (N.mem_revStep T a r).mpr ⟨q, hq2, hrq⟩⟩⟩

lemma NFA.start_mem_revRun_accept_iff {Q Alph : Type*} [Fintype Q] [DecidableEq Q] (N : NFA Q Alph)
    (w : List Alph) :
    N.start ∈ N.revRun N.accept w ↔ N.accepts w.reverse :=
  N.revRun_biUnion_mem N.accept w N.start

/-- Complete deterministic finite automaton. -/
structure DFA (P Alph : Type*) where
  step : P → Alph → P
  start : P
  accept : Finset P

def DFA.runFrom {P Alph : Type*} (D : DFA P Alph) (p : P) (w : List Alph) : P :=
  w.foldl D.step p

def DFA.accepts {P Alph : Type*} (D : DFA P Alph) (w : List Alph) : Prop :=
  D.runFrom D.start w ∈ D.accept

/-- Any complete DFA yields a single-initial-state NFA on the same state type. -/
def DFA.toNFA {P Alph : Type*} (D : DFA P Alph) : NFA P Alph where
  delta p a := {D.step p a}
  start := D.start
  accept := D.accept

lemma DFA.toNFA_accepts {P Alph : Type*} [DecidableEq P] (D : DFA P Alph) (w : List Alph) :
    D.toNFA.accepts w ↔ D.accepts w := by
  have hrun : ∀ (u : List Alph) (p : P), D.toNFA.runSet {p} u = {D.runFrom p u} := by
    intro u
    induction u with
    | nil => intro p; rfl
    | cons a rest ih =>
      intro p
      change D.toNFA.runSet (D.toNFA.stepSet {p} a) rest = {D.runFrom (D.step p a) rest}
      have : D.toNFA.stepSet {p} a = {D.step p a} := by simp [NFA.stepSet, DFA.toNFA]
      rw [this, ih]
  unfold NFA.accepts NFA.acceptsFrom DFA.accepts
  change (D.toNFA.runSet {D.start} w ∩ D.accept).Nonempty ↔ _
  rw [hrun w D.start]
  simp [Finset.Nonempty]

/-- Relabeling an NFA along an equivalence `e : P ≃ R` preserves its accepted language. -/
def NFA.relabel {P R Alph : Type*} [DecidableEq R] (e : P ≃ R) (M : NFA P Alph) : NFA R Alph where
  delta r a := (M.delta (e.symm r) a).image e
  start := e M.start
  accept := M.accept.image e

lemma NFA.relabel_accepts {P R Alph : Type*} [DecidableEq P] [DecidableEq R]
    (e : P ≃ R) (M : NFA P Alph) (w : List Alph) :
    (M.relabel e).accepts w ↔ M.accepts w := by
  have hrun : ∀ (u : List Alph) (S : Finset P), (M.relabel e).runSet (S.image e) u = (M.runSet S u).image e := by
    intro u
    induction u with
    | nil => intro S; rfl
    | cons a rest ih =>
      intro S
      rw [NFA.runSet_cons, NFA.runSet_cons, ← ih (M.stepSet S a)]
      congr 1; ext r
      simp only [NFA.stepSet, NFA.relabel, Finset.mem_biUnion, Finset.mem_image]
      exact ⟨fun ⟨_, ⟨a₁, h₁, rfl⟩, a₂, h₂, h₃⟩ => ⟨a₂, ⟨a₁, h₁, by simpa using h₂⟩, h₃⟩,
             fun ⟨a₂, ⟨a₁, h₁, h₂⟩, h₃⟩ => ⟨e a₁, ⟨a₁, h₁, rfl⟩, a₂, by simpa using h₂, h₃⟩⟩
  unfold NFA.accepts NFA.acceptsFrom
  rw [show ({(M.relabel e).start} : Finset R) = ({M.start} : Finset P).image e by simp [NFA.relabel],
      hrun w {M.start}]
  simp only [NFA.relabel, Finset.Nonempty, Finset.mem_inter, Finset.mem_image]
  constructor
  · rintro ⟨_, ⟨p, hp, rfl⟩, ⟨q, hq, heq⟩⟩
    exact ⟨q, (e.injective heq) ▸ hp, hq⟩
  · rintro ⟨p, hp, hpa⟩
    exact ⟨e p, ⟨p, hp, rfl⟩, ⟨p, hpa, rfl⟩⟩

/-- Prefix-, suffix-, factor-, and subword-convexity of languages (`PROOF.md` §1). -/
def IsPrefixConvex {Alph : Type*} (L : List Alph → Prop) : Prop :=
  ∀ u x y : List Alph, L u → L (u ++ x ++ y) → L (u ++ x)

def IsSuffixConvex {Alph : Type*} (L : List Alph → Prop) : Prop :=
  ∀ x u y : List Alph, L y → L (x ++ u ++ y) → L (u ++ y)

def IsFactor {Alph : Type*} (u v : List Alph) : Prop :=
  ∃ p q : List Alph, p ++ u ++ q = v

def IsFactorConvex {Alph : Type*} (L : List Alph → Prop) : Prop :=
  ∀ u v w : List Alph, L u → L w → IsFactor u v → IsFactor v w → L v

def IsSubwordConvex {Alph : Type*} (L : List Alph → Prop) : Prop :=
  ∀ u v w : List Alph, L u → L w → List.Sublist u v → List.Sublist v w → L v

theorem subwordConvex_implies_factorConvex {Alph : Type*} {L : List Alph → Prop}
    (h : IsSubwordConvex L) : IsFactorConvex L := by
  intro u v w hu hw ⟨p₁, q₁, h1⟩ ⟨p₂, q₂, h2⟩
  have hs1 : List.Sublist u v := by
    rw [← h1]
    exact (List.sublist_append_right p₁ u).trans (List.sublist_append_left _ q₁)
  have hs2 : List.Sublist v w := by
    rw [← h2]
    exact (List.sublist_append_right p₂ v).trans (List.sublist_append_left _ q₂)
  exact h u v w hu hw hs1 hs2

theorem factorConvex_implies_prefix_and_suffix {Alph : Type*} {L : List Alph → Prop}
    (h : IsFactorConvex L) : IsPrefixConvex L ∧ IsSuffixConvex L := by
  constructor
  · intro u x y hu huxy
    exact h u (u ++ x) (u ++ x ++ y) hu huxy ⟨[], x, by simp⟩ ⟨[], y, by simp⟩
  · intro x u y hy hxuy
    exact h y (u ++ y) (x ++ u ++ y) hy hxuy ⟨u, [], by simp⟩ ⟨x, [], by simp [List.append_assoc]⟩

/-! ## Section 2: Automaton-Size Reductions (Merging, Reachable Subset, Reversal) -/

/-- Convert any finite-state NFA `M` into one on `Fin (Fintype.card P)`. -/
lemma exists_fin_nfa_of_nfa {P Alph : Type*} [Fintype P] [DecidableEq P] (M : NFA P Alph) :
    ∃ (k : ℕ) (M' : NFA (Fin k) Alph), k = Fintype.card P ∧ ∀ w, M'.accepts w ↔ M.accepts w :=
  ⟨Fintype.card P, M.relabel (Fintype.equivFin P), rfl, M.relabel_accepts (Fintype.equivFin P)⟩

/-- Given a DFA `D` on `P`, if two distinct states `p₁ ≠ p₂` are language-equivalent,
    merging `p₂` into `p₁` yields a DFA on `{p // p ≠ p₂}` accepting the same language. -/
lemma exists_dfa_merge_equiv {P Alph : Type*} [Fintype P] [DecidableEq P] (D : DFA P Alph)
    {p₁ p₂ : P} (hne : p₁ ≠ p₂)
    (heq : ∀ v : List Alph, D.runFrom p₁ v ∈ D.accept ↔ D.runFrom p₂ v ∈ D.accept) :
    ∃ D' : DFA {p : P // p ≠ p₂} Alph, ∀ w, D'.accepts w ↔ D.accepts w := by
  let proj : P → {p : P // p ≠ p₂} := fun p => if h : p = p₂ then ⟨p₁, hne⟩ else ⟨p, h⟩
  have hproj_eq : ∀ p : P, ∀ v : List Alph,
      D.runFrom (proj p).1 v ∈ D.accept ↔ D.runFrom p v ∈ D.accept := by
    intro p v; dsimp [proj]; split_ifs with h
    · subst h; exact heq v
    · rfl
  let D' : DFA {p : P // p ≠ p₂} Alph :=
    { step := fun q a => proj (D.step q.1 a)
      start := proj D.start
      accept := Finset.univ.filter (fun q => q.1 ∈ D.accept) }
  have hsim : ∀ (u v : List Alph) (p : {p : P // p ≠ p₂}),
      D.runFrom (D'.runFrom p u).1 v ∈ D.accept ↔ D.runFrom p.1 (u ++ v) ∈ D.accept := by
    intro u
    induction u with
    | nil => intro v p; rfl
    | cons a rest ih =>
      intro v p
      change D.runFrom (D'.runFrom (proj (D.step p.1 a)) rest).1 v ∈ D.accept ↔ _
      rw [ih v (proj (D.step p.1 a))]
      exact hproj_eq (D.step p.1 a) (rest ++ v)
  refine ⟨D', fun w => ?_⟩
  have h1 : D'.accepts w ↔ D.runFrom (D'.runFrom (proj D.start) w).1 [] ∈ D.accept := by
    simp [DFA.accepts, D', DFA.runFrom]
  rw [h1, hsim w [] (proj D.start), List.append_nil, hproj_eq D.start w]
  rfl

/-- Reversal construction (`PROOF.md` Step 2): from a DFA `D_R` on `P` accepting `(L^R)^c`,
    build a single-initial-state NFA `M` on `P ⊕ Unit` of size `|P| + 1` accepting `L^c`. -/
lemma exists_rev_nfa_of_dfa {P Alph : Type*} [Fintype P] [DecidableEq P]
    (D_R : DFA P Alph) {L : List Alph → Prop} (hDR : ∀ w, D_R.accepts w ↔ ¬ L w.reverse) :
    ∃ M : NFA (P ⊕ Unit) Alph, ∀ w, M.accepts w ↔ ¬ L w := by
  let M : NFA (P ⊕ Unit) Alph :=
    { delta := fun q a =>
        match q with
        | .inl p => (Finset.univ.filter (fun p' : P => D_R.step p' a = p)).image Sum.inl
        | .inr () => (Finset.univ.filter (fun p' : P => D_R.step p' a ∈ D_R.accept)).image Sum.inl
      start := .inr ()
      accept := if D_R.start ∈ D_R.accept then {.inl D_R.start, .inr ()} else {.inl D_R.start} }
  have hrun_inl : ∀ (u : List Alph) (S : Finset P) (r : P ⊕ Unit),
      r ∈ M.runSet (S.image Sum.inl) u ↔ ∃ p : P, r = .inl p ∧ D_R.runFrom p u.reverse ∈ S := by
    intro u
    induction u with
    | nil =>
      intro S r
      simp only [List.reverse_nil, NFA.runSet, List.foldl_nil, Finset.mem_image, DFA.runFrom]
      exact ⟨fun ⟨p, hp, hr⟩ => ⟨p, hr.symm, hp⟩, fun ⟨p, hr, hp⟩ => ⟨p, hp, hr.symm⟩⟩
    | cons a rest ih =>
      intro S r
      have hstep : M.stepSet (S.image Sum.inl) a =
          (Finset.univ.filter (fun p' : P => D_R.step p' a ∈ S)).image Sum.inl := by
        ext x; simp [NFA.stepSet, M]
      rw [NFA.runSet_cons, hstep, ih]
      simp only [Finset.mem_filter, Finset.mem_univ, true_and, List.reverse_cons, DFA.runFrom,
        List.foldl_append, List.foldl_cons, List.foldl_nil]
  refine ⟨M, fun w => ?_⟩
  cases w with
  | nil =>
    have h0 := hDR []
    simp only [List.reverse_nil, DFA.accepts, DFA.runFrom, List.foldl_nil] at h0
    rw [← h0]
    unfold NFA.accepts NFA.acceptsFrom
    simp only [NFA.runSet_nil, M]
    split_ifs with hs <;> simp [Finset.Nonempty, hs]
  | cons a rest =>
    have hfirst : M.stepSet {M.start} a =
        (Finset.univ.filter (fun p' : P => D_R.step p' a ∈ D_R.accept)).image Sum.inl := by
      ext x; simp [NFA.stepSet, M]
    have hacc : M.accepts (a :: rest) ↔ D_R.accepts (a :: rest).reverse := by
      unfold NFA.accepts NFA.acceptsFrom
      rw [NFA.runSet_cons, hfirst]
      constructor
      · rintro ⟨r, hr⟩
        rcases Finset.mem_inter.mp hr with ⟨hr1, hr2⟩
        rcases (hrun_inl rest _ r).mp hr1 with ⟨p, rfl, hp⟩
        have hpeq : p = D_R.start := by
          dsimp [M] at hr2; split_ifs at hr2 <;> simp at hr2 <;> exact hr2
        subst hpeq
        simpa [DFA.accepts, DFA.runFrom, List.reverse_cons, List.foldl_append] using hp
      · intro h
        refine ⟨.inl D_R.start, Finset.mem_inter.mpr ⟨?_, ?_⟩⟩
        · exact (hrun_inl rest _ _).mpr ⟨D_R.start, rfl, by
            simpa [DFA.accepts, DFA.runFrom, List.reverse_cons, List.foldl_append] using h⟩
        · dsimp [M]; split_ifs <;> simp
    rw [hacc, hDR, List.reverse_reverse]

/-- Reaching a target predicate `P` from a starting element not satisfying `P` gives a boundary
    transition `S ∉ P, step S a ∈ P` (with `S` reachable). -/
lemma exists_boundary_step {α Alph : Type*} (step : α → Alph → α) (s₀ : α) (P : α → Prop)
    (hs₀ : ¬ P s₀) {w : List Alph} (hw : P (w.foldl step s₀)) :
    ∃ (u : List Alph) (a : Alph), ¬ P (u.foldl step s₀) ∧ P (step (u.foldl step s₀) a) := by
  induction w using List.reverseRecOn with
  | nil => exact absurd hw hs₀
  | append_singleton u a ih =>
    rw [List.foldl_append, List.foldl_cons, List.foldl_nil] at hw
    by_cases hu : P (u.foldl step s₀)
    · exact ih hu
    · exact ⟨u, a, hu, hw⟩

/-! ## Section 3: Main Theorem (`nsc(L^c) ≤ 2^n - 1` for All `n ≥ 3`) -/

private lemma card_ge_of_no_small_fin_nfa {P Alph : Type*} [Fintype P] [DecidableEq P]
    {L : List Alph → Prop} {B : ℕ}
    (hno : ∀ (k : ℕ) (M : NFA (Fin k) Alph), k ≤ B - 1 →
      ∃ w, M.accepts w ∧ ¬ L w ∨ ¬ M.accepts w ∧ L w)
    (M : NFA P Alph) (hM : ∀ w, M.accepts w ↔ L w) : B ≤ Fintype.card P := by
  rcases exists_fin_nfa_of_nfa M with ⟨k, M', rfl, hM'⟩
  by_contra hlt
  rcases hno (Fintype.card P) M' (by omega) with ⟨w, hw⟩
  have heq := (hM' w).trans (hM w)
  rcases hw with ⟨h1, h2⟩ | ⟨h1, h2⟩ <;> tauto

/-- **Main Theorem (`PROOF.md` Theorem 1):**
    For every finite type `Q` with `n := |Q| ≥ 3`, every alphabet `Alph`, and every single-initial-state
    NFA `N` on `Q` whose language is both prefix-convex and suffix-convex, there exists a
    single-initial-state NFA on `k ≤ 2 ^ n - 1` states accepting the complement language `L(N)^c`. -/
theorem theorem1_prefix_suffix_convex_complement_le {Q Alph : Type*} [Fintype Q] [DecidableEq Q]
    (hn : 3 ≤ Fintype.card Q) (N : NFA Q Alph)
    (hpre : IsPrefixConvex N.accepts) (hsuf : IsSuffixConvex N.accepts) :
    ∃ (k : ℕ) (M : NFA (Fin k) Alph), k ≤ 2 ^ Fintype.card Q - 1 ∧
      ∀ w : List Alph, M.accepts w ↔ ¬ N.accepts w := by
  classical
  set n := Fintype.card Q
  have h2n_ge : 8 ≤ 2 ^ n := by
    calc 8 = 2 ^ 3 := by norm_num
      _ ≤ 2 ^ n := Nat.pow_le_pow_right (by omega) hn
  by_contra hno
  push Not at hno
  have hno' : ∀ (k : ℕ) (M : NFA (Fin k) Alph), k ≤ 2 ^ n - 1 →
      ∃ w, M.accepts w ∧ ¬ (¬ N.accepts w) ∨ ¬ M.accepts w ∧ ¬ N.accepts w := by
    intro k M hk; rcases hno k M hk with ⟨w, hw⟩; exact ⟨w, by simpa using hw⟩
  -- Complement subset DFA `D_c = D(N)^c` on `Finset Q`
  let Dc : DFA (Finset Q) Alph :=
    { step := N.stepSet
      start := {N.start}
      accept := Finset.univ.filter (fun S => ¬ (S ∩ N.accept).Nonempty) }
  have hDc_acc : ∀ w : List Alph, Dc.accepts w ↔ ¬ N.accepts w := fun w => by
    simp [DFA.accepts, DFA.runFrom, Dc, NFA.accepts, NFA.acceptsFrom, NFA.runSet]
  have hcard_finset : Fintype.card (Finset Q) = 2 ^ n := Fintype.card_finset
  -- Step 1(F1): Every subset `S : Finset Q` is reachable from `{N.start}` in `D(N)`.
  have hF1 : ∀ S : Finset Q, ∃ w : List Alph, N.runSet {N.start} w = S := by
    intro S
    by_contra hunreach
    let R : Finset (Finset Q) := Finset.univ.filter (fun T => ∃ w, N.runSet {N.start} w = T)
    have hSnot : S ∉ R := fun h => hunreach (Finset.mem_filter.mp h).2
    have hR_lt : Fintype.card {T // T ∈ R} < 2 ^ n := by
      rw [Fintype.card_coe, ← hcard_finset]
      exact Finset.card_lt_card (Finset.ssubset_iff_subset_ne.mpr
        ⟨Finset.subset_univ _, fun hEq => hSnot (hEq ▸ Finset.mem_univ S)⟩)
    let Dr : DFA {T // T ∈ R} Alph :=
      { step := fun T a => ⟨N.stepSet T.1 a, Finset.mem_filter.mpr ⟨Finset.mem_univ _, by
          rcases (Finset.mem_filter.mp T.2).2 with ⟨u, hu⟩
          exact ⟨u ++ [a], by rw [N.runSet_append, hu]; rfl⟩⟩⟩
        start := ⟨{N.start}, Finset.mem_filter.mpr ⟨Finset.mem_univ _, ⟨[], rfl⟩⟩⟩
        accept := Finset.univ.filter (fun T => ¬ (T.1 ∩ N.accept).Nonempty) }
    have hDr_run : ∀ (w : List Alph) (T : {T // T ∈ R}), (Dr.runFrom T w).1 = N.runSet T.1 w := by
      intro w; induction w with
      | nil => intro T; rfl
      | cons a rest ih => intro T; exact ih _
    have hDr_acc : ∀ w, Dr.toNFA.accepts w ↔ ¬ N.accepts w := fun w => by
      rw [Dr.toNFA_accepts]; unfold DFA.accepts
      simp only [Dr, Finset.mem_filter, Finset.mem_univ, true_and]
      rw [show (Dr.runFrom ⟨{N.start}, _⟩ w).1 = N.runSet {N.start} w from hDr_run w Dr.start]
      rfl
    have := card_ge_of_no_small_fin_nfa hno' Dr.toNFA hDr_acc
    omega
  -- Step 1(F2): All `2^n` subsets of `Q` are pairwise distinguishable in `D(N)`.
  have hF2 : ∀ S₁ S₂ : Finset Q, S₁ ≠ S₂ →
      ¬ (∀ v : List Alph, N.acceptsFrom S₁ v ↔ N.acceptsFrom S₂ v) := by
    intro S₁ S₂ hne heq
    have heq' : ∀ v : List Alph, Dc.runFrom S₁ v ∈ Dc.accept ↔ Dc.runFrom S₂ v ∈ Dc.accept := fun v => by
      simp only [Dc, Finset.mem_filter, Finset.mem_univ, true_and]
      exact not_congr (heq v)
    rcases exists_dfa_merge_equiv Dc hne heq' with ⟨D', hD'⟩
    have hcard' : Fintype.card {T : Finset Q // T ≠ S₂} = 2 ^ n - 1 := by
      rw [Fintype.card_subtype_compl, Fintype.card_subtype_eq, hcard_finset]
    have := card_ge_of_no_small_fin_nfa hno' D'.toNFA (fun w => (D'.toNFA_accepts w).trans ((hD' w).trans (hDc_acc w)))
    omega
  have hF2_nonempty : ∀ T : Finset Q, T.Nonempty → ∃ v : List Alph, N.acceptsFrom T v := by
    intro T hTne
    have hne : T ≠ ∅ := Finset.nonempty_iff_ne_empty.mp hTne
    have hdist := hF2 T ∅ hne
    by_contra hall; push Not at hall
    apply hdist; intro v
    have hemp : ¬ N.acceptsFrom ∅ v := by
      have hr : ∀ u : List Alph, N.runSet ∅ u = ∅ := by
        intro u; induction u with
        | nil => rfl
        | cons a rest ih => rw [N.runSet_cons]; simpa [NFA.stepSet] using ih
      simp [NFA.acceptsFrom, hr]
    exact ⟨fun h => absurd h (hall v), fun h => absurd h hemp⟩
  -- Step 0: `N.accept.Nonempty` and `N.start ∉ N.accept`.
  have hF_ne : N.accept.Nonempty := by
    by_contra hemp
    rw [Finset.not_nonempty_iff_eq_empty] at hemp
    let M1 : NFA (Fin 1) Alph := ⟨fun _ _ => {0}, 0, {0}⟩
    have hM1 : ∀ w, M1.accepts w ↔ ¬ N.accepts w := fun w => by
      have hrun : ∀ u : List Alph, M1.runSet {0} u = {0} := by
        intro u; induction u with
        | nil => rfl
        | cons a rest ih => rw [NFA.runSet_cons]; simpa [NFA.stepSet, M1] using ih
      have hna : ¬ N.accepts w := by simp [NFA.accepts, NFA.acceptsFrom, hemp]
      change (M1.runSet {0} w ∩ {0}).Nonempty ↔ ¬ N.accepts w
      rw [hrun]; simp [hna]
    have := card_ge_of_no_small_fin_nfa hno' M1 hM1
    rw [Fintype.card_fin] at this; omega
  have hs_not_F : N.start ∉ N.accept := by
    intro hsF
    have hq_ex : ∃ q : Q, q ≠ N.start := by
      by_contra hall; push Not at hall
      have h1 : Fintype.card Q ≤ 1 := Fintype.card_le_one_iff.mpr fun a b => by
        rw [hall a, hall b]
      omega
    rcases hq_ex with ⟨q, hqs⟩
    have hne : ({N.start} : Finset Q) ≠ {N.start, q} := fun h =>
      hqs (by have := Finset.ext_iff.mp h q; simp at this; exact this)
    rcases hF1 {N.start, q} with ⟨u, hu⟩
    have hu_acc : N.accepts u := ⟨N.start, Finset.mem_inter.mpr (by rw [hu]; exact ⟨by simp, hsF⟩)⟩
    apply hF2 {N.start} {N.start, q} hne
    intro v
    constructor
    · rintro ⟨r, hr⟩
      rcases Finset.mem_inter.mp hr with ⟨hr1, hr2⟩
      have hmono : ∀ (w : List Alph) (A B : Finset Q), A ⊆ B → N.runSet A w ⊆ N.runSet B w := by
        intro w; induction w with
        | nil => intro A B hAB; exact hAB
        | cons a rest ih =>
          intro A B hAB; exact ih _ _ (Finset.biUnion_subset_biUnion_of_subset_left _ hAB)
      exact ⟨r, Finset.mem_inter.mpr ⟨hmono v {N.start} {N.start, q} (by simp) hr1, hr2⟩⟩
    · intro hv
      have huv : N.accepts (u ++ v) := by
        unfold NFA.accepts NFA.acceptsFrom; rwa [N.runSet_append, hu]
      have hnil : N.accepts [] := ⟨N.start, Finset.mem_inter.mpr ⟨by simp [NFA.runSet], hsF⟩⟩
      exact (by simpa using hsuf u v [] hnil (by simpa using huv) : N.accepts v)
  -- Lemma 1: Every `a : Alph` satisfies (A) or (B).
  have hLem1 : ∀ a : Alph,
      (∀ q : Q, N.delta q a = ∅ ∨ (N.delta q a ∩ N.accept).Nonempty) ∨
      (∀ f ∈ N.accept, (N.delta f a ∩ N.accept).Nonempty) := by
    intro a
    by_cases hB : ∀ f ∈ N.accept, (N.delta f a ∩ N.accept).Nonempty
    · exact Or.inr hB
    · left
      push Not at hB
      rcases hB with ⟨f, hfF, hf_empty⟩
      intro q
      let S : Finset Q := {f, q}
      rcases hF1 S with ⟨u, hu⟩
      have hu_acc : N.accepts u := ⟨f, Finset.mem_inter.mpr (by rw [hu]; exact ⟨by simp [S], hfF⟩)⟩
      by_cases hSa : N.stepSet S a = ∅
      · left
        ext r; simp only [Finset.notMem_empty, iff_false]
        intro hr
        have : r ∈ N.stepSet S a := (N.mem_stepSet S a r).mpr ⟨q, by simp [S], hr⟩
        exact Finset.notMem_empty r (hSa ▸ this)
      · right
        have hSa_ne : (N.stepSet S a).Nonempty := Finset.nonempty_iff_ne_empty.mpr hSa
        rcases hF2_nonempty _ hSa_ne with ⟨v, hv⟩
        have huav : N.accepts (u ++ [a] ++ v) := by
          unfold NFA.accepts NFA.acceptsFrom
          rwa [N.runSet_append, N.runSet_append, hu]
        have hua : N.accepts (u ++ [a]) := hpre u [a] v hu_acc huav
        unfold NFA.accepts NFA.acceptsFrom at hua
        rw [N.runSet_append, hu] at hua
        rcases hua with ⟨r, hr⟩
        rcases Finset.mem_inter.mp hr with ⟨hr1, hr2⟩
        rcases (N.mem_stepSet S a r).mp hr1 with ⟨p, hpS, hpr⟩
        rcases Finset.mem_insert.mp hpS with rfl | hpq
        · exact absurd (Finset.mem_inter.mpr ⟨hpr, hr2⟩) (by rw [hf_empty]; exact Finset.notMem_empty r)
        · rw [Finset.mem_singleton.mp hpq] at hpr
          exact ⟨r, Finset.mem_inter.mpr ⟨hpr, hr2⟩⟩
  -- Step 2: Reachable set `RR` of `D(N^R)` misses at most `1` subset of `Q`.
  let RR : Finset (Finset Q) := Finset.univ.filter (fun T => ∃ w : List Alph, N.revRun N.accept w = T)
  have hRR_card : 2 ^ n - 1 ≤ RR.card := by
    let DR : DFA {T // T ∈ RR} Alph :=
      { step := fun T a => ⟨N.revStep T.1 a, Finset.mem_filter.mpr ⟨Finset.mem_univ _, by
          rcases (Finset.mem_filter.mp T.2).2 with ⟨u, hu⟩
          exact ⟨u ++ [a], by rw [N.revRun_append, hu]; rfl⟩⟩⟩
        start := ⟨N.accept, Finset.mem_filter.mpr ⟨Finset.mem_univ _, ⟨[], rfl⟩⟩⟩
        accept := Finset.univ.filter (fun T => N.start ∉ T.1) }
    have hDR_run : ∀ (w : List Alph) (T : {T // T ∈ RR}), (DR.runFrom T w).1 = N.revRun T.1 w := by
      intro w; induction w with
      | nil => intro T; rfl
      | cons a rest ih => intro T; exact ih _
    have hDR_acc : ∀ w, DR.accepts w ↔ ¬ N.accepts w.reverse := fun w => by
      unfold DFA.accepts
      simp only [DR, Finset.mem_filter, Finset.mem_univ, true_and]
      rw [show (DR.runFrom ⟨N.accept, _⟩ w).1 = N.revRun N.accept w from hDR_run w DR.start]
      exact not_congr (N.start_mem_revRun_accept_iff w)
    rcases exists_rev_nfa_of_dfa DR hDR_acc with ⟨M, hM⟩
    have hcardM := card_ge_of_no_small_fin_nfa hno' M hM
    rw [Fintype.card_sum, Fintype.card_coe, Fintype.card_unit] at hcardM
    omega
  have hRR_miss_le1 : ∀ W₁ W₂ : Finset Q, W₁ ∉ RR → W₂ ∉ RR → W₁ = W₂ := by
    intro W₁ W₂ h1 h2
    by_contra hne
    have hsub : RR ⊆ Finset.univ \ {W₁, W₂} := fun T hT =>
      Finset.mem_sdiff.mpr ⟨Finset.mem_univ _, by
        simp only [Finset.mem_insert, Finset.mem_singleton, not_or]
        exact ⟨fun h => h1 (h ▸ hT), fun h => h2 (h ▸ hT)⟩⟩
    have hle := Finset.card_le_card hsub
    rw [Finset.card_sdiff, Finset.inter_univ, Finset.card_univ, hcard_finset,
        Finset.card_pair hne] at hle
    omega
  -- Lemma 2(1) and Lemma 2(2).
  have hLem2_1 : ∀ (a : Alph) (W : Finset Q), W ∈ RR → N.start ∈ W →
      (N.revStep W a).Nonempty → N.start ∈ N.revStep W a := by
    intro a W hWR hsW hne
    rcases (Finset.mem_filter.mp hWR).2 with ⟨u, hu⟩
    have hu_acc : N.accepts u.reverse := (N.start_mem_revRun_accept_iff u).mp (hu.symm ▸ hsW)
    rcases hne with ⟨p, hp⟩
    rcases hF1 {p} with ⟨v, hv⟩
    have hp_v : N.start ∈ N.revRun {p} v.reverse := by
      rw [N.revRun_mem_iff, List.reverse_reverse, hv]; exact Finset.mem_singleton_self p
    have huav_s : N.start ∈ N.revRun N.accept (u ++ [a] ++ v.reverse) := by
      rw [N.revRun_append, N.revRun_append, hu]
      change N.start ∈ N.revRun (N.revStep W a) v.reverse
      rw [N.revRun_biUnion_mem, List.reverse_reverse, hv]
      exact ⟨p, Finset.mem_inter.mpr ⟨Finset.mem_singleton_self p, hp⟩⟩
    have huav : N.accepts (v ++ [a] ++ u.reverse) := by
      have := (N.start_mem_revRun_accept_iff (u ++ [a] ++ v.reverse)).mp huav_s
      simpa [List.append_assoc] using this
    have hau : N.accepts ([a] ++ u.reverse) := hsuf v [a] u.reverse hu_acc huav
    have hua_s : N.start ∈ N.revRun N.accept (u ++ [a]) :=
      (N.start_mem_revRun_accept_iff (u ++ [a])).mpr (by simpa using hau)
    rwa [N.revRun_append, hu] at hua_s
  have hLem2_2 : ∀ (a : Alph) (q₀ : Q), N.start ∉ N.delta N.start a → q₀ ≠ N.start →
      (N.revDelta q₀ a).Nonempty → q₀ ∉ N.delta N.start a →
      ({N.start, q₀} : Finset Q) ∉ RR ∧ ∀ q : Q, q ≠ N.start → q ≠ q₀ → q ∈ N.delta N.start a := by
    intro a q₀ hss hq0s hq0_ne hsq0
    have hW1_not : ({N.start, q₀} : Finset Q) ∉ RR := by
      intro hmem
      have hne : (N.revStep {N.start, q₀} a).Nonempty := by
        rcases hq0_ne with ⟨p, hp⟩
        exact ⟨p, (N.mem_revStep _ a p).mpr ⟨q₀, by simp, (Finset.mem_filter.mp hp).2⟩⟩
      have hs_in := hLem2_1 a {N.start, q₀} hmem (by simp) hne
      rcases (N.mem_revStep _ a N.start).mp hs_in with ⟨r, hr, hsr⟩
      rcases Finset.mem_insert.mp hr with rfl | hr0
      · exact hss hsr
      · exact hsq0 ((Finset.mem_singleton.mp hr0) ▸ hsr)
    refine ⟨hW1_not, fun q hqs hqq0 => ?_⟩
    by_contra hsq
    let W₂ : Finset Q := {N.start, q₀, q}
    have hW2_not : W₂ ∉ RR := by
      intro hmem
      have hne : (N.revStep W₂ a).Nonempty := by
        rcases hq0_ne with ⟨p, hp⟩
        exact ⟨p, (N.mem_revStep _ a p).mpr ⟨q₀, by simp [W₂], (Finset.mem_filter.mp hp).2⟩⟩
      have hs_in := hLem2_1 a W₂ hmem (by simp [W₂]) hne
      rcases (N.mem_revStep _ a N.start).mp hs_in with ⟨r, hr, hsr⟩
      simp only [W₂, Finset.mem_insert, Finset.mem_singleton] at hr
      rcases hr with rfl | rfl | rfl
      · exact hss hsr
      · exact hsq0 hsr
      · exact hsq hsr
    have heq := hRR_miss_le1 {N.start, q₀} W₂ hW1_not hW2_not
    have hq_in : q ∈ ({N.start, q₀} : Finset Q) := heq ▸ by simp [W₂]
    simp [hqs, hqq0] at hq_in
  -- Step 3: Case split on `M = Q \ ({N.start} ∪ N.accept)`.
  let Mid : Finset Q := Finset.univ \ (insert N.start N.accept)
  by_cases hMid : Mid.Nonempty
  · -- Case 1: `Mid ≠ ∅`
    let inU : Finset Q → Prop := fun T => T.Nonempty ∧ T ⊆ Mid
    have hs_not_U : ¬ inU {N.start} := fun ⟨_, hsub⟩ =>
      (Finset.mem_sdiff.mp (hsub (Finset.mem_singleton_self _))).2 (Finset.mem_insert_self _ _)
    rcases hF1 Mid with ⟨wM, hwM⟩
    rcases exists_boundary_step N.stepSet {N.start} inU hs_not_U
        (by rw [show wM.foldl N.stepSet {N.start} = Mid from hwM]; exact ⟨hMid, Finset.Subset.rfl⟩) with
      ⟨u, a, hS_not_U, hT_ne, hT_sub⟩
    set S := N.runSet {N.start} u
    set T := N.stepSet S a
    rcases hT_ne with ⟨y, hyT⟩
    rcases (N.mem_stepSet S a y).mp hyT with ⟨x, hxS, hxy⟩
    have ha_not_A : ¬ (∀ q : Q, N.delta q a = ∅ ∨ (N.delta q a ∩ N.accept).Nonempty) := by
      intro hA
      rcases hA x with hemp | ⟨z, hz⟩
      · exact Finset.notMem_empty y (hemp ▸ hxy)
      · rcases Finset.mem_inter.mp hz with ⟨hz1, hz2⟩
        have hzM := hT_sub ((N.mem_stepSet S a z).mpr ⟨x, hxS, hz1⟩)
        exact (Finset.mem_sdiff.mp hzM).2 (Finset.mem_insert_of_mem hz2)
    have ha_B : ∀ f ∈ N.accept, (N.delta f a ∩ N.accept).Nonempty := (hLem1 a).resolve_left ha_not_A
    have hSF_disj : ∀ f ∈ N.accept, f ∉ S := by
      intro f hfF hfS
      rcases ha_B f hfF with ⟨z, hz⟩
      rcases Finset.mem_inter.mp hz with ⟨hz1, hz2⟩
      exact (Finset.mem_sdiff.mp (hT_sub ((N.mem_stepSet S a z).mpr ⟨f, hfS, hz1⟩))).2
        (Finset.mem_insert_of_mem hz2)
    have hs_in_S : N.start ∈ S := by
      by_contra hns
      apply hS_not_U
      refine ⟨⟨x, hxS⟩, fun q hqS => Finset.mem_sdiff.mpr ⟨Finset.mem_univ _, ?_⟩⟩
      simp only [Finset.mem_insert, not_or]
      exact ⟨fun h => hns (h ▸ hqS), fun h => hSF_disj q h hqS⟩
    have hsa_sub : N.delta N.start a ⊆ Mid := fun z hz =>
      hT_sub ((N.mem_stepSet S a z).mpr ⟨N.start, hs_in_S, hz⟩)
    have hss_a : N.start ∉ N.delta N.start a := fun h =>
      (Finset.mem_sdiff.mp (hsa_sub h)).2 (Finset.mem_insert_self _ _)
    have hsa_F : ∀ f ∈ N.accept, f ∉ N.delta N.start a := fun f hf h =>
      (Finset.mem_sdiff.mp (hsa_sub h)).2 (Finset.mem_insert_of_mem hf)
    rcases hF_ne with ⟨f, hfF⟩
    rcases ha_B f hfF with ⟨f', hf'⟩
    rcases Finset.mem_inter.mp hf' with ⟨hff', hf'F⟩
    have hf'_ne_s : f' ≠ N.start := fun h => hs_not_F (h ▸ hf'F)
    have hf'_rev : (N.revDelta f' a).Nonempty :=
      ⟨f, Finset.mem_filter.mpr ⟨Finset.mem_univ _, hff'⟩⟩
    rcases hLem2_2 a f' hss_a hf'_ne_s hf'_rev (hsa_F f' hf'F) with ⟨hsf'_not_RR, hsa_cov⟩
    by_cases hF2c : ∃ f'' ∈ N.accept, f'' ≠ f'
    · -- Subcase 1a: `|F| ≥ 2`
      rcases hF2c with ⟨f'', hf''F, hne⟩
      exact hsa_F f'' hf''F (hsa_cov f'' (fun h => hs_not_F (h ▸ hf''F)) hne)
    · -- Subcase 1b: `F = {f'}`
      push Not at hF2c
      have hMid_ne_pair : Mid ≠ {N.start, f'} := fun h =>
        (Finset.mem_sdiff.mp (h.symm ▸ Finset.mem_insert_self N.start {f'})).2
          (Finset.mem_insert_self _ _)
      have hMid_RR : Mid ∈ RR := by
        by_contra hnot; exact hMid_ne_pair (hRR_miss_le1 Mid {N.start, f'} hnot hsf'_not_RR)
      have hF_not_U : ¬ inU N.accept := fun ⟨_, hsub⟩ =>
        (Finset.mem_sdiff.mp (hsub hf'F)).2 (Finset.mem_insert_of_mem hf'F)
      rcases (Finset.mem_filter.mp hMid_RR).2 with ⟨wr, hwr⟩
      rcases exists_boundary_step N.revStep N.accept inU hF_not_U
          (by rw [show wr.foldl N.revStep N.accept = Mid from hwr]; exact ⟨hMid, Finset.Subset.rfl⟩) with
        ⟨ur, b, hU_not_U, hT'_ne, hT'_sub⟩
      set U := N.revRun N.accept ur
      set T' := N.revStep U b
      have hU_RR : U ∈ RR := Finset.mem_filter.mpr ⟨Finset.mem_univ _, ⟨ur, rfl⟩⟩
      have hs_not_T' : N.start ∉ T' := fun h =>
        (Finset.mem_sdiff.mp (hT'_sub h)).2 (Finset.mem_insert_self _ _)
      have hs_not_U' : N.start ∉ U := fun hsU => hs_not_T' (hLem2_1 b U hU_RR hsU hT'_ne)
      rcases hT'_ne with ⟨p', hp'⟩
      rcases (N.mem_revStep U b p').mp hp' with ⟨q₀, hq0U, hp'q0⟩
      have hf'_in_U : f' ∈ U := by
        by_contra hnf'
        apply hU_not_U
        refine ⟨⟨q₀, hq0U⟩, fun q hqU => Finset.mem_sdiff.mpr ⟨Finset.mem_univ _, ?_⟩⟩
        simp only [Finset.mem_insert, not_or]
        exact ⟨fun h => hs_not_U' (h ▸ hqU), fun h => hnf' (hF2c q h ▸ hqU)⟩
      have hsb_not_F : ∀ g ∈ N.accept, g ∉ N.delta N.start b := by
        intro g hgF hsg
        rw [hF2c g hgF] at hsg
        exact hs_not_T' ((N.mem_revStep U b N.start).mpr ⟨f', hf'_in_U, hsg⟩)
      have hf'b_not_F : ¬ (N.delta f' b ∩ N.accept).Nonempty := by
        rintro ⟨g, hg⟩
        rcases Finset.mem_inter.mp hg with ⟨hg1, hg2⟩
        rw [hF2c g hg2] at hg1
        have hf'_T' : f' ∈ T' := (N.mem_revStep U b f').mpr ⟨f', hf'_in_U, hg1⟩
        exact (Finset.mem_sdiff.mp (hT'_sub hf'_T')).2 (Finset.mem_insert_of_mem hf'F)
      have hb_A := (hLem1 b).resolve_right (fun hB => hf'b_not_F (hB f' hf'F))
      have hsb_empty : N.delta N.start b = ∅ :=
        (hb_A N.start).resolve_right (fun ⟨g, hg⟩ =>
          hsb_not_F g (Finset.mem_inter.mp hg).2 (Finset.mem_inter.mp hg).1)
      have hq0_ne_s : q₀ ≠ N.start := fun h => hs_not_U' (h ▸ hq0U)
      have hq0_rev : (N.revDelta q₀ b).Nonempty :=
        ⟨p', Finset.mem_filter.mpr ⟨Finset.mem_univ _, hp'q0⟩⟩
      have hcov_b := (hLem2_2 b q₀ (by simp [hsb_empty]) hq0_ne_s hq0_rev (by simp [hsb_empty])).2
      rcases hMid with ⟨m₀, hm₀⟩
      have hthird : ∃ r : Q, r ≠ N.start ∧ r ≠ q₀ := by
        by_contra hall; push Not at hall
        have hsub : (Finset.univ : Finset Q) ⊆ {N.start, q₀} := fun r _ => by
          by_cases h1 : r = N.start
          · simp [h1]
          · simp [hall r h1]
        have := Finset.card_le_card hsub
        have := Finset.card_le_two (a := N.start) (b := q₀)
        rw [Finset.card_univ] at *; omega
      rcases hthird with ⟨r, hrs, hrq0⟩
      exact Finset.notMem_empty r (hsb_empty ▸ hcov_b r hrs hrq0)
  · -- Case 2: `Mid = ∅`, i.e., `N.accept = Q \ {N.start}`
    rw [Finset.not_nonempty_iff_eq_empty] at hMid
    have hF_eq_compl : ∀ q : Q, q ≠ N.start → q ∈ N.accept := by
      intro q hqs
      by_contra hqF
      have : q ∈ Mid := Finset.mem_sdiff.mpr ⟨Finset.mem_univ _, by simp [hqs, hqF]⟩
      exact Finset.notMem_empty q (hMid ▸ this)
    rcases hF_ne with ⟨f₁, hf1F⟩
    have hf2_ex : ∃ f₂ ∈ N.accept, f₂ ≠ f₁ := by
      by_contra hall; push Not at hall
      have hsub : (Finset.univ : Finset Q) ⊆ {N.start, f₁} := fun r _ => by
        by_cases h1 : r = N.start
        · simp [h1]
        · simp [hall r (hF_eq_compl r h1)]
      have h1 := Finset.card_le_card hsub
      have h2 := Finset.card_le_two (a := N.start) (b := f₁)
      rw [Finset.card_univ] at h1; omega
    rcases hf2_ex with ⟨f₂, hf2F, hf21⟩
    let inV : Finset Q → Prop := fun T => T.Nonempty ∧ T ⊂ N.accept
    have hV1 : inV {f₁} := ⟨Finset.singleton_nonempty f₁,
      Finset.ssubset_iff_subset_ne.mpr ⟨Finset.singleton_subset_iff.mpr hf1F, fun h =>
        hf21 (by have := Finset.ext_iff.mp h f₂; simp [hf2F] at this; exact this)⟩⟩
    have hV2 : inV {f₂} := ⟨Finset.singleton_nonempty f₂,
      Finset.ssubset_iff_subset_ne.mpr ⟨Finset.singleton_subset_iff.mpr hf2F, fun h =>
        hf21 (by have := Finset.ext_iff.mp h f₁; simp [hf1F] at this; exact this.symm)⟩⟩
    have hsing_ne : ({f₁} : Finset Q) ≠ {f₂} := fun h =>
      hf21 (by have := Finset.ext_iff.mp h f₂; simp at this; exact this)
    have hV_RR : ∃ T₀ ∈ RR, inV T₀ := by
      by_cases h1 : {f₁} ∈ RR
      · exact ⟨{f₁}, h1, hV1⟩
      · refine ⟨{f₂}, ?_, hV2⟩
        by_contra h2; exact hsing_ne (hRR_miss_le1 _ _ h1 h2)
    rcases hV_RR with ⟨T₀, hT0_RR, hT0_V⟩
    rcases (Finset.mem_filter.mp hT0_RR).2 with ⟨w0, hw0⟩
    rcases exists_boundary_step N.revStep N.accept inV (fun h => lt_irrefl _ h.2) (hw0 ▸ hT0_V) with
      ⟨u, b, hU_not_V, hT_ne, hT_ssub⟩
    set U := N.revRun N.accept u
    set T := N.revStep U b
    have hU_RR : U ∈ RR := Finset.mem_filter.mpr ⟨Finset.mem_univ _, ⟨u, rfl⟩⟩
    have hs_not_T : N.start ∉ T := fun h => hs_not_F (hT_ssub.1 h)
    have hs_not_U : N.start ∉ U := fun hsU => hs_not_T (hLem2_1 b U hU_RR hsU hT_ne)
    rcases hT_ne with ⟨p', hp'⟩
    rcases (N.mem_revStep U b p').mp hp' with ⟨q₀, hq0U, hp'q0⟩
    have hU_sub_F : U ⊆ N.accept := fun q hqU => hF_eq_compl q (fun h => hs_not_U (h ▸ hqU))
    have hU_eq_F : U = N.accept := by
      by_contra hne
      exact hU_not_V ⟨⟨q₀, hq0U⟩, Finset.ssubset_iff_subset_ne.mpr ⟨hU_sub_F, hne⟩⟩
    rcases Finset.exists_of_ssubset hT_ssub with ⟨f₀, hf0F, hf0_not_T⟩
    have hf0b_not_F : ¬ (N.delta f₀ b ∩ N.accept).Nonempty := by
      rintro ⟨g, hg⟩
      rcases Finset.mem_inter.mp hg with ⟨hg1, hg2⟩
      exact hf0_not_T ((N.mem_revStep U b f₀).mpr ⟨g, hU_eq_F.symm ▸ hg2, hg1⟩)
    have hb_A := (hLem1 b).resolve_right (fun hB => hf0b_not_F (hB f₀ hf0F))
    have hsb_not_F : ¬ (N.delta N.start b ∩ N.accept).Nonempty := by
      rintro ⟨g, hg⟩
      rcases Finset.mem_inter.mp hg with ⟨hg1, hg2⟩
      exact hs_not_T ((N.mem_revStep U b N.start).mpr ⟨g, hU_eq_F.symm ▸ hg2, hg1⟩)
    have hsb_empty : N.delta N.start b = ∅ := (hb_A N.start).resolve_right hsb_not_F
    have hq0_ne_s : q₀ ≠ N.start := fun h => hs_not_U (h ▸ hq0U)
    have hq0_rev : (N.revDelta q₀ b).Nonempty :=
      ⟨p', Finset.mem_filter.mpr ⟨Finset.mem_univ _, hp'q0⟩⟩
    have hcov_b := (hLem2_2 b q₀ (by simp [hsb_empty]) hq0_ne_s hq0_rev (by simp [hsb_empty])).2
    have hthird : ∃ r : Q, r ≠ N.start ∧ r ≠ q₀ := by
      by_contra hall; push Not at hall
      have hsub : (Finset.univ : Finset Q) ⊆ {N.start, q₀} := fun r _ => by
        by_cases h1 : r = N.start
        · simp [h1]
        · simp [hall r h1]
      have h1 := Finset.card_le_card hsub
      have h2 := Finset.card_le_two (a := N.start) (b := q₀)
      rw [Finset.card_univ] at h1; omega
    rcases hthird with ⟨r, hrs, hrq0⟩
    exact Finset.notMem_empty r (hsb_empty ▸ hcov_b r hrs hrq0)

/-- **Corollary (`HM19` Conjecture):** Settled for all factor-convex and subword-convex languages
    with `n ≥ 3`. -/
theorem corollary_factor_and_subword_convex {Q Alph : Type*} [Fintype Q] [DecidableEq Q]
    (hn : 3 ≤ Fintype.card Q) (N : NFA Q Alph)
    (hconv : IsFactorConvex N.accepts ∨ IsSubwordConvex N.accepts) :
    ∃ (k : ℕ) (M : NFA (Fin k) Alph), k ≤ 2 ^ Fintype.card Q - 1 ∧
      ∀ w : List Alph, M.accepts w ↔ ¬ N.accepts w := by
  have hfac : IsFactorConvex N.accepts := hconv.elim id subwordConvex_implies_factorConvex
  have ⟨hpre, hsuf⟩ := factorConvex_implies_prefix_and_suffix hfac
  exact theorem1_prefix_suffix_convex_complement_le hn N hpre hsuf

/-! ## Section 4: Sharpness at `n = 2` (Fooling-Set Lower Bound `nsc(L(N₂)^c) = 4 = 2^2`) -/

/-- General Birget fooling-set lower bound for single-initial-state NFAs. -/
lemma fooling_set_nfa_lb {P Alph ι : Type*} [Fintype P] [DecidableEq P] [Fintype ι] [DecidableEq ι]
    (M : NFA P Alph) (x y : ι → List Alph)
    (hF1 : ∀ i : ι, M.accepts (x i ++ y i))
    (hF2 : ∀ i j : ι, i ≠ j → ¬ M.accepts (x i ++ y j) ∨ ¬ M.accepts (x j ++ y i)) :
    Fintype.card ι ≤ Fintype.card P := by
  have hsplit : ∀ (u v : List Alph), M.accepts (u ++ v) ↔
      ∃ q : P, q ∈ M.runSet {M.start} u ∧ M.acceptsFrom {q} v := by
    intro u v
    unfold NFA.accepts NFA.acceptsFrom
    rw [M.runSet_append]
    have hrun_bi : ∀ (w : List Alph) (S : Finset P) (r : P),
        r ∈ M.runSet S w ↔ ∃ q ∈ S, r ∈ M.runSet {q} w := by
      intro w; induction w with
      | nil => intro S r; simp [NFA.runSet]
      | cons a rest ih =>
        intro S r
        rw [M.runSet_cons, ih]
        constructor
        · rintro ⟨p, hp, hpr⟩
          rcases (M.mem_stepSet S a p).mp hp with ⟨q, hq, hqp⟩
          exact ⟨q, hq, by rw [M.runSet_cons, ih]; exact ⟨p, by simp [NFA.stepSet, hqp], hpr⟩⟩
        · rintro ⟨q, hq, hqr⟩
          rw [M.runSet_cons, ih] at hqr
          rcases hqr with ⟨p, hp, hpr⟩
          rcases (M.mem_stepSet _ a p).mp hp with ⟨q', hq', hqp⟩
          rw [Finset.mem_singleton.mp hq'] at hqp
          exact ⟨p, (M.mem_stepSet S a p).mpr ⟨q, hq, hqp⟩, hpr⟩
    constructor
    · rintro ⟨r, hr⟩
      rcases Finset.mem_inter.mp hr with ⟨hr1, hr2⟩
      rcases (hrun_bi v _ r).mp hr1 with ⟨q, hq, hqr⟩
      exact ⟨q, hq, ⟨r, Finset.mem_inter.mpr ⟨hqr, hr2⟩⟩⟩
    · rintro ⟨q, hq, ⟨r, hr⟩⟩
      rcases Finset.mem_inter.mp hr with ⟨hqr, hr2⟩
      exact ⟨r, Finset.mem_inter.mpr ⟨(hrun_bi v _ r).mpr ⟨q, hq, hqr⟩, hr2⟩⟩
  have hpick : ∀ i : ι, ∃ q : P, q ∈ M.runSet {M.start} (x i) ∧ M.acceptsFrom {q} (y i) :=
    fun i => (hsplit (x i) (y i)).mp (hF1 i)
  choose q hqx hqy using hpick
  refine Fintype.card_le_of_injective q fun i j heq => ?_
  by_contra hne
  have hij : M.accepts (x i ++ y j) := (hsplit _ _).mpr ⟨q i, hqx i, heq ▸ hqy j⟩
  have hji : M.accepts (x j ++ y i) := (hsplit _ _).mpr ⟨q j, hqx j, heq.symm ▸ hqy i⟩
  rcases hF2 i j hne with h1 | h2
  · exact h1 hij
  · exact h2 hji

/-- The 2-state ternary witness NFA `N₂` over `Fin 3` (`0 = a, 1 = b, 2 = c`). -/
def nfaN2 : NFA (Fin 2) (Fin 3) where
  delta q a :=
    match q, a with
    | 0, 0 => {1}
    | 0, 2 => {0, 1}
    | 1, 2 => {1}
    | _, _ => ∅
  start := 0
  accept := {1}

lemma nfaN2_accepts_iff (w : List (Fin 3)) :
    nfaN2.accepts w ↔ w ≠ [] ∧ (1 : Fin 3) ∉ w ∧ w.count (0 : Fin 3) ≤ 1 := by
  have hrun : ∀ u : List (Fin 3),
      nfaN2.runSet {0} u =
        if (1 : Fin 3) ∈ u ∨ 2 ≤ u.count 0 then ∅
        else if u = [] then {0}
        else if u.count 0 = 1 then {1}
        else {0, 1} := by
    intro u
    induction u using List.reverseRecOn with
    | nil => decide
    | append_singleton u a ih =>
      rw [nfaN2.runSet_append, ih]
      have ha3 : a = 0 ∨ a = 1 ∨ a = 2 := by fin_cases a <;> decide
      rcases ha3 with rfl | rfl | rfl
      · have hmem : (1 : Fin 3) ∈ u ++ [0] ↔ (1 : Fin 3) ∈ u := by simp
        have hcnt : (u ++ [0]).count (0 : Fin 3) = u.count 0 + 1 := by simp
        have hnil : u ++ [0] ≠ [] := List.append_ne_nil_of_right_ne_nil u (List.cons_ne_nil _ _)
        simp only [hmem, hcnt, hnil, ↓reduceIte]
        by_cases h1 : (1 : Fin 3) ∈ u
        · simp only [h1, true_or, ↓reduceIte]; decide
        · by_cases hc2 : 2 ≤ u.count 0
          · have hc3 : 2 ≤ u.count 0 + 1 := by omega
            simp only [h1, hc2, hc3, or_true, ↓reduceIte]; decide
          · by_cases hu0 : u = []
            · subst hu0; decide
            · by_cases hc1 : u.count 0 = 1
              · simp only [h1, hu0, hc1, ↓reduceIte]; decide
              · have hc0 : u.count 0 = 0 := by omega
                simp only [h1, hu0, hc0, or_false, Nat.not_ofNat_le_one, ↓reduceIte,
                  Nat.zero_add]; decide
      · have hmem : (1 : Fin 3) ∈ u ++ [1] := by simp
        simp only [hmem, true_or, ↓reduceIte]
        split_ifs <;> decide
      · have hmem : (1 : Fin 3) ∈ u ++ [2] ↔ (1 : Fin 3) ∈ u := by simp
        have hcnt : (u ++ [2]).count (0 : Fin 3) = u.count 0 := by simp
        have hnil : u ++ [2] ≠ [] := List.append_ne_nil_of_right_ne_nil u (List.cons_ne_nil _ _)
        simp only [hmem, hcnt, hnil, ↓reduceIte]
        by_cases h1 : (1 : Fin 3) ∈ u ∨ 2 ≤ u.count 0
        · simp only [h1, ↓reduceIte]; decide
        · simp only [h1, ↓reduceIte]
          by_cases hu0 : u = []
          · subst hu0; decide
          · by_cases hc1 : u.count 0 = 1
            · simp only [hu0, hc1, ↓reduceIte]; decide
            · simp only [hu0, hc1, ↓reduceIte]; decide
  change (nfaN2.runSet {0} w ∩ nfaN2.accept).Nonempty ↔ _
  rw [hrun w]
  split_ifs with h1 h2 h3
  · constructor
    · intro h; simp [Finset.Nonempty] at h
    · rintro ⟨_, hnb, hc⟩; rcases h1 with h | h; exact (hnb h).elim; omega
  · subst h2; simp [nfaN2]
  · simp only [nfaN2, Finset.inter_self, Finset.singleton_nonempty, true_iff]
    push Not at h1; exact ⟨h2, h1.1, by omega⟩
  · push Not at h1
    constructor
    · intro _; exact ⟨h2, h1.1, by omega⟩
    · intro _; exact ⟨1, by simp [nfaN2]⟩

/-- **Sharpness at `n = 2`:** `L(N₂)` is subword-convex (hence factor-convex), and every
    single-initial-state NFA accepting `L(N₂)^c` has at least `4 = 2^2` states. -/
theorem theorem_sharpness_n2 :
    IsSubwordConvex nfaN2.accepts ∧
    ∀ {k : ℕ} (M : NFA (Fin k) (Fin 3)), (∀ w, M.accepts w ↔ ¬ nfaN2.accepts w) → 4 ≤ k := by
  constructor
  · intro u v w hu hw huv hvw
    rw [nfaN2_accepts_iff] at hu hw ⊢
    refine ⟨?_, ?_, ?_⟩
    · intro hv; subst hv; exact hu.1 (List.sublist_nil.mp huv)
    · intro h1v; exact hw.2.1 (hvw.subset h1v)
    · exact le_trans hvw.countP_le hw.2.2
  · intro k M hM
    let x : Fin 4 → List (Fin 3)
      | 0 => []
      | 1 => [0]
      | 2 => [2]
      | 3 => [1]
    let y : Fin 4 → List (Fin 3)
      | 0 => []
      | 1 => [0]
      | 2 => [1]
      | 3 => [2]
    have hcard := fooling_set_nfa_lb M x y
      (fun i => (hM _).mpr (by rw [nfaN2_accepts_iff]; fin_cases i <;> decide))
      (fun i j hne => by
        rw [hM, hM, not_not, not_not, nfaN2_accepts_iff, nfaN2_accepts_iff]
        fin_cases i <;> fin_cases j <;> first | exact absurd rfl hne | decide)
    simpa using hcard

end OpenMath.Hospodar2017ConvexNfaComplement
