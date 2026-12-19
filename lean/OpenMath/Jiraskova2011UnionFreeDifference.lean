import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Prod
import Mathlib.Tactic

/-!
# Exact Nondeterministic State Complexity `m * 2^n` of the Difference of Union-Free Languages

Formalization of `targets/jiraskova-2011-union-free-difference/PROOF.md`, resolving the 15-year-old
conjecture of G. Jirásková and T. Masopust (*"Complexity in Union-Free Regular Languages"*,
*IJFCS* 22(7):1639–1653, 2011, §5 Conclusions, p. 1652):
> *"We conjecture that for the difference of two union-free languages, nfa's need `m 2^n` states."*

## Main Theorems

1. **`theorem_difference_upper_bound`:** For any single-initial-state NFAs `A_K` on `Q_K` (`m` states)
   and `A_L` on `Q_L` (`n` states) over any alphabet `Σ`, the product NFA on `Q_K × Finset Q_L`
   (reindexed to `Fin (m * 2^n)`) accepts `L(A_K) \ L(A_L)`.
2. **`nfaK_det_and_1cfp` & `nfaK_ufRegex_equiv`:** For every `m ≥ 1` and any alphabet `Σ` with
   three pairwise distinct letters `a, b, c`, `nfaK` on `Fin m` is a deterministic `1cfp` NFA
   (every state has a unique labeled accepting cycle-free path to the sole accepting state `m - 1`),
   and its language equals the explicit union-free regular expression
   `((a^* b^*)^* c)^{m-1} (((a^* b^*)^* c)^m)^* (a^* b^*)^*`.
3. **`nfaL_1cfp`:** For every `n ≥ 1`, `nfaL` on `Fin n` (`JM11` Theorem 6(7)) is a `1cfp` NFA
   (every state has a unique labeled accepting cycle-free path to the sole accepting state `n - 1`).
4. **`theorem1_union_free_difference_lower_bound`:** Via the explicit `m * 2^n`-pair fooling set
   `{(x_{i, S}, y_{i, S}) : i : Fin m, S : Finset (Fin n)}` (`fooling_set_mnfa_lb`), **every**
   NFA `M` — even with multiple initial states (`MNFA`) — accepting `L(nfaK) \ L(nfaL)` has at
   least `m * 2^n` states.

*Scope note:* By Nagy's characterization (2004, cited in `JM11` p. 1641), `1cfp` NFAs accept
precisely the union-free regular languages (here we also give the explicit union-free regular
expression for `nfaK`, while Nagy's general `1cfp → UFRegex` equivalence for `nfaL` is cited as in
`PROOF.md`). The binary-alphabet case `|Σ| = 2` is not claimed.
-/

namespace OpenMath.Jiraskova2011UnionFreeDifference

/-! ## Section 1: Single- and Multi-Initial NFAs, `1cfp`, Union-Free Regex, Fooling Sets -/

/-- A single-initial-state NFA `(Q, Alph, δ, s, F)`. -/
structure NFA (Q Alph : Type*) where
  delta : Q → Alph → Finset Q
  start : Q
  accept : Finset Q

/-- A multi-initial-state NFA `(Q, Alph, δ, I, F)` (`NNFA`). -/
structure MNFA (Q Alph : Type*) where
  delta : Q → Alph → Finset Q
  init : Finset Q
  accept : Finset Q

def MNFA.stepSet {Q Alph : Type*} [DecidableEq Q] (M : MNFA Q Alph) (S : Finset Q) (σ : Alph) : Finset Q :=
  S.biUnion (fun q => M.delta q σ)

def MNFA.runSet {Q Alph : Type*} [DecidableEq Q] (M : MNFA Q Alph) (S : Finset Q) (w : List Alph) : Finset Q :=
  w.foldl M.stepSet S

def MNFA.acceptsFrom {Q Alph : Type*} [DecidableEq Q] (M : MNFA Q Alph) (S : Finset Q) (w : List Alph) : Prop :=
  (M.runSet S w ∩ M.accept).Nonempty

def MNFA.accepts {Q Alph : Type*} [DecidableEq Q] (M : MNFA Q Alph) (w : List Alph) : Prop :=
  M.acceptsFrom M.init w

def NFA.toMNFA {Q Alph : Type*} (A : NFA Q Alph) : MNFA Q Alph :=
  ⟨A.delta, {A.start}, A.accept⟩

def NFA.stepSet {Q Alph : Type*} [DecidableEq Q] (A : NFA Q Alph) (S : Finset Q) (σ : Alph) : Finset Q :=
  A.toMNFA.stepSet S σ

def NFA.runSet {Q Alph : Type*} [DecidableEq Q] (A : NFA Q Alph) (S : Finset Q) (w : List Alph) : Finset Q :=
  A.toMNFA.runSet S w

def NFA.accepts {Q Alph : Type*} [DecidableEq Q] (A : NFA Q Alph) (w : List Alph) : Prop :=
  A.toMNFA.accepts w

lemma MNFA.runSet_nil {Q Alph : Type*} [DecidableEq Q] (M : MNFA Q Alph) (S : Finset Q) :
    M.runSet S [] = S := rfl

lemma MNFA.runSet_cons {Q Alph : Type*} [DecidableEq Q] (M : MNFA Q Alph) (S : Finset Q) (σ : Alph) (w : List Alph) :
    M.runSet S (σ :: w) = M.runSet (M.stepSet S σ) w := rfl

lemma MNFA.runSet_append {Q Alph : Type*} [DecidableEq Q] (M : MNFA Q Alph) (S : Finset Q) (u v : List Alph) :
    M.runSet S (u ++ v) = M.runSet (M.runSet S u) v :=
  List.foldl_append

lemma MNFA.mem_runSet_iff {Q Alph : Type*} [DecidableEq Q] (M : MNFA Q Alph) :
    ∀ (w : List Alph) (S : Finset Q) (r : Q),
      r ∈ M.runSet S w ↔ ∃ q ∈ S, r ∈ M.runSet {q} w
  | [], S, r => by simp [MNFA.runSet]
  | σ :: rest, S, r => by
    rw [M.runSet_cons, M.mem_runSet_iff rest]
    constructor
    · rintro ⟨p, hp, hpr⟩
      rcases Finset.mem_biUnion.mp hp with ⟨q, hq, hqp⟩
      exact ⟨q, hq, by
        rw [M.runSet_cons, M.mem_runSet_iff rest]
        exact ⟨p, by simp [MNFA.stepSet, hqp], hpr⟩⟩
    · rintro ⟨q, hq, hqr⟩
      rw [M.runSet_cons, M.mem_runSet_iff rest] at hqr
      rcases hqr with ⟨p, hp, hpr⟩
      rcases Finset.mem_biUnion.mp hp with ⟨q', hq', hqp⟩
      rw [Finset.mem_singleton.mp hq'] at hqp
      exact ⟨p, Finset.mem_biUnion.mpr ⟨q, hq, hqp⟩, hpr⟩

lemma MNFA.accepts_append_iff {Q Alph : Type*} [DecidableEq Q] (M : MNFA Q Alph) (u v : List Alph) :
    M.accepts (u ++ v) ↔ ∃ q : Q, q ∈ M.runSet M.init u ∧ M.acceptsFrom {q} v := by
  unfold MNFA.accepts MNFA.acceptsFrom
  rw [M.runSet_append]
  constructor
  · rintro ⟨r, hr⟩
    rcases Finset.mem_inter.mp hr with ⟨hr1, hr2⟩
    rcases (M.mem_runSet_iff v _ r).mp hr1 with ⟨q, hq, hqr⟩
    exact ⟨q, hq, ⟨r, Finset.mem_inter.mpr ⟨hqr, hr2⟩⟩⟩
  · rintro ⟨q, hq, ⟨r, hr⟩⟩
    rcases Finset.mem_inter.mp hr with ⟨hqr, hr2⟩
    exact ⟨r, Finset.mem_inter.mpr ⟨(M.mem_runSet_iff v _ r).mpr ⟨q, hq, hqr⟩, hr2⟩⟩

/-- Birget's fooling-set lower bound for multi-initial-state NFAs (`PROOF.md` §1). -/
theorem fooling_set_mnfa_lb {P Alph ι : Type*} [Fintype P] [DecidableEq P] [Fintype ι] [DecidableEq ι]
    (M : MNFA P Alph) (x y : ι → List Alph)
    (hF1 : ∀ i : ι, M.accepts (x i ++ y i))
    (hF2 : ∀ i j : ι, i ≠ j → ¬ M.accepts (x i ++ y j) ∨ ¬ M.accepts (x j ++ y i)) :
    Fintype.card ι ≤ Fintype.card P := by
  have hpick : ∀ i : ι, ∃ q : P, q ∈ M.runSet M.init (x i) ∧ M.acceptsFrom {q} (y i) :=
    fun i => (M.accepts_append_iff (x i) (y i)).mp (hF1 i)
  choose q hqx hqy using hpick
  refine Fintype.card_le_of_injective q fun i j heq => ?_
  by_contra hne
  have hij : M.accepts (x i ++ y j) := (M.accepts_append_iff _ _).mpr ⟨q i, hqx i, heq ▸ hqy j⟩
  have hji : M.accepts (x j ++ y i) := (M.accepts_append_iff _ _).mpr ⟨q j, hqx j, heq.symm ▸ hqy i⟩
  exact (hF2 i j hne).elim (· hij) (· hji)

/-- A valid labeled path in `A` starting at `q`, specified by edge list `es : List (Alph × Q)`. -/
def ValidPath {Q Alph : Type*} [DecidableEq Q] (A : NFA Q Alph) : Q → List (Alph × Q) → Prop
  | _, [] => True
  | q, (σ, r) :: rest => r ∈ A.delta q σ ∧ ValidPath A r rest

/-- Sequence of visited states `q :: es.map Prod.snd` along a labeled path from `q`. -/
def pathStates {Q Alph : Type*} (q : Q) (es : List (Alph × Q)) : List Q :=
  q :: es.map Prod.snd

/-- Terminal state of a labeled path starting at `q`. -/
def pathEnd {Q Alph : Type*} (q : Q) (es : List (Alph × Q)) : Q :=
  (pathStates q es).getLast (List.cons_ne_nil _ _)

/-- A `1cfp` NFA: unique accepting state `f`, and from every `q : Q` there is a unique labeled
    cycle-free path (i.e., `ValidPath`, `Nodup` visited states) ending at `f`. -/
def Is1CFP {Q Alph : Type*} [DecidableEq Q] (A : NFA Q Alph) : Prop :=
  ∃ f : Q, A.accept = {f} ∧
    ∀ q : Q, ∃! es : List (Alph × Q),
      ValidPath A q es ∧ (pathStates q es).Nodup ∧ pathEnd q es = f

/-- Deterministic (possibly partial) transition property: `|δ(q, σ)| ≤ 1` for all `q, σ`. -/
def IsDet {Q Alph : Type*} (A : NFA Q Alph) : Prop :=
  ∀ (q : Q) (σ : Alph), (A.delta q σ).card ≤ 1

/-- Union-free regular expressions (no `+` operator). -/
inductive UFRegex (Alph : Type*) : Type _
  | eps : UFRegex Alph
  | char : Alph → UFRegex Alph
  | cat : UFRegex Alph → UFRegex Alph → UFRegex Alph
  | star : UFRegex Alph → UFRegex Alph

def UFRegex.matches {Alph : Type*} : UFRegex Alph → List Alph → Prop
  | .eps, w => w = []
  | .char σ, w => w = [σ]
  | .cat r₁ r₂, w => ∃ u v, u ++ v = w ∧ r₁.matches u ∧ r₂.matches v
  | .star r, w => ∃ ws : List (List Alph), ws.flatten = w ∧ ∀ u ∈ ws, r.matches u

def UFRegex.pow {Alph : Type*} (r : UFRegex Alph) : ℕ → UFRegex Alph
  | 0 => .eps
  | k + 1 => .cat r (r.pow k)

/-- Step 1: General upper bound `nsc(L(A_K) \ L(A_L)) ≤ |Q_K| * 2 ^ |Q_L|`. -/
theorem theorem_difference_upper_bound {QK QL Alph : Type*}
    [Fintype QK] [DecidableEq QK] [Fintype QL] [DecidableEq QL]
    (AK : NFA QK Alph) (AL : NFA QL Alph) :
    ∃ M : NFA (Fin (Fintype.card QK * 2 ^ Fintype.card QL)) Alph,
      ∀ w : List Alph, M.accepts w ↔ AK.accepts w ∧ ¬ AL.accepts w := by
  let P : NFA (QK × Finset QL) Alph :=
    { delta := fun ⟨p, S⟩ σ => (AK.delta p σ).image (fun p' => (p', AL.stepSet S σ))
      start := (AK.start, {AL.start})
      accept := Finset.univ.filter (fun ⟨p, S⟩ => p ∈ AK.accept ∧ ¬ (S ∩ AL.accept).Nonempty) }
  have hrun : ∀ (w : List Alph) (SK : Finset QK) (SL : Finset QL),
      P.runSet (SK.image (fun p => (p, SL))) w =
        (AK.runSet SK w).image (fun p => (p, AL.runSet SL w)) := by
    intro w
    induction w with
    | nil => intro SK SL; rfl
    | cons σ rest ih =>
      intro SK SL
      have hstep : P.stepSet (SK.image (fun p => (p, SL))) σ =
          (AK.stepSet SK σ).image (fun p => (p, AL.stepSet SL σ)) := by
        ext ⟨p', S'⟩
        simp only [P, NFA.stepSet, NFA.toMNFA, MNFA.stepSet, Finset.mem_biUnion, Finset.mem_image]
        constructor
        · rintro ⟨⟨p, S⟩, ⟨p₀, hp₀, he1⟩, ⟨p₁, hp₁, he2⟩⟩
          injection he1 with hp hS; subst hp hS
          exact ⟨p₁, ⟨p₀, hp₀, hp₁⟩, he2⟩
        · rintro ⟨p₁, ⟨p₀, hp₀, hp₁⟩, he2⟩
          exact ⟨(p₀, SL), ⟨p₀, hp₀, rfl⟩, ⟨p₁, hp₁, he2⟩⟩
      change P.runSet (P.stepSet _ σ) rest = _
      rw [hstep, ih]
      rfl
  have hP_acc : ∀ w : List Alph, P.accepts w ↔ AK.accepts w ∧ ¬ AL.accepts w := by
    intro w
    have hinit : ({P.start} : Finset (QK × Finset QL)) =
        ({AK.start} : Finset QK).image (fun p => (p, {AL.start})) := by simp [P]
    unfold NFA.accepts NFA.toMNFA MNFA.accepts MNFA.acceptsFrom
    change (P.runSet {P.start} w ∩ P.accept).Nonempty ↔ _
    rw [hinit, hrun]
    simp only [P, Finset.Nonempty, Finset.mem_inter, Finset.mem_image, Finset.mem_filter,
      Finset.mem_univ, true_and, NFA.runSet, NFA.toMNFA]
    constructor
    · rintro ⟨⟨p, S⟩, ⟨p₀, hp₀, he⟩, hpK, hSL⟩
      injection he with hp hS; subst hp hS
      exact ⟨⟨p₀, hp₀, hpK⟩, hSL⟩
    · rintro ⟨⟨p₀, hp1, hp2⟩, hSL⟩
      exact ⟨(p₀, _), ⟨p₀, hp1, rfl⟩, hp2, hSL⟩
  have hcard : Fintype.card (QK × Finset QL) = Fintype.card QK * 2 ^ Fintype.card QL := by
    rw [Fintype.card_prod, Fintype.card_finset]
  let e : QK × Finset QL ≃ Fin (Fintype.card QK * 2 ^ Fintype.card QL) :=
    (Fintype.equivFin _).trans (finCongr hcard)
  let M : NFA (Fin (Fintype.card QK * 2 ^ Fintype.card QL)) Alph :=
    { delta := fun r σ => (P.delta (e.symm r) σ).image e
      start := e P.start
      accept := P.accept.image e }
  have hMrun : ∀ (w : List Alph) (S : Finset (QK × Finset QL)),
      M.runSet (S.image e) w = (P.runSet S w).image e := by
    intro w; induction w with
    | nil => intro S; rfl
    | cons σ rest ih =>
      intro S
      change M.runSet (M.stepSet _ σ) rest = _
      have hs : M.stepSet (S.image e) σ = (P.stepSet S σ).image e := by
        ext r; simp only [M, NFA.stepSet, NFA.toMNFA, MNFA.stepSet, Finset.mem_biUnion, Finset.mem_image]
        exact ⟨fun ⟨_, ⟨a₁, h₁, rfl⟩, a₂, h₂, h₃⟩ => ⟨a₂, ⟨a₁, h₁, by simpa using h₂⟩, h₃⟩,
               fun ⟨a₂, ⟨a₁, h₁, h₂⟩, h₃⟩ => ⟨e a₁, ⟨a₁, h₁, rfl⟩, a₂, by simpa using h₂, h₃⟩⟩
      rw [hs, ih]; rfl
  refine ⟨M, fun w => (?_ : M.accepts w ↔ P.accepts w).trans (hP_acc w)⟩
  unfold NFA.accepts NFA.toMNFA MNFA.accepts MNFA.acceptsFrom
  change (M.runSet {M.start} w ∩ M.accept).Nonempty ↔ _
  rw [show ({M.start} : Finset _) = ({P.start} : Finset _).image e by simp [M], hMrun]
  simp only [M, Finset.Nonempty, Finset.mem_inter, Finset.mem_image, NFA.runSet, NFA.toMNFA]
  constructor
  · rintro ⟨_, ⟨x, hx, rfl⟩, ⟨y, hy, heq⟩⟩
    exact ⟨y, e.injective heq ▸ hx, hy⟩
  · rintro ⟨x, hx, hxa⟩
    exact ⟨e x, ⟨x, hx, rfl⟩, ⟨x, hxa, rfl⟩⟩

/-! ## Section 2: Ternary `1cfp` Witness Automata `A_{K, m}` and `A_{L, n}` -/

section Witnesses

variable {Alph : Type*} [DecidableEq Alph] (a b c : Alph)

/-- Deterministic `1cfp` witness `A_{K, m}` (`PROOF.md` Step 2.1). -/
def nfaK (m : ℕ) (hm : 1 ≤ m) : NFA (Fin m) Alph where
  delta p σ :=
    if σ = a ∨ σ = b then {p}
    else if σ = c then {⟨(p.val + 1) % m, Nat.mod_lt _ (by omega)⟩}
    else ∅
  start := ⟨0, by omega⟩
  accept := {⟨m - 1, by omega⟩}

/-- Ternary `1cfp` witness `A_{L, n}` (`JM11` Theorem 6(7), `PROOF.md` Step 2.2). -/
def nfaL (n : ℕ) (hn : 1 ≤ n) : NFA (Fin n) Alph where
  delta q σ :=
    if σ = a then
      if h : q.val + 1 < n then {⟨q.val + 1, h⟩} else ∅
    else if σ = b then {⟨0, by omega⟩, q}
    else if σ = c then
      if q.val + 1 = n then Finset.univ else {q}
    else ∅
  start := ⟨0, by omega⟩
  accept := {⟨n - 1, by omega⟩}

/-- Canonical strictly-increasing path `q, q+1, ..., k-1` labeled by constant letter `σ`. -/
def incPath (σ : Alph) (k : ℕ) : (q : ℕ) → q < k → ℕ → List (Alph × Fin k)
  | _, _, 0 => []
  | q, hq, d + 1 =>
    if h : q + 1 < k then (σ, ⟨q + 1, h⟩) :: incPath σ k (q + 1) h d else []

lemma incPath_props (σ : Alph) (k : ℕ) :
    ∀ (d q : ℕ) (hq : q < k), q + d = k - 1 →
      pathEnd (⟨q, hq⟩ : Fin k) (incPath σ k q hq d) = ⟨k - 1, by omega⟩ ∧
      (pathStates (⟨q, hq⟩ : Fin k) (incPath σ k q hq d)).Nodup ∧
      (∀ r ∈ pathStates (⟨q, hq⟩ : Fin k) (incPath σ k q hq d), q ≤ r.val) := by
  intro d
  induction d with
  | zero =>
    intro q hq heq
    refine ⟨Fin.ext (by simp [pathEnd, pathStates, incPath]; omega), by simp [pathStates, incPath], ?_⟩
    intro r hr; simp [pathStates, incPath] at hr; subst hr; exact le_rfl
  | succ d ih =>
    intro q hq heq
    have hq1 : q + 1 < k := by omega
    obtain ⟨hend, hnd, hge⟩ := ih (q + 1) hq1 (by omega)
    have hdef : incPath σ k q hq (d + 1) = (σ, ⟨q + 1, hq1⟩) :: incPath σ k (q + 1) hq1 d := by
      simp [incPath, hq1]
    refine ⟨?_, ?_, ?_⟩
    · simp only [pathEnd, pathStates, hdef, List.map_cons]
      rw [List.getLast_cons (List.cons_ne_nil _ _)]
      exact hend
    · simp only [pathStates, hdef, List.map_cons, List.nodup_cons]
      refine ⟨fun hmem => ?_, List.nodup_cons.mp hnd⟩
      have := hge ⟨q, hq⟩ (by simpa [pathStates] using hmem)
      dsimp at this; omega
    · intro r hr
      simp only [pathStates, hdef, List.map_cons, List.mem_cons] at hr
      rcases hr with rfl | hr'
      · exact le_rfl
      · have := hge r (by simpa [pathStates] using hr'); omega

lemma pathEnd_cons {Q : Type*} (q r : Q) (σ : Alph) (rest : List (Alph × Q)) :
    pathEnd q ((σ, r) :: rest) = pathEnd r rest := by
  simp only [pathEnd, pathStates, List.map_cons]
  exact List.getLast_cons (List.cons_ne_nil _ _)

lemma pathEnd_mem_pathStates {Q : Type*} (q : Q) (es : List (Alph × Q)) :
    pathEnd q es ∈ pathStates q es :=
  List.getLast_mem (List.cons_ne_nil _ _)

lemma nfaK_incPath_valid (hac : a ≠ c) (hbc : b ≠ c) {m : ℕ} (hm : 1 ≤ m) :
    ∀ (d q : ℕ) (hq : q < m), q + d = m - 1 →
      ValidPath (nfaK a b c m hm) ⟨q, hq⟩ (incPath c m q hq d) := by
  intro d; induction d with
  | zero => intro _ _ _; trivial
  | succ d ih =>
    intro q hq heq
    have hq1 : q + 1 < m := by omega
    simp only [incPath, hq1, ↓reduceDIte, ValidPath]
    refine ⟨?_, ih (q + 1) hq1 (by omega)⟩
    simp [nfaK, hac.symm, hbc.symm, Nat.mod_eq_of_lt hq1]

/-- `A_{K, m}` is deterministic and `1cfp`. -/
theorem nfaK_det_and_1cfp (hac : a ≠ c) (hbc : b ≠ c) {m : ℕ} (hm : 1 ≤ m) :
    IsDet (nfaK a b c m hm) ∧ Is1CFP (nfaK a b c m hm) := by
  constructor
  · intro p σ; simp only [nfaK]; split_ifs <;> simp
  · refine ⟨⟨m - 1, by omega⟩, rfl, fun q => ?_⟩
    refine ⟨incPath c m q.val q.isLt (m - 1 - q.val), ?_, ?_⟩
    · have ⟨hend, hnd, _⟩ := incPath_props c m (m - 1 - q.val) q.val q.isLt (by omega)
      exact ⟨nfaK_incPath_valid a b c hac hbc hm _ _ _ (by omega), hnd, hend⟩
    · intro es ⟨hval, hnd, hend⟩
      have huniq : ∀ (es : List (Alph × Fin m)) (p : Fin m),
          ValidPath (nfaK a b c m hm) p es → (pathStates p es).Nodup →
          pathEnd p es = ⟨m - 1, by omega⟩ →
          es = incPath c m p.val p.isLt (m - 1 - p.val) := by
        intro es; induction es with
        | nil =>
          intro p _ _ he
          have hp : p.val = m - 1 := congrArg Fin.val he
          simp [hp, incPath]
        | cons e rest ih =>
          rintro p ⟨hstep, hvrest⟩ hnd he
          rcases e with ⟨σ, r⟩
          rw [pathEnd_cons] at he
          simp only [pathStates, List.map_cons, List.nodup_cons] at hnd
          have hpr : p ≠ r := fun h => hnd.1 (by simp [h])
          by_cases hpm : p.val = m - 1
          · exfalso
            have hp_eq : p = ⟨m - 1, by omega⟩ := Fin.ext hpm
            exact hnd.1 (hp_eq ▸ he ▸ pathEnd_mem_pathStates r rest)
          · have hp1 : p.val + 1 < m := by have := p.isLt; omega
            simp only [nfaK] at hstep
            split_ifs at hstep with h1 h2
            · exact absurd (Finset.mem_singleton.mp hstep).symm hpr
            · subst h2
              have hr_eq : r = ⟨p.val + 1, hp1⟩ := by
                apply Fin.ext
                have := congrArg Fin.val (Finset.mem_singleton.mp hstep)
                dsimp at this; rwa [Nat.mod_eq_of_lt hp1] at this
              subst hr_eq
              have hd : m - 1 - p.val = (m - 1 - (p.val + 1)) + 1 := by omega
              rw [hd]
              simp only [incPath, hp1, ↓reduceDIte]
              congr 1
              exact ih ⟨p.val + 1, hp1⟩ hvrest (List.nodup_cons.mpr hnd.2) he
            · exact absurd hstep (Finset.notMem_empty _)
      exact huniq es q hval hnd hend

lemma nfaL_incPath_valid {n : ℕ} (hn : 1 ≤ n) :
    ∀ (d q : ℕ) (hq : q < n), q + d = n - 1 →
      ValidPath (nfaL a b c n hn) ⟨q, hq⟩ (incPath a n q hq d) := by
  intro d; induction d with
  | zero => intro _ _ _; trivial
  | succ d ih =>
    intro q hq heq
    have hq1 : q + 1 < n := by omega
    simp only [incPath, hq1, ↓reduceDIte, ValidPath]
    exact ⟨by simp [nfaL, hq1], ih (q + 1) hq1 (by omega)⟩

/-- `A_{L, n}` is `1cfp` (`PROOF.md` Step 2.2). -/
theorem nfaL_1cfp (hab : a ≠ b) (hac : a ≠ c) (hbc : b ≠ c) {n : ℕ} (hn : 1 ≤ n) :
    Is1CFP (nfaL a b c n hn) := by
  refine ⟨⟨n - 1, by omega⟩, rfl, fun q => ?_⟩
  refine ⟨incPath a n q.val q.isLt (n - 1 - q.val), ?_, ?_⟩
  · have ⟨hend, hnd, _⟩ := incPath_props a n (n - 1 - q.val) q.val q.isLt (by omega)
    exact ⟨nfaL_incPath_valid a b c hn _ _ _ (by omega), hnd, hend⟩
  · -- Any cycle-free path from `p` to `n - 1` avoiding `0` after `p` must step by `+1` on `a`.
    have hno0 : ∀ (es : List (Alph × Fin n)) (p : Fin n),
        ValidPath (nfaL a b c n hn) p es → (pathStates p es).Nodup →
        pathEnd p es = ⟨n - 1, by omega⟩ →
        (⟨0, by omega⟩ : Fin n) ∉ es.map Prod.snd →
        es = incPath a n p.val p.isLt (n - 1 - p.val) := by
      intro es; induction es with
      | nil =>
        intro p _ _ he _
        have hp : p.val = n - 1 := congrArg Fin.val he
        simp [hp, incPath]
      | cons e rest ih =>
        rintro p ⟨hstep, hvrest⟩ hnd he hz
        rcases e with ⟨σ, r⟩
        rw [pathEnd_cons] at he
        simp only [pathStates, List.map_cons, List.nodup_cons] at hnd
        simp only [List.map_cons, List.mem_cons, not_or] at hz
        have hpr : p ≠ r := fun h => hnd.1 (by simp [h])
        by_cases hpn : p.val = n - 1
        · have hpe : p = ⟨n - 1, by omega⟩ := Fin.ext hpn
          exact absurd (List.mem_cons.mp (hpe ▸ he ▸ pathEnd_mem_pathStates r rest)) (by simpa using hnd.1)
        · have hp1 : p.val + 1 < n := by have := p.isLt; omega
          simp only [nfaL, hp1, ↓reduceDIte, show p.val + 1 ≠ n by omega, ↓reduceIte] at hstep
          split_ifs at hstep with h1 h2 h3
          · subst h1
            have hr_eq : r = ⟨p.val + 1, hp1⟩ := Finset.mem_singleton.mp hstep
            subst hr_eq
            have hd : n - 1 - p.val = (n - 1 - (p.val + 1)) + 1 := by omega
            rw [hd]; simp only [incPath, hp1, ↓reduceDIte]
            congr 1; exact ih _ hvrest (List.nodup_cons.mpr hnd.2) he hz.2
          · rcases Finset.mem_insert.mp hstep with rfl | hrp
            · exact absurd rfl hz.1
            · exact absurd (Finset.mem_singleton.mp hrp).symm hpr
          · exact absurd (Finset.mem_singleton.mp hstep).symm hpr
          · exact absurd hstep (Finset.notMem_empty _)
    have huniq : ∀ (es : List (Alph × Fin n)) (p : Fin n),
        ValidPath (nfaL a b c n hn) p es → (pathStates p es).Nodup →
        pathEnd p es = ⟨n - 1, by omega⟩ →
        es = incPath a n p.val p.isLt (n - 1 - p.val) := by
      intro es; induction es with
      | nil =>
        intro p _ _ he
        have hp : p.val = n - 1 := congrArg Fin.val he
        simp [hp, incPath]
      | cons e rest ih =>
        rintro p ⟨hstep, hvrest⟩ hnd he
        rcases e with ⟨σ, r⟩
        rw [pathEnd_cons] at he
        simp only [pathStates, List.map_cons, List.nodup_cons] at hnd
        have hpr : p ≠ r := fun h => hnd.1 (by simp [h])
        by_cases hpn : p.val = n - 1
        · have hpe : p = ⟨n - 1, by omega⟩ := Fin.ext hpn
          exact absurd (List.mem_cons.mp (hpe ▸ he ▸ pathEnd_mem_pathStates r rest)) (by simpa using hnd.1)
        · have hp1 : p.val + 1 < n := by have := p.isLt; omega
          have hno0_all : ∀ (u : List (Alph × Fin n)) (x : Fin n),
              ValidPath (nfaL a b c n hn) x u → (pathStates x u).Nodup →
              pathEnd x u = ⟨n - 1, by omega⟩ →
              (∀ y : Fin n, x = ⟨0, by omega⟩ → y ∈ pathStates x u) := by
            intro u x hvu hndu heu y hx0
            subst hx0
            have hz : (⟨0, by omega⟩ : Fin n) ∉ u.map Prod.snd := (List.nodup_cons.mp hndu).1
            rw [hno0 u ⟨0, by omega⟩ hvu hndu heu hz]
            have hmem_inc : ∀ (d s : ℕ) (hs : s < n), s + d = n - 1 →
                ∀ z : Fin n, s ≤ z.val → z ∈ pathStates (⟨s, hs⟩ : Fin n) (incPath a n s hs d) := by
              intro d; induction d with
              | zero =>
                intro s hs heq z hsz
                simp only [pathStates, incPath, List.map_nil, List.mem_singleton]
                exact Fin.ext (by have := z.isLt; dsimp; omega)
              | succ d ihd =>
                intro s hs heq z hsz
                have hs1 : s + 1 < n := by omega
                simp only [pathStates, incPath, hs1, ↓reduceDIte, List.map_cons, List.mem_cons]
                by_cases hzs : z.val = s
                · exact Or.inl (Fin.ext hzs)
                · exact Or.inr (by simpa [pathStates] using ihd (s + 1) hs1 (by omega) z (by omega))
            exact hmem_inc (n - 1) 0 (by omega) (by omega) y (Nat.zero_le _)
          simp only [nfaL, hp1, ↓reduceDIte, show p.val + 1 ≠ n by omega, ↓reduceIte] at hstep
          split_ifs at hstep with h1 h2 h3
          · subst h1
            have hr_eq : r = ⟨p.val + 1, hp1⟩ := Finset.mem_singleton.mp hstep
            subst hr_eq
            have hd : n - 1 - p.val = (n - 1 - (p.val + 1)) + 1 := by omega
            rw [hd]; simp only [incPath, hp1, ↓reduceDIte]
            congr 1; exact ih _ hvrest (List.nodup_cons.mpr hnd.2) he
          · rcases Finset.mem_insert.mp hstep with rfl | hrp
            · exact absurd (by simpa [pathStates] using hno0_all rest ⟨0, by omega⟩ hvrest (List.nodup_cons.mpr hnd.2) he p rfl) hnd.1
            · exact absurd (Finset.mem_singleton.mp hrp).symm hpr
          · exact absurd (Finset.mem_singleton.mp hstep).symm hpr
          · exact absurd hstep (Finset.notMem_empty _)
    intro es ⟨hval, hnd, hend⟩
    exact huniq es q hval hnd hend

lemma nfaK_accepts_iff (hac : a ≠ c) (hbc : b ≠ c) {m : ℕ} (hm : 1 ≤ m) (w : List Alph) :
    (nfaK a b c m hm).accepts w ↔ (∀ σ ∈ w, σ = a ∨ σ = b ∨ σ = c) ∧ w.count c % m = m - 1 := by
  have hrun : ∀ u : List Alph, (nfaK a b c m hm).runSet {⟨0, by omega⟩} u =
      if ∀ σ ∈ u, σ = a ∨ σ = b ∨ σ = c then {⟨u.count c % m, Nat.mod_lt _ (by omega)⟩} else ∅ := by
    intro u
    induction u using List.reverseRecOn with
    | nil => simp [NFA.runSet, NFA.toMNFA, MNFA.runSet]
    | append_singleton u σ ih =>
      have happ : (nfaK a b c m hm).runSet {⟨0, by omega⟩} (u ++ [σ]) =
          (nfaK a b c m hm).stepSet ((nfaK a b c m hm).runSet {⟨0, by omega⟩} u) σ := by
        rw [show (nfaK a b c m hm).runSet _ (u ++ [σ]) = _ from
          MNFA.runSet_append (nfaK a b c m hm).toMNFA _ u [σ]]; rfl
      rw [happ, ih]
      split_ifs with hall hall' hall'
      · have hσ : σ = a ∨ σ = b ∨ σ = c := hall' σ (by simp)
        rcases hσ with rfl | rfl | rfl
        · simp [NFA.stepSet, NFA.toMNFA, MNFA.stepSet, nfaK, hac]
        · simp [NFA.stepSet, NFA.toMNFA, MNFA.stepSet, nfaK, hbc]
        · simp [NFA.stepSet, NFA.toMNFA, MNFA.stepSet, nfaK, hac.symm, hbc.symm, Nat.mod_add_mod]
      · have hσ : ¬ (σ = a ∨ σ = b ∨ σ = c) := fun h => hall' fun τ hτ =>
          (List.mem_append.mp hτ).elim (hall τ) fun h1 => List.mem_singleton.mp h1 ▸ h
        push Not at hσ
        simp [NFA.stepSet, NFA.toMNFA, MNFA.stepSet, nfaK, hσ.1, hσ.2.1, hσ.2.2]
      · exact absurd (fun τ hτ => hall' τ (List.mem_append_left _ hτ)) hall
      · simp [NFA.stepSet, NFA.toMNFA, MNFA.stepSet]
  unfold NFA.accepts NFA.toMNFA MNFA.accepts MNFA.acceptsFrom
  change ((nfaK a b c m hm).runSet {⟨0, by omega⟩} w ∩ {⟨m - 1, by omega⟩}).Nonempty ↔ _
  rw [hrun w]
  split_ifs with hall
  · simp only [Finset.Nonempty, Finset.mem_inter, Finset.mem_singleton]
    exact ⟨fun ⟨_, h1, h2⟩ => ⟨hall, congrArg Fin.val (h1.symm.trans h2)⟩, fun ⟨_, h⟩ => ⟨_, rfl, Fin.ext h⟩⟩
  · simp [hall]

/-- Explicit union-free regex `((a^* b^*)^* c)^{m-1} (((a^* b^*)^* c)^m)^* (a^* b^*)^*` for `A_{K, m}`. -/
def ufRegexK (m : ℕ) : UFRegex Alph :=
  let ab : UFRegex Alph := .star (.cat (.star (.char a)) (.star (.char b)))
  let blk : UFRegex Alph := .cat ab (.char c)
  .cat (blk.pow (m - 1)) (.cat (.star (blk.pow m)) ab)

lemma ufRegex_ab_matches (u : List Alph) :
    (UFRegex.star (.cat (.star (.char a)) (.star (.char b)))).matches u ↔
      ∀ σ ∈ u, σ = a ∨ σ = b := by
  constructor
  · rintro ⟨ws, rfl, hws⟩ σ hσ
    rcases List.mem_flatten.mp hσ with ⟨v, hv, hσv⟩
    rcases hws v hv with ⟨x, y, rfl, ⟨xs, rfl, hxs⟩, ⟨ys, rfl, hys⟩⟩
    rcases List.mem_append.mp hσv with hx | hy
    · rcases List.mem_flatten.mp hx with ⟨t, ht, hσt⟩
      rw [hxs t ht, List.mem_singleton] at hσt; exact Or.inl hσt
    · rcases List.mem_flatten.mp hy with ⟨t, ht, hσt⟩
      rw [hys t ht, List.mem_singleton] at hσt; exact Or.inr hσt
  · intro hall
    refine ⟨u.map (fun σ => [σ]), by clear hall; induction u <;> simp [*], fun v hv => ?_⟩
    rcases List.mem_map.mp hv with ⟨σ, hσ, rfl⟩
    rcases hall σ hσ with h | h <;> subst h
    · exact ⟨[σ], [], by simp, ⟨[[σ]], by simp, fun t ht => by simp at ht; exact ht⟩, ⟨[], rfl, by simp⟩⟩
    · exact ⟨[], [σ], by simp, ⟨[], rfl, by simp⟩, ⟨[[σ]], by simp, fun t ht => by simp at ht; exact ht⟩⟩

lemma ufRegex_blk_pow_matches (hac : a ≠ c) (hbc : b ≠ c) :
    ∀ (k : ℕ) (w : List Alph),
      (UFRegex.pow (.cat (.star (.cat (.star (.char a)) (.star (.char b)))) (.char c)) k).matches w ↔
        (∀ σ ∈ w, σ = a ∨ σ = b ∨ σ = c) ∧ w.count c = k ∧ (k = 0 → w = []) ∧
        (1 ≤ k → ∃ p, w = p ++ [c]) := by
  intro k; induction k with
  | zero =>
    intro w; simp only [UFRegex.pow, UFRegex.matches]
    exact ⟨fun h => by subst h; simp, fun ⟨_, _, h0, _⟩ => h0 trivial⟩
  | succ k ih =>
    intro w
    simp only [UFRegex.pow, UFRegex.matches]
    constructor
    · rintro ⟨u, v, rfl, ⟨x, y, rfl, hx, hy⟩, hv⟩
      have hx : ∀ σ ∈ x, σ = a ∨ σ = b := (ufRegex_ab_matches a b x).mp hx
      change y = [c] at hy; subst hy
      obtain ⟨hva, hvc, hv0, hve⟩ := (ih v).mp hv
      refine ⟨?_, ?_, by omega, ?_⟩
      · intro σ hσ
        rcases List.mem_append.mp hσ with h1 | h2
        · rcases List.mem_append.mp h1 with h11 | h12
          · rcases hx σ h11 with rfl | rfl <;> tauto
          · rw [List.mem_singleton.mp h12]; right; right; rfl
        · exact hva σ h2
      · have hxc : x.count c = 0 := List.count_eq_zero.mpr fun h => by
          rcases hx c h with h1 | h2
          · exact hac h1.symm
          · exact hbc h2.symm
        simp [hxc, hvc]
      · intro _
        by_cases hk0 : k = 0
        · rw [hv0 hk0, List.append_nil]; exact ⟨x, rfl⟩
        · rcases hve (by omega) with ⟨p, rfl⟩
          exact ⟨x ++ [c] ++ p, by simp [List.append_assoc]⟩
    · rintro ⟨hall, hcnt, _, hlast⟩
      -- Split `w` at its first occurrence of `c`.
      have hsplit : ∀ l : List Alph, (∀ σ ∈ l, σ = a ∨ σ = b ∨ σ = c) → c ∈ l →
          ∃ x r : List Alph, l = x ++ [c] ++ r ∧ (∀ σ ∈ x, σ = a ∨ σ = b) := by
        intro l; induction l with
        | nil => intro _ h; cases h
        | cons σ rest ihl =>
          intro h1 h2
          by_cases hσc : σ = c
          · subst hσc; exact ⟨[], rest, by simp, by simp⟩
          · have hσab : σ = a ∨ σ = b := by
              rcases h1 σ (by simp) with h | h | h
              · exact Or.inl h
              · exact Or.inr h
              · exact absurd h hσc
            have hcr : c ∈ rest := by
              rcases List.mem_cons.mp h2 with rfl | hr
              · exact absurd rfl hσc
              · exact hr
            rcases ihl (fun τ hτ => h1 τ (List.mem_cons_of_mem _ hτ)) hcr with ⟨x, r, rfl, hx⟩
            exact ⟨σ :: x, r, by simp, fun τ hτ => by
              rcases List.mem_cons.mp hτ with rfl | hx'
              · exact hσab
              · exact hx τ hx'⟩
      have hcw : c ∈ w := List.count_pos_iff.mp (by omega)
      rcases hsplit w hall hcw with ⟨x, r, rfl, hx⟩
      have hxc : x.count c = 0 := List.count_eq_zero.mpr fun h => by
        rcases hx c h with h1 | h2
        · exact hac h1.symm
        · exact hbc h2.symm
      have hrc : r.count c = k := by simp [hxc] at hcnt; omega
      refine ⟨x ++ [c], r, rfl, ⟨x, [c], rfl, (ufRegex_ab_matches a b x).mpr hx, rfl⟩, ?_⟩
      rw [ih r]
      refine ⟨fun τ hτ => hall τ (by simp [hτ]), hrc, ?_, ?_⟩
      · intro hk0
        rcases hlast (by omega) with ⟨p, hp⟩
        by_contra hrne
        have hr_last : r.getLast hrne = c := by
          have := congrArg List.getLast? hp
          rw [List.getLast?_append_of_ne_nil _ hrne,
              List.getLast?_eq_some_getLast hrne, List.getLast?_append_of_ne_nil p (List.cons_ne_nil _ _),
              List.getLast?_singleton] at this
          exact Option.some.inj this
        have hcr : c ∈ r := hr_last ▸ List.getLast_mem hrne
        have : 0 < r.count c := List.count_pos_iff.mpr hcr
        omega
      · intro hk1
        have hrne : r ≠ [] := by intro he; rw [he] at hrc; simp at hrc; omega
        rcases hlast (by omega) with ⟨p, hp⟩
        have hr_last : r.getLast hrne = c := by
          have := congrArg List.getLast? hp
          rw [List.getLast?_append_of_ne_nil _ hrne,
              List.getLast?_eq_some_getLast hrne, List.getLast?_append_of_ne_nil p (List.cons_ne_nil _ _),
              List.getLast?_singleton] at this
          exact Option.some.inj this
        exact ⟨r.dropLast, by rw [← hr_last, List.dropLast_append_getLast hrne]⟩

theorem nfaK_ufRegex_equiv (hac : a ≠ c) (hbc : b ≠ c) {m : ℕ} (hm : 1 ≤ m) (w : List Alph) :
    (ufRegexK a b c m).matches w ↔ (nfaK a b c m hm).accepts w := by
  rw [nfaK_accepts_iff a b c hac hbc hm]
  set ab : UFRegex Alph := .star (.cat (.star (.char a)) (.star (.char b)))
  set blk : UFRegex Alph := .cat ab (.char c)
  have hstar : ∀ v : List Alph, (UFRegex.star (blk.pow m)).matches v ↔
      (∀ σ ∈ v, σ = a ∨ σ = b ∨ σ = c) ∧ v.count c % m = 0 ∧ (v ≠ [] → ∃ p, v = p ++ [c]) := by
    intro v; constructor
    · rintro ⟨ws, rfl, hws⟩
      induction ws with
      | nil => simp
      | cons u rest ih =>
        have ⟨hua, huc, _, hue⟩ := (ufRegex_blk_pow_matches a b c hac hbc m u).mp (hws u (by simp))
        have ⟨hra, hrc, hre⟩ := ih (fun t ht => hws t (List.mem_cons_of_mem _ ht))
        refine ⟨fun σ hσ => ?_, ?_, ?_⟩
        · rcases List.mem_append.mp hσ with h1 | h2
          · exact hua σ h1
          · exact hra σ h2
        · simp only [List.flatten_cons, List.count_append, huc]
          rw [Nat.add_mod, Nat.mod_self, zero_add, Nat.mod_mod, hrc]
        · intro _
          by_cases hrf : rest.flatten = []
          · simp only [List.flatten_cons, hrf, List.append_nil]; exact hue hm
          · rcases hre hrf with ⟨p, hp⟩
            exact ⟨u ++ p, by simp [hp, List.append_assoc]⟩
    · intro ⟨hva, hvc, hve⟩
      set q := v.count c / m
      have hvq : v.count c = q * m := by
        have := Nat.div_add_mod (v.count c) m; rw [hvc, add_zero] at this; rw [mul_comm, this]
      have hgen : ∀ (q : ℕ) (v : List Alph),
          (∀ σ ∈ v, σ = a ∨ σ = b ∨ σ = c) → v.count c = q * m → (v ≠ [] → ∃ p, v = p ++ [c]) →
          (UFRegex.star (blk.pow m)).matches v := by
        intro q; induction q with
        | zero =>
          intro v _ hc0 hve
          have hv_nil : v = [] := by
            by_contra hne
            rcases hve hne with ⟨p, rfl⟩
            simp at hc0
          exact ⟨[], hv_nil.symm, by simp⟩
        | succ q ihq =>
          intro v hva hcq hve
          have hpow_eq : blk.pow ((q + 1) * m) = blk.pow (m + q * m) := by congr 1; ring
          have hsplit_pow : ∀ (r : UFRegex Alph) (i j : ℕ) (u : List Alph),
              (r.pow (i + j)).matches u → (UFRegex.cat (r.pow i) (r.pow j)).matches u := by
            intro r i; induction i with
            | zero => intro j u hu; exact ⟨[], u, rfl, rfl, by simpa using hu⟩
            | succ i ihi =>
              intro j u hu
              rw [Nat.succ_add] at hu
              rcases hu with ⟨x, y, rfl, hx, hy⟩
              rcases ihi j y hy with ⟨y₁, y₂, rfl, hy₁, hy₂⟩
              exact ⟨x ++ y₁, y₂, by simp [List.append_assoc], ⟨x, y₁, rfl, hx, hy₁⟩, hy₂⟩
          have hall_pow : (blk.pow ((q + 1) * m)).matches v := by
            rw [ufRegex_blk_pow_matches a b c hac hbc]
            have hpos_qm : 0 < (q + 1) * m := by positivity
            exact ⟨hva, hcq, by intro h; omega, fun _ =>
              hve (by intro he; rw [he] at hcq; simp at hcq; omega)⟩
          rw [hpow_eq] at hall_pow
          rcases hsplit_pow blk m (q * m) v hall_pow with ⟨u, r, rfl, hu, hr⟩
          rcases (ufRegex_blk_pow_matches a b c hac hbc (q * m) r).mp hr with ⟨hra, hrc, hr0, hre⟩
          rcases ihq r hra hrc (fun hne => hre (by by_contra h0; exact hne (hr0 (by omega)))) with ⟨ws, hws, hmem⟩
          exact ⟨u :: ws, by simp [hws], fun t ht => by
            rcases List.mem_cons.mp ht with rfl | ht'
            · exact hu
            · exact hmem t ht'⟩
      exact hgen q v hva hvq hve
  constructor
  · rintro ⟨p, s, rfl, hp, ⟨q, t, rfl, hq, ht⟩⟩
    obtain ⟨hpa, hpc, _, _⟩ := (ufRegex_blk_pow_matches a b c hac hbc (m - 1) p).mp hp
    obtain ⟨hqa, hqc, _⟩ := (hstar q).mp hq
    have hta := (ufRegex_ab_matches a b t).mp ht
    have htc : t.count c = 0 := List.count_eq_zero.mpr fun h => by
      rcases hta c h with h1 | h2
      · exact hac h1.symm
      · exact hbc h2.symm
    refine ⟨fun σ hσ => ?_, ?_⟩
    · rcases List.mem_append.mp hσ with h1 | h2
      · exact hpa σ h1
      · rcases List.mem_append.mp h2 with h21 | h22
        · exact hqa σ h21
        · rcases hta σ h22 with rfl | rfl <;> tauto
    · simp only [List.count_append, hpc, htc, add_zero]
      rw [Nat.add_mod, hqc, add_zero, Nat.mod_mod, Nat.mod_eq_of_lt (by omega)]
  · rintro ⟨hall, hmod⟩
    -- Split `w` at its last occurrence of `c`.
    have hsplit_last : ∀ l : List Alph, (∀ σ ∈ l, σ = a ∨ σ = b ∨ σ = c) →
        ∃ u t : List Alph, l = u ++ t ∧ (u ≠ [] → ∃ p, u = p ++ [c]) ∧ (∀ σ ∈ t, σ = a ∨ σ = b) := by
      intro l; induction l using List.reverseRecOn with
      | nil => intro _; exact ⟨[], [], rfl, fun h => absurd rfl h, by simp⟩
      | append_singleton l σ ihl =>
        intro h1
        by_cases hσc : σ = c
        · subst hσc; exact ⟨l ++ [σ], [], by simp, fun _ => ⟨l, rfl⟩, by simp⟩
        · have hσab : σ = a ∨ σ = b := by
            rcases h1 σ (by simp) with h | h | h
            · exact Or.inl h
            · exact Or.inr h
            · exact absurd h hσc
          rcases ihl (fun τ hτ => h1 τ (List.mem_append_left _ hτ)) with ⟨u, t, rfl, hu, ht⟩
          exact ⟨u, t ++ [σ], by simp [List.append_assoc], hu, fun τ hτ => by
            rcases List.mem_append.mp hτ with h2 | h3
            · exact ht τ h2
            · rw [List.mem_singleton.mp h3]; exact hσab⟩
    rcases hsplit_last w hall with ⟨u, t, rfl, hu_last, ht_ab⟩
    have htc : t.count c = 0 := List.count_eq_zero.mpr fun h => by
      rcases ht_ab c h with h1 | h2
      · exact hac h1.symm
      · exact hbc h2.symm
    have huc_mod : u.count c % m = m - 1 := by simpa [htc] using hmod
    have huc_ge : m - 1 ≤ u.count c := by
      have := Nat.div_add_mod (u.count c) m; omega
    have hsplit_pow : ∀ (r : UFRegex Alph) (i j : ℕ) (x : List Alph),
        (r.pow (i + j)).matches x → (UFRegex.cat (r.pow i) (r.pow j)).matches x := by
      intro r i; induction i with
      | zero => intro j x hx; exact ⟨[], x, rfl, rfl, by simpa using hx⟩
      | succ i ihi =>
        intro j x hx
        rw [Nat.succ_add] at hx
        rcases hx with ⟨x₁, x₂, rfl, hx₁, hx₂⟩
        rcases ihi j x₂ hx₂ with ⟨y₁, y₂, rfl, hy₁, hy₂⟩
        exact ⟨x₁ ++ y₁, y₂, by simp [List.append_assoc], ⟨x₁, y₁, rfl, hx₁, hy₁⟩, hy₂⟩
    set d := u.count c - (m - 1)
    have hu_pow : (blk.pow ((m - 1) + d)).matches u := by
      rw [ufRegex_blk_pow_matches a b c hac hbc]
      refine ⟨fun τ hτ => hall τ (List.mem_append_left _ hτ), by omega, ?_, fun h1 =>
        hu_last (by intro he; have hc0 : u.count c = 0 := (by simp [he]); omega)⟩
      intro h0
      by_contra hune
      rcases hu_last hune with ⟨p, hp_eq⟩
      have hcnt1 : 1 ≤ u.count c := by rw [hp_eq]; simp
      omega
    have hd_mod : d % m = 0 := by
      have hdm := Nat.div_add_mod (u.count c) m
      rw [show d = m * (u.count c / m) by omega, Nat.mul_mod_right]
    rcases hsplit_pow blk (m - 1) d u hu_pow with ⟨p, q, rfl, hp, hq⟩
    rcases (ufRegex_blk_pow_matches a b c hac hbc d q).mp hq with ⟨hqa, hqc, hq0, hqe⟩
    have hq_mod : q.count c % m = 0 := hqc.symm ▸ hd_mod
    refine ⟨p, q ++ t, by simp [List.append_assoc], hp,
      ⟨q, t, rfl, (hstar q).mpr ⟨hqa, hq_mod, fun hne => hqe (by by_contra h0; exact hne (hq0 (by omega)))⟩,
       (ufRegex_ab_matches a b t).mpr ht_ab⟩⟩

/-! ## Section 3: Reachability Strings `x_S`, Complement Strings `y_T`, and `m * 2^n` Fooling Set -/

lemma nfaL_step_a {n : ℕ} (hn : 1 ≤ n) (S : Finset (Fin n)) (r : Fin n) :
    r ∈ (nfaL a b c n hn).stepSet S a ↔ ∃ q ∈ S, q.val + 1 = r.val := by
  simp only [NFA.stepSet, NFA.toMNFA, MNFA.stepSet, Finset.mem_biUnion, nfaL, ↓reduceIte]
  constructor
  · rintro ⟨q, hq, hr⟩
    split_ifs at hr with h
    · exact ⟨q, hq, (congrArg Fin.val (Finset.mem_singleton.mp hr)).symm⟩
    · exact absurd hr (Finset.notMem_empty _)
  · rintro ⟨q, hq, hqr⟩
    have h : q.val + 1 < n := hqr ▸ r.isLt
    exact ⟨q, hq, by simp only [h, ↓reduceDIte, Finset.mem_singleton]; exact Fin.ext hqr.symm⟩

lemma nfaL_step_b (hab : a ≠ b) {n : ℕ} (hn : 1 ≤ n) (S : Finset (Fin n)) (hSne : S.Nonempty) :
    (nfaL a b c n hn).stepSet S b = insert ⟨0, by omega⟩ S := by
  ext r
  simp only [NFA.stepSet, NFA.toMNFA, MNFA.stepSet, Finset.mem_biUnion, nfaL, hab.symm, ↓reduceIte,
    Finset.mem_insert, Finset.mem_singleton]
  constructor
  · rintro ⟨q, hq, rfl | rfl⟩
    · exact Or.inl rfl
    · exact Or.inr hq
  · rintro (rfl | hr)
    · rcases hSne with ⟨q, hq⟩; exact ⟨q, hq, Or.inl rfl⟩
    · exact ⟨r, hr, Or.inr rfl⟩

lemma nfaL_step_c_of_not_last (hac : a ≠ c) (hbc : b ≠ c) {n : ℕ} (hn : 1 ≤ n)
    (S : Finset (Fin n)) (hnot : (⟨n - 1, by omega⟩ : Fin n) ∉ S) :
    (nfaL a b c n hn).stepSet S c = S := by
  ext r
  simp only [NFA.stepSet, NFA.toMNFA, MNFA.stepSet, Finset.mem_biUnion, nfaL, hac.symm, hbc.symm, ↓reduceIte]
  constructor
  · rintro ⟨q, hq, hr⟩
    have hqne : q.val + 1 ≠ n := fun h => by
      have hqe : q = ⟨n - 1, by omega⟩ := Fin.ext (by dsimp; omega)
      exact hnot (hqe ▸ hq)
    simp only [hqne, ↓reduceIte, Finset.mem_singleton] at hr
    exact hr ▸ hq
  · intro hr
    have hrne : r.val + 1 ≠ n := fun h => by
      have hre : r = ⟨n - 1, by omega⟩ := Fin.ext (by dsimp; omega)
      exact hnot (hre ▸ hr)
    exact ⟨r, hr, by simp [hrne]⟩

lemma nfaL_step_c_of_last (hac : a ≠ c) (hbc : b ≠ c) {n : ℕ} (hn : 1 ≤ n)
    (S : Finset (Fin n)) (hmem : (⟨n - 1, by omega⟩ : Fin n) ∈ S) :
    (nfaL a b c n hn).stepSet S c = Finset.univ := by
  ext r
  simp only [NFA.stepSet, NFA.toMNFA, MNFA.stepSet, Finset.mem_biUnion, nfaL, hac.symm, hbc.symm,
    ↓reduceIte, Finset.mem_univ, iff_true]
  exact ⟨⟨n - 1, by omega⟩, hmem, by simp [show n - 1 + 1 = n by omega]⟩

lemma nfaL_run_a_rep {n : ℕ} (hn : 1 ≤ n) :
    ∀ (t : ℕ) (S : Finset (Fin n)) (r : Fin n),
      r ∈ (nfaL a b c n hn).runSet S (List.replicate t a) ↔ ∃ q ∈ S, q.val + t = r.val := by
  intro t; induction t with
  | zero =>
    intro S r; simp [NFA.runSet, NFA.toMNFA, MNFA.runSet]
    exact ⟨fun h => ⟨r, h, rfl⟩, fun ⟨q, hq, hqr⟩ => Fin.ext hqr ▸ hq⟩
  | succ t ih =>
    intro S r
    rw [List.replicate_succ]
    change r ∈ (nfaL a b c n hn).runSet ((nfaL a b c n hn).stepSet S a) (List.replicate t a) ↔ _
    rw [ih]
    constructor
    · rintro ⟨p, hp, hpt⟩
      rcases (nfaL_step_a a b c hn S p).mp hp with ⟨q, hq, hqp⟩
      exact ⟨q, hq, by omega⟩
    · rintro ⟨q, hq, hqt⟩
      have hp_lt : q.val + 1 < n := by have := r.isLt; omega
      exact ⟨⟨q.val + 1, hp_lt⟩, (nfaL_step_a a b c hn S _).mpr ⟨q, hq, rfl⟩, by dsimp; omega⟩

lemma nfaL_run_c_rep_last (hac : a ≠ c) (hbc : b ≠ c) {n : ℕ} (hn : 1 ≤ n) :
    ∀ (p : ℕ) (S : Finset (Fin n)),
      (⟨n - 1, by omega⟩ : Fin n) ∈ (nfaL a b c n hn).runSet S (List.replicate p c) ↔
        (⟨n - 1, by omega⟩ : Fin n) ∈ S := by
  intro p; induction p with
  | zero => intro S; rfl
  | succ p ih =>
    intro S
    rw [List.replicate_succ]
    change _ ∈ (nfaL a b c n hn).runSet ((nfaL a b c n hn).stepSet S c) (List.replicate p c) ↔ _
    rw [ih]
    by_cases h : (⟨n - 1, by omega⟩ : Fin n) ∈ S
    · rw [nfaL_step_c_of_last a b c hac hbc hn S h]; simp [h]
    · rw [nfaL_step_c_of_not_last a b c hac hbc hn S h]

lemma nfaL_run_c_rep_zero (hac : a ≠ c) (hbc : b ≠ c) {n : ℕ} (hn : 1 ≤ n) (i : ℕ) :
    (nfaL a b c n hn).runSet {⟨0, by omega⟩} (List.replicate i c) = {⟨0, by omega⟩} := by
  induction i with
  | zero => rfl
  | succ i ih =>
    rw [List.replicate_succ]
    change (nfaL a b c n hn).runSet ((nfaL a b c n hn).stepSet {⟨0, by omega⟩} c) _ = _
    have hstep : (nfaL a b c n hn).stepSet {⟨0, by omega⟩} c = {⟨0, by omega⟩} := by
      ext r; simp only [NFA.stepSet, NFA.toMNFA, MNFA.stepSet, Finset.mem_biUnion, Finset.mem_singleton,
        exists_eq_left, nfaL, hac.symm, hbc.symm, ↓reduceIte]
      split_ifs with h1
      · simp only [Finset.mem_univ, true_iff]; exact Fin.ext (by have := r.isLt; dsimp; omega)
      · exact Finset.mem_singleton
    rw [hstep, ih]

/-- Existence of `c`-free reachability string `x_S` for every `S : Finset (Fin n)`. -/
lemma exists_reach_word (hab : a ≠ b) (hac : a ≠ c) (hbc : b ≠ c) {n : ℕ} (hn : 1 ≤ n)
    (S : Finset (Fin n)) :
    ∃ x : List Alph, (∀ σ ∈ x, σ = a ∨ σ = b) ∧ (nfaL a b c n hn).runSet {⟨0, by omega⟩} x = S := by
  classical
  have hstrong : ∀ (k : ℕ) (S : Finset (Fin n)), S.card = k →
      ∃ x : List Alph, (∀ σ ∈ x, σ = a ∨ σ = b) ∧ (nfaL a b c n hn).runSet {⟨0, by omega⟩} x = S := by
    intro k; induction k with
    | zero =>
      intro S hS0
      rw [Finset.card_eq_zero.mp hS0]
      refine ⟨List.replicate n a, fun σ hσ => Or.inl (List.eq_of_mem_replicate hσ), ?_⟩
      ext r; simp only [nfaL_run_a_rep, Finset.mem_singleton, Finset.notMem_empty, iff_false,
        not_exists, not_and]
      rintro _ rfl h; have := r.isLt; dsimp at h; omega
    | succ k ih =>
      intro S hSk
      have hSne : S.Nonempty := Finset.card_pos.mp (by omega)
      let i₁ := S.min' hSne
      have hi₁ : i₁ ∈ S := Finset.min'_mem S hSne
      let Srest : Finset (Fin n) := S.erase i₁
      by_cases h0 : k = 0
      · have hSeq : S = {i₁} := by
          have : Srest.card = 0 := by rw [Finset.card_erase_of_mem hi₁]; omega
          have he : Srest = ∅ := Finset.card_eq_zero.mp this
          rw [← Finset.insert_erase hi₁, show S.erase i₁ = ∅ from he]; rfl
        rw [hSeq]
        refine ⟨List.replicate i₁.val a, fun σ hσ => Or.inl (List.eq_of_mem_replicate hσ), ?_⟩
        ext r; simp only [nfaL_run_a_rep, Finset.mem_singleton]
        exact ⟨fun ⟨q, hq, hqr⟩ => Fin.ext (by rw [hq] at hqr; dsimp at hqr; omega), fun h => ⟨⟨0, by omega⟩, rfl, by rw [h]; dsimp; omega⟩⟩
      · let S' : Finset (Fin n) := Srest.image (fun q => ⟨q.val - i₁.val, by have := q.isLt; omega⟩)
        have hS'_card : S'.card = k := by
          rw [Finset.card_image_of_injOn]
          · rw [Finset.card_erase_of_mem hi₁]; omega
          · intro q₁ hq₁ q₂ hq₂ heq
            have h1 : i₁.val ≤ q₁.val := Finset.min'_le S q₁ (Finset.mem_of_mem_erase hq₁)
            have h2 : i₁.val ≤ q₂.val := Finset.min'_le S q₂ (Finset.mem_of_mem_erase hq₂)
            have hv := congrArg Fin.val heq; dsimp at hv
            exact Fin.ext (by omega)
        have hS'_ne : S'.Nonempty := Finset.card_pos.mp (by omega)
        rcases ih S' hS'_card with ⟨x', hx'_ab, hx'_run⟩
        refine ⟨x' ++ [b] ++ List.replicate i₁.val a, ?_, ?_⟩
        · intro σ hσ
          rcases List.mem_append.mp hσ with h1 | h2
          · rcases List.mem_append.mp h1 with h11 | h12
            · exact hx'_ab σ h11
            · rw [List.mem_singleton.mp h12]; exact Or.inr rfl
          · exact Or.inl (List.eq_of_mem_replicate h2)
        · have happ := MNFA.runSet_append (nfaL a b c n hn).toMNFA {⟨0, by omega⟩} (x' ++ [b]) (List.replicate i₁.val a)
          have happ2 := MNFA.runSet_append (nfaL a b c n hn).toMNFA {⟨0, by omega⟩} x' [b]
          change (nfaL a b c n hn).toMNFA.runSet _ _ = S
          rw [happ, happ2, show (nfaL a b c n hn).toMNFA.runSet _ x' = S' from hx'_run]
          change (nfaL a b c n hn).runSet ((nfaL a b c n hn).stepSet S' b) (List.replicate i₁.val a) = S
          rw [nfaL_step_b a b c hab hn S' hS'_ne]
          ext r; rw [nfaL_run_a_rep]
          constructor
          · rintro ⟨q, hq, hqr⟩
            rcases Finset.mem_insert.mp hq with rfl | hqS'
            · exact Fin.ext (by dsimp at hqr; omega : i₁.val = r.val) ▸ hi₁
            · rcases Finset.mem_image.mp hqS' with ⟨p, hp, rfl⟩
              have hpS : p ∈ S := Finset.mem_of_mem_erase hp
              have hpi : i₁.val ≤ p.val := Finset.min'_le S p hpS
              exact Fin.ext (by dsimp at hqr; omega : p.val = r.val) ▸ hpS
          · intro hrS
            by_cases hri : r = i₁
            · subst hri; exact ⟨⟨0, by omega⟩, Finset.mem_insert_self _ _, by simp⟩
            · have hri_le : i₁.val ≤ r.val := Finset.min'_le S r hrS
              refine ⟨⟨r.val - i₁.val, by have := r.isLt; omega⟩, Finset.mem_insert_of_mem ?_, by dsimp; omega⟩
              exact Finset.mem_image.mpr ⟨r, Finset.mem_erase.mpr ⟨hri, hrS⟩, rfl⟩
  exact hstrong S.card S rfl

/-- Single step block `y_t` of `y_T`: `a` if `n - 1 - idx ∈ T`, else `c a`. -/
def yBlock (n : ℕ) (T : Finset (Fin n)) (t : ℕ) (ht : t < n) : List Alph :=
  if (⟨n - 1 - t, by omega⟩ : Fin n) ∈ T then [a] else [c, a]

/-- Prefix `y_1 ⋯ y_k` of `y_T` for `k ≤ n`. -/
def yPref (n : ℕ) (T : Finset (Fin n)) : (k : ℕ) → k ≤ n → List Alph
  | 0, _ => []
  | k + 1, hk => yPref n T k (by omega) ++ yBlock a c n T k (by omega)

/-- Complement string `y_T` (`PROOF.md` Step 3.2). -/
def yWord (n : ℕ) (T : Finset (Fin n)) : List Alph :=
  let E : Finset (Fin n) := Finset.univ.filter (fun q => q.val + 1 < n)
  if T = E then [c] else yPref a c n T n le_rfl

lemma yPref_mem_ac {n : ℕ} (T : Finset (Fin n)) :
    ∀ (k : ℕ) (hk : k ≤ n) (σ : Alph), σ ∈ yPref a c n T k hk → σ = a ∨ σ = b ∨ σ = c := by
  intro k; induction k with
  | zero => intro _ _ h; cases h
  | succ k ih =>
    intro hk σ hσ
    rcases List.mem_append.mp hσ with h1 | h2
    · exact ih (by omega) σ h1
    · unfold yBlock at h2; split_ifs at h2 <;> simp at h2 <;> rcases h2 with rfl | rfl <;> tauto

lemma yWord_mem_abc {n : ℕ} (T : Finset (Fin n)) (σ : Alph) (hσ : σ ∈ yWord a c n T) :
    σ = a ∨ σ = b ∨ σ = c := by
  unfold yWord at hσ; dsimp only at hσ; split_ifs at hσ
  · simp at hσ; right; right; exact hσ
  · exact yPref_mem_ac a b c T n le_rfl σ hσ

lemma nfaL_yBlock_shift (hac : a ≠ c) (hbc : b ≠ c) {n : ℕ} (hn : 1 ≤ n)
    (T : Finset (Fin n)) (t : ℕ) (ht : t < n) (R : Finset (Fin n))
    (q : Fin n) (hq : q ∈ R) (hq1 : q.val + 1 < n) :
    (⟨q.val + 1, hq1⟩ : Fin n) ∈ (nfaL a b c n hn).runSet R (yBlock a c n T t ht) := by
  unfold yBlock; split_ifs
  · exact (nfaL_step_a a b c hn R _).mpr ⟨q, hq, rfl⟩
  · change _ ∈ (nfaL a b c n hn).stepSet ((nfaL a b c n hn).stepSet R c) a
    apply (nfaL_step_a a b c hn _ _).mpr
    refine ⟨q, ?_, rfl⟩
    by_cases hlast : (⟨n - 1, by omega⟩ : Fin n) ∈ R
    · rw [nfaL_step_c_of_last a b c hac hbc hn R hlast]; exact Finset.mem_univ _
    · rw [nfaL_step_c_of_not_last a b c hac hbc hn R hlast]; exact hq

/-- **Lemma 1 (`PROOF.md` §2 Step 3):** Complement string characterization. -/
lemma lemma1_yWord (hac : a ≠ c) (hbc : b ≠ c) {n : ℕ} (hn : 1 ≤ n) (S T : Finset (Fin n)) :
    (⟨n - 1, by omega⟩ : Fin n) ∉ (nfaL a b c n hn).runSet S (yWord a c n S) ∧
    (S ≠ T →
      (⟨n - 1, by omega⟩ : Fin n) ∈ (nfaL a b c n hn).runSet S (yWord a c n T) ∨
      (⟨n - 1, by omega⟩ : Fin n) ∈ (nfaL a b c n hn).runSet T (yWord a c n S)) := by
  let E : Finset (Fin n) := Finset.univ.filter (fun q => q.val + 1 < n)
  let last : Fin n := ⟨n - 1, by omega⟩
  have hlast_not_E : last ∉ E := by simp [E, last]; omega
  constructor
  · unfold yWord; dsimp only
    split_ifs with hSE
    · rw [hSE]
      change last ∉ (nfaL a b c n hn).stepSet E c
      rw [nfaL_step_c_of_not_last a b c hac hbc hn E hlast_not_E]
      exact hlast_not_E
    · have hpref : ∀ (k : ℕ) (hk : k ≤ n) (r : Fin n),
          r ∈ (nfaL a b c n hn).runSet S (yPref a c n S k hk) ↔ ∃ q ∈ S, q.val + k = r.val := by
        intro k; induction k with
        | zero =>
          intro _ r; simp [yPref, NFA.runSet, NFA.toMNFA, MNFA.runSet]
          exact ⟨fun h => ⟨r, h, rfl⟩, fun ⟨q, hq, hqr⟩ => Fin.ext hqr ▸ hq⟩
        | succ k ih =>
          intro hk r
          simp only [yPref]
          rw [show (nfaL a b c n hn).runSet S (_ ++ _) =
              (nfaL a b c n hn).runSet ((nfaL a b c n hn).runSet S (yPref a c n S k (by omega)))
                (yBlock a c n S k (by omega)) from MNFA.runSet_append (nfaL a b c n hn).toMNFA _ _ _]
          unfold yBlock
          split_ifs with hmem
          · change r ∈ (nfaL a b c n hn).stepSet _ a ↔ _
            rw [nfaL_step_a]
            constructor
            · rintro ⟨p, hp, hpr⟩
              rcases (ih (by omega) p).mp hp with ⟨q, hq, hqp⟩
              exact ⟨q, hq, by omega⟩
            · rintro ⟨q, hq, hqr⟩
              exact ⟨⟨q.val + k, by have := r.isLt; omega⟩, (ih (by omega) _).mpr ⟨q, hq, rfl⟩, by omega⟩
          · have hnl : last ∉ (nfaL a b c n hn).runSet S (yPref a c n S k (by omega)) := by
              intro hl
              rcases (ih (by omega) last).mp hl with ⟨q, hq, hql⟩
              have hqe : q = ⟨n - 1 - k, by omega⟩ := Fin.ext (by dsimp [last] at hql ⊢; omega)
              exact hmem (hqe ▸ hq)
            change r ∈ (nfaL a b c n hn).stepSet ((nfaL a b c n hn).stepSet _ c) a ↔ _
            rw [nfaL_step_c_of_not_last a b c hac hbc hn _ hnl, nfaL_step_a]
            constructor
            · rintro ⟨p, hp, hpr⟩
              rcases (ih (by omega) p).mp hp with ⟨q, hq, hqp⟩
              exact ⟨q, hq, by omega⟩
            · rintro ⟨q, hq, hqr⟩
              exact ⟨⟨q.val + k, by have := r.isLt; omega⟩, (ih (by omega) _).mpr ⟨q, hq, rfl⟩, by omega⟩
      intro hl
      rcases (hpref n le_rfl last).mp hl with ⟨q, _, hql⟩
      dsimp [last] at hql; omega
  · have hone : ∀ (A B : Finset (Fin n)), (A \ B).Nonempty →
        last ∈ (nfaL a b c n hn).runSet A (yWord a c n B) := by
      intro A B hdiff
      rcases hdiff with ⟨j₀, hj₀⟩
      rcases Finset.mem_sdiff.mp hj₀ with ⟨hj₀A, hj₀nB⟩
      unfold yWord; dsimp only
      split_ifs with hBE
      · have hj₀_last : j₀ = last := by
          apply Fin.ext; dsimp [last]
          by_contra hne
          exact hj₀nB (hBE.symm ▸ Finset.mem_filter.mpr ⟨Finset.mem_univ _, by have := j₀.isLt; omega⟩)
        have hlA : (⟨n - 1, by omega⟩ : Fin n) ∈ A := hj₀_last ▸ hj₀A
        change last ∈ (nfaL a b c n hn).stepSet A c
        rw [nfaL_step_c_of_last a b c hac hbc hn A hlA]
        exact Finset.mem_univ _
      · have hEB_ne : (E \ B).Nonempty := by
          by_contra hemp
          rw [Finset.not_nonempty_iff_eq_empty, Finset.sdiff_eq_empty_iff_subset] at hemp
          have hBuniv : B = Finset.univ := by
            ext q; simp only [Finset.mem_univ, iff_true]
            by_cases hql : q = last
            · by_contra hnl
              apply hBE; ext r; constructor
              · intro hrB
                by_cases hrl : r = last
                · exact absurd (hrl ▸ hrB : last ∈ B) (by rwa [hql] at hnl)
                · exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, by have := r.isLt; have : r.val ≠ n - 1 := fun h => hrl (Fin.ext h); omega⟩
              · exact fun hrE => hemp hrE
            · exact hemp (Finset.mem_filter.mpr ⟨Finset.mem_univ _, by have := q.isLt; have : q.val ≠ n - 1 := fun h => hql (Fin.ext h); omega⟩)
          exact hj₀nB (hBuniv.symm ▸ Finset.mem_univ _)
        let j₁ := (E \ B).min' hEB_ne
        have hj₁_mem : j₁ ∈ E \ B := Finset.min'_mem _ hEB_ne
        have hj₁E : j₁.val + 1 < n := (Finset.mem_filter.mp (Finset.mem_sdiff.mp hj₁_mem).1).2
        have hj₁nB : j₁ ∉ B := (Finset.mem_sdiff.mp hj₁_mem).2
        have hj₁_le : j₁.val ≤ j₀.val := by
          by_cases h0 : j₀.val + 1 < n
          · exact Finset.min'_le _ j₀ (Finset.mem_sdiff.mpr ⟨Finset.mem_filter.mpr ⟨Finset.mem_univ _, h0⟩, hj₀nB⟩)
          · omega
        -- Helper: shift membership forward along `yPref` from step `k₁` to `k₂`.
        have hadvance : ∀ (k : ℕ) (hk : k ≤ n) (d : ℕ) (hd : k + d ≤ n) (q : Fin n) (hqd : q.val + d < n),
            q ∈ (nfaL a b c n hn).runSet A (yPref a c n B k hk) →
            (⟨q.val + d, hqd⟩ : Fin n) ∈ (nfaL a b c n hn).runSet A (yPref a c n B (k + d) hd) := by
          intro k hk d; induction d with
          | zero => intro _ q _ hq; exact hq
          | succ d ihd =>
            intro hd q hqd hq
            have hprev := ihd (by omega) q (by omega) hq
            have hstep := nfaL_yBlock_shift a b c hac hbc hn B (k + d) (by omega) _
              ⟨q.val + d, by omega⟩ hprev (by omega)
            have heq_len : k + (d + 1) = (k + d) + 1 := by omega
            have heq_y : yPref a c n B (k + (d + 1)) hd =
                yPref a c n B (k + d) (by omega) ++ yBlock a c n B (k + d) (by omega) := by
              cases heq_len; rfl
            rw [heq_y, show (nfaL a b c n hn).runSet A (_ ++ _) =
                (nfaL a b c n hn).runSet ((nfaL a b c n hn).runSet A (yPref a c n B (k + d) (by omega)))
                  (yBlock a c n B (k + d) (by omega)) from MNFA.runSet_append (nfaL a b c n hn).toMNFA _ _ _]
            exact hstep
        -- Helper: when `last ∈ S_t` and `n - 1 - t ∉ B`, `S_{t+1}` contains all `r` with `1 ≤ r.val`.
        have hrefill : ∀ (t : ℕ) (ht : t < n),
            (⟨n - 1 - t, by omega⟩ : Fin n) ∉ B →
            last ∈ (nfaL a b c n hn).runSet A (yPref a c n B t (by omega)) →
            ∀ r : Fin n, 1 ≤ r.val → r ∈ (nfaL a b c n hn).runSet A (yPref a c n B (t + 1) (by omega)) := by
          intro t ht hntB hlin r hr1
          simp only [yPref]
          rw [show (nfaL a b c n hn).runSet A (_ ++ _) =
              (nfaL a b c n hn).runSet ((nfaL a b c n hn).runSet A (yPref a c n B t (by omega)))
                (yBlock a c n B t ht) from MNFA.runSet_append (nfaL a b c n hn).toMNFA _ _ _]
          simp only [yBlock, hntB, ↓reduceIte]
          change r ∈ (nfaL a b c n hn).stepSet ((nfaL a b c n hn).stepSet _ c) a
          rw [nfaL_step_c_of_last a b c hac hbc hn _ hlin, nfaL_step_a]
          exact ⟨⟨r.val - 1, by have := r.isLt; omega⟩, Finset.mem_univ _, by dsimp; omega⟩
        set t₀ := n - 1 - j₀.val
        set t₁ := n - 1 - j₁.val
        have hlast_t0 : last ∈ (nfaL a b c n hn).runSet A (yPref a c n B t₀ (by omega)) := by
          have h0 := hadvance 0 (Nat.zero_le _) t₀ (by omega) j₀ (by have := j₀.isLt; omega) hj₀A
          have hqeq : (⟨j₀.val + t₀, by have := j₀.isLt; omega⟩ : Fin n) = last :=
            Fin.ext (by dsimp [last]; have := j₀.isLt; omega)
          rw [hqeq] at h0
          simpa using h0
        have hlast_t1 : last ∈ (nfaL a b c n hn).runSet A (yPref a c n B t₁ (by omega)) := by
          by_cases heq : t₀ = t₁
          · simpa [heq] using hlast_t0
          · have hlt : t₀ < t₁ := by omega
            have hj0_eq : j₀ = ⟨n - 1 - t₀, by omega⟩ := Fin.ext (by dsimp; have := j₀.isLt; omega)
            have hnt0 : (⟨n - 1 - t₀, by omega⟩ : Fin n) ∉ B := hj0_eq ▸ hj₀nB
            have hstart : (⟨n - 1 - (t₁ - (t₀ + 1)), by omega⟩ : Fin n) ∈
                (nfaL a b c n hn).runSet A (yPref a c n B (t₀ + 1) (by omega)) :=
              hrefill t₀ (by omega) hnt0 hlast_t0 _ (by dsimp; omega)
            have h1 := hadvance (t₀ + 1) (by omega) (t₁ - (t₀ + 1)) (by omega)
              ⟨n - 1 - (t₁ - (t₀ + 1)), by omega⟩ (by dsimp; omega) hstart
            have hkeq : t₀ + 1 + (t₁ - (t₀ + 1)) = t₁ := by omega
            have hqeq : (⟨n - 1 - (t₁ - (t₀ + 1)) + (t₁ - (t₀ + 1)), by omega⟩ : Fin n) = last :=
              Fin.ext (by dsimp [last]; omega)
            rw [hqeq] at h1
            simpa [hkeq] using h1
        have hj1_eq : j₁ = ⟨n - 1 - t₁, by omega⟩ := Fin.ext (by dsimp; have := j₁.isLt; omega)
        have hnt1 : (⟨n - 1 - t₁, by omega⟩ : Fin n) ∉ B := hj1_eq ▸ hj₁nB
        have hstart1 : (⟨n - 1 - j₁.val, by omega⟩ : Fin n) ∈
            (nfaL a b c n hn).runSet A (yPref a c n B (t₁ + 1) (by omega)) :=
          hrefill t₁ (by omega) hnt1 hlast_t1 _ (by dsimp; omega)
        have hfin := hadvance (t₁ + 1) (by omega) j₁.val (by omega)
          ⟨n - 1 - j₁.val, by omega⟩ (by dsimp; have := j₁.isLt; omega) hstart1
        have hkeq : t₁ + 1 + j₁.val = n := by have := j₁.isLt; omega
        have hqeq : (⟨n - 1 - j₁.val + j₁.val, by have := j₁.isLt; omega⟩ : Fin n) = last :=
          Fin.ext (by dsimp [last]; have := j₁.isLt; omega)
        rw [hqeq] at hfin
        simpa [hkeq] using hfin
    intro hne
    by_cases h1 : (S \ T).Nonempty
    · exact Or.inl (hone S T h1)
    · right
      apply hone T S
      by_contra h2
      rw [Finset.not_nonempty_iff_eq_empty, Finset.sdiff_eq_empty_iff_subset] at h1 h2
      exact hne (Finset.Subset.antisymm h1 h2)

/-- **Main Lower Bound (`PROOF.md` Theorem 1):**
    For all `m, n ≥ 1` and any alphabet `Alph` with three distinct symbols `a, b, c`, every
    multi-initial-state NFA `M` accepting `L(A_{K, m}) \ L(A_{L, n})` has `≥ m * 2^n` states. -/
theorem theorem1_union_free_difference_lower_bound
    (hab : a ≠ b) (hac : a ≠ c) (hbc : b ≠ c)
    {m n : ℕ} (hm : 1 ≤ m) (hn : 1 ≤ n)
    {P : Type*} [Fintype P] [DecidableEq P] (M : MNFA P Alph)
    (hM : ∀ w : List Alph, M.accepts w ↔ (nfaK a b c m hm).accepts w ∧ ¬ (nfaL a b c n hn).accepts w) :
    m * 2 ^ n ≤ Fintype.card P := by
  choose xW hxW_ab hxW_run using exists_reach_word a b c hab hac hbc hn
  let x : Fin m × Finset (Fin n) → List Alph := fun ⟨i, S⟩ => List.replicate i.val c ++ xW S
  let pPad : Fin m → Finset (Fin n) → ℕ := fun i S =>
    (m - 1 + (m - i.val % m) + (m - (yWord a c n S).count c % m)) % m
  let y : Fin m × Finset (Fin n) → List Alph := fun ⟨i, S⟩ =>
    yWord a c n S ++ List.replicate (pPad i S) c
  have hxW_c0 : ∀ S : Finset (Fin n), (xW S).count c = 0 := fun S =>
    List.count_eq_zero.mpr fun h => by
      rcases hxW_ab S c h with h1 | h2
      · exact hac h1.symm
      · exact hbc h2.symm
  have hxy_abc : ∀ (i j : Fin m) (S T : Finset (Fin n)) (σ : Alph),
      σ ∈ x (i, S) ++ y (j, T) → σ = a ∨ σ = b ∨ σ = c := by
    intro i j S T σ hσ
    simp only [x, y, List.mem_append, List.mem_replicate] at hσ
    rcases hσ with (⟨_, rfl⟩ | h1) | (h2 | ⟨_, rfl⟩)
    · tauto
    · rcases hxW_ab S σ h1 with rfl | rfl <;> tauto
    · exact yWord_mem_abc a b c T σ h2
    · tauto
  have hxy_c : ∀ (i j : Fin m) (S T : Finset (Fin n)),
      (x (i, S) ++ y (j, T)).count c = i.val + (yWord a c n T).count c + pPad j T := by
    intro i j S T
    simp [x, y, hxW_c0]; omega
  have hxy_L : ∀ (i j : Fin m) (S T : Finset (Fin n)),
      (nfaL a b c n hn).accepts (x (i, S) ++ y (j, T)) ↔
        (⟨n - 1, by omega⟩ : Fin n) ∈ (nfaL a b c n hn).runSet S (yWord a c n T) := by
    intro i j S T
    unfold NFA.accepts NFA.toMNFA MNFA.accepts MNFA.acceptsFrom
    simp only [nfaL, x, y]
    change ((nfaL a b c n hn).runSet {⟨0, by omega⟩}
      ((List.replicate i.val c ++ xW S) ++ (yWord a c n T ++ List.replicate (pPad j T) c)) ∩
      {⟨n - 1, by omega⟩}).Nonempty ↔ _
    rw [show (nfaL a b c n hn).runSet _ (_ ++ _) =
        (nfaL a b c n hn).runSet ((nfaL a b c n hn).runSet {⟨0, by omega⟩}
          (List.replicate i.val c ++ xW S)) (yWord a c n T ++ List.replicate (pPad j T) c)
        from MNFA.runSet_append (nfaL a b c n hn).toMNFA _ _ _,
      show (nfaL a b c n hn).runSet {⟨0, by omega⟩} (List.replicate i.val c ++ xW S) =
        (nfaL a b c n hn).runSet ((nfaL a b c n hn).runSet {⟨0, by omega⟩}
          (List.replicate i.val c)) (xW S)
        from MNFA.runSet_append (nfaL a b c n hn).toMNFA _ _ _,
      nfaL_run_c_rep_zero a b c hac hbc hn i.val, hxW_run S,
      show (nfaL a b c n hn).runSet S (yWord a c n T ++ List.replicate (pPad j T) c) =
        (nfaL a b c n hn).runSet ((nfaL a b c n hn).runSet S (yWord a c n T))
          (List.replicate (pPad j T) c)
        from MNFA.runSet_append (nfaL a b c n hn).toMNFA _ _ _]
    simp only [Finset.Nonempty, Finset.mem_inter, Finset.mem_singleton, exists_eq_right]
    exact nfaL_run_c_rep_last a b c hac hbc hn (pPad j T) _
  have hpad_mod : ∀ (i : Fin m) (S : Finset (Fin n)),
      (i.val + (yWord a c n S).count c + pPad i S) % m = m - 1 := by
    intro i S
    dsimp only [pPad]
    rw [Nat.add_mod_mod]
    have hi : i.val % m < m := Nat.mod_lt _ (by omega)
    have hr : (yWord a c n S).count c % m < m := Nat.mod_lt _ (by omega)
    rw [Nat.add_mod (i.val + (yWord a c n S).count c)]
    rw [Nat.add_mod i.val ((yWord a c n S).count c)]
    have hsum : i.val % m + (yWord a c n S).count c % m +
        (m - 1 + (m - i.val % m) + (m - (yWord a c n S).count c % m)) = m - 1 + 2 * m := by omega
    rw [show ((i.val % m + (yWord a c n S).count c % m) % m +
        (m - 1 + (m - i.val % m) + (m - (yWord a c n S).count c % m)) % m) % m =
        (i.val % m + (yWord a c n S).count c % m +
        (m - 1 + (m - i.val % m) + (m - (yWord a c n S).count c % m))) % m by
      rw [Nat.mod_add_mod, Nat.add_mod_mod],
      hsum, show m - 1 + 2 * m = m - 1 + m * 2 by ring, Nat.add_mul_mod_self_left,
      Nat.mod_eq_of_lt (by omega)]
  have hlb := fooling_set_mnfa_lb M x y ?_ ?_
  · rwa [Fintype.card_prod, Fintype.card_fin, Fintype.card_finset, Fintype.card_fin] at hlb
  · rintro ⟨i, S⟩
    rw [hM, nfaK_accepts_iff a b c hac hbc hm, hxy_c, hpad_mod, hxy_L]
    exact ⟨⟨hxy_abc i i S S, rfl⟩, (lemma1_yWord a b c hac hbc hn S S).1⟩
  · rintro ⟨i, S⟩ ⟨j, T⟩ hne
    by_cases hST : S = T
    · subst hST
      have hij : i ≠ j := fun h => hne (by rw [h])
      left
      rw [hM, nfaK_accepts_iff a b c hac hbc hm, hxy_c]
      rintro ⟨⟨_, hmod⟩, _⟩
      have hpad := hpad_mod j S
      have hi : i.val < m := i.isLt
      have hj : j.val < m := j.isLt
      have hmod1 : (i.val + (j.val + (yWord a c n S).count c + pPad j S)) % m =
          (j.val + (i.val + (yWord a c n S).count c + pPad j S)) % m := by congr 1; ring
      rw [Nat.add_mod i.val, Nat.mod_eq_of_lt hi, hpad, Nat.add_mod j.val, Nat.mod_eq_of_lt hj, hmod] at hmod1
      have : i.val = j.val := by
        by_cases h1 : i.val + (m - 1) < m <;> by_cases h2 : j.val + (m - 1) < m
        · rw [Nat.mod_eq_of_lt h1, Nat.mod_eq_of_lt h2] at hmod1; omega
        · rw [Nat.mod_eq_of_lt h1, Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt (by omega)] at hmod1; omega
        · rw [Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt (by omega), Nat.mod_eq_of_lt h2] at hmod1; omega
        · rw [Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt (by omega),
              Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt (by omega)] at hmod1; omega
      exact hij (Fin.ext this)
    · rcases (lemma1_yWord a b c hac hbc hn S T).2 hST with h1 | h2
      · left; rw [hM, hxy_L]; intro ⟨_, hnot⟩; exact hnot h1
      · right; rw [hM, hxy_L]; intro ⟨_, hnot⟩; exact hnot h2

end Witnesses

end OpenMath.Jiraskova2011UnionFreeDifference
