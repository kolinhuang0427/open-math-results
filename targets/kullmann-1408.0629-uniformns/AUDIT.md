# Blind Adversarial Audit Report — `targets/kullmann-1408.0629-uniformns`

- **Auditor:** `c-aud-1` (strictly blind Pro adversarial auditor; author `verify.py` and author `notes/` strictly unread)
- **Date (UTC):** `2026-12-17`
- **Verdict:** **`PASS`** (`0` blocking mathematical or scope defects; `0` minor math defects; `1` tiny cosmetic nit `M1` on `PROOF.md` L238)
- **Files audited (blind):**
  - Primary source: Oliver Kullmann and Xishun Zhao, *"Bounds for variables with few occurrences in conjunctive normal forms"*, `arXiv:1408.0629v5` (2017-01-20; v1 2014-08-04), `tools/.arxiv_cache/eprint/1408.0629/main.tex` (macros L1089, L1109, L1111; §1.3.1 L2065–2095 incl. `que:uniformns` L2091–2093; §12 L4631).
  - Target statement & proof: `targets/kullmann-1408.0629-uniformns/TARGET.md`, `PROOF.md` (`239` lines).
  - Independent checker report & script: `targets/kullmann-1408.0629-uniformns/notes/check-c-chk-2.md`, `notes/check_c_chk_2.py` (`564` lines, inspected and re-executed under `.venv/bin/python -B -W error -u`: exit `0`, AST clean `0 float`, `0 ast.Div`, `0 float_calls`, `PASS`).

---

## 1. Primary-Source Fidelity & Scope (`CHARTER.md` L15) — **VERIFIED**

- **`que:uniformns` (`main.tex` L2091–2093):** *"Is `n(F)` bounded for fixed `k` for `F ∈ ŪMU ∩ MU'_{δ=k}`?"* (And §12 L4631: *"only finitely many possibilities for uniform and nonsingular MUs of a given deficiency."*) Exact verbatim match: `Unicls` (L2072) means all clauses have the same length `p`, with `p` **not** fixed in advance; `Musatns` (L2083) means every literal in `lit(F)` occurs at least twice; `Pcls{p}` means `|C| ≤ p`.
- **Complete settlement (no L15 drift):** Answers `que:uniformns` **YES** for every fixed integer `k` simultaneously over all uniform clause lengths `p ∈ ℕ_0` (Theorem 2: `p ≤ P_k` for `k ≥ 2` and `n(F) ≤ B(k)` for all `k ∈ ℤ`), proving the strictly stronger bounded-width polynomial bound `n(F) ≤ C_k p^{d_k}` for all `F ∈ MU'_{δ=k} ∩ (p-CLS)` (`k, p ≥ 1`, Theorem 1), and concluding only finitely many isomorphism types per `k`. Completely self-contained modulo Hall's marriage theorem (does NOT depend on `kullmann-1604.01288-basicn` or Kleine Büning 2000 as black boxes).

---

## 2. Adversarial Line-by-Line Proof Audit — **PASS**

1. **Lemma 1 (No pure literals, `φ * F ⊆ F`, strict `δ`-monotonicity, L55–70):**
   - `F ∈ MU ⇒ F ≠ ⊤`. (1) Pure literal `x̄` → `φ = ⟨x̄ ↦ 1⟩` gives `φ * F = {C ∈ F : x̄ ∉ C} ⊆ F \ {C_0}`, extending a model of `φ * F` yields a model of `F`. (2) `φ * F ⊆ F` and `v ∈ var(φ) ∩ var(F)` → no clause of `φ * F` is a proper subclause of `C_0` (minimality), and `C_0 ∉ φ * F` (since `v ∉ var(φ * F)`), so `φ * F ⊊ F`, extending yields a model of `F`. (3) Maximizing `δ(F')` over `F' ⊊ F` gives `|var(S) ∩ U| ≥ |S|` for all `S ⊆ R = F \ F'`; Hall produces an injection `μ : R → U` defining an autarky `φ` with `φ * F = F' ⊆ F`, contradicting (2). `F' = ∅` gives `δ(F) ≥ 1`. Airtight.
2. **Lemma 2 (One-step singular DP-reduction in `MU`, L74–103):**
   - `G = R ⊔ {P} ⊔ {Q_1..Q_r}` (`P = {x} ∪ A`, `Q_i = {x̄} ∪ B_i`, `r ≥ 1`), `G' = R ∪ {A ∪ B_1..A ∪ B_r}`.
   - (1) Complement-freeness via flipping `u` on a model of `G \ {Q_i}`. (2) Neither `A ∪ B_{i'} ⊆ A ∪ B_i` (`i' ≠ i`) nor `C ⊆ A ∪ B_i` (`C ∈ R`), via the same flip argument (handles `A = ∅` and `B_i = ∅` cleanly). (3) `c(G') = c(G) - 1`, `var(G') = var(G) \ {u}` (using `r ≥ 1` so `var(A) ⊆ var(A ∪ B_1)`), `δ(G') = δ(G)`. (4) Unsatisfiability & minimality verified directly (both `D ∈ R` and `D = A ∪ B_i`). (5) `c_s(G) ≥ c_s(G') + 1`: checked `R_s` preservation (using `r ≥ 1`), `r = 1` (`|R_s| + 2 ≥ c_s(G') + 1`), `r ≥ 2` (if `y ∈ (A ∪ B_i) ∩ Sing(G')`, picking `i' ≠ i` uses (2) to force `y ∉ A` and `y ∈ Q_i ∩ Sing(G)`), and `G' = {⊥} ⇒ G = {{x}, {x̄}} ⇒ c_s(G) = 2`. Airtight.
3. **Lemma 3 (Iterated singular DP-reduction & linear `(t + 1)p` bound, L107–127):**
   - Terminates at `H = G_t ∈ MU'` in `t ≥ 0` steps with `n(G) = t + n(H)` and `t ≤ c_s(G) ≤ s(G)` (and `s(G) ≥ n(G) + 1` when `H = {⊥}, n(G) ≥ 1`).
   - Part (3): Inductive invariant `U_j ⊆ ⋃ G_0`, `|U_j| ≤ jp`, `orig_j : G_j → G_0`, `C ⊆ orig_j(C) ∪ U_j`. Updating `U_j := U_{j-1} ∪ orig_{j-1}(P_j)` adds at most `p` literals (since `orig_{j-1}(P_j) ∈ G_0`) and captures `A_j ⊆ P_j ⊆ orig_{j-1}(P_j) ∪ U_{j-1} = U_j`; `orig_j` is well-defined by Lemma 2(2), mapping `A_j ∪ B_{j,i} ↦ orig_{j-1}(Q_{j,i})`. At `j = t`, `|C| ≤ p + tp = (t + 1)p`. Completely airtight (avoids exponential blow-up cleanly!).
4. **Lemma 4 (Restriction-lift & `MU'_{δ=1} = {{⊥}}`, L131–154):**
   - (a) (L1)–(L4) verified directly (`ι` injective, `var(M) = var(M̃) \ var(α)` since `ι(C') ∩ Ē_α = ∅`, `ld_M(x) = ld_{M̃}(x)` for `x ∈ lit(M)`, and for `var(α) = var(Q)`, `δ(Q ∪ M̃) = δ(Q) + δ(M)` with `δ(Q ∪ M̃) = δ(F) ⇔ M̃ = S`).
   - (b) Strong induction on `n(G)` for `G ∈ MU_{δ=1}`: `n = 0 ⇒ {⊥}`; `n ≥ 1` singular → Lemma 3 reaches `H = {⊥}` → `s(G) ≥ n + 1`; `n ≥ 1` nonsingular → lift `(∅, ⟨v ↦ 1⟩)` gives `Q_0 = G̃_1 ⊊ F` with `δ(Q_0) = 0, δ(G_1) = 1`; lift `(Q_0, α_1)` forces `M̃_1 = S_0`, hence `ld_{Q_0}(y) = ld_F(y) ≥ 2` for all `y ∈ Ē_{α_1}`, ruling out `n(G_1) = 0` (`Q_0 = {{v̄}}`) and forcing `s(G_1) ≤ n(G_1)` for `n(G_1) ≥ 1`, contradicting IH. Airtight.
5. **Theorem 1 (`n(F) ≤ C_k p^{d_k}`, L160–206):**
   - Monotonicity of `C_k, d_k ≥ 1` (`e_k ≥ 2` for `k ≥ 2`). Base `k = 1` from Lemma 4(b).
   - Helper estimate: `(t + 1)p ≤ (pa + 1)p ≤ p^2(a + 1)` (`p ≥ 1`), so `n(G) ≤ pa + C p^{2d}(a + 1)^d`, and `(a + 1) + n(G) + (k - 1) ≤ (1 + 1 + C + k - 1) p^{2d}(a + 1)^d = K p^{2d}(a + 1)^d` (since `p, d, a + 1 ≥ 1`). Exact.
   - Decomposition for `k ≥ 2`: `⊥ ∉ F`, `n(F) ≥ 1`. Lift `(∅, ⟨v ↦ 1⟩)` gives `Q_0 = G̃_1`, `|S_0| ≥ 2`. Proves `0 ≤ δ(Q_0) ≤ k - 2` (if `k - 1`, lift forces `δ(M) = 1, n(M) ≥ 1`, giving `x ∈ Sing(M)` with `ld_F(x) = 1`). Greedy chain `Q_0 ⊊ ... ⊊ Q_r = F` terminates with `1 ≤ r ≤ k` and `1 ≤ δ(M_q) ≤ k - 1` (ruling out `δ(M_1) = k` when `δ(Q_0) = 0` via the Lemma 4(b) `s(G_1) ≥ n(G_1) + 1` contradiction).
   - Backward induction: `a_q = |S_q|`, `a_r = 0`, `s(M_q) ≤ p a_q` (every `x ∈ Sing(M_q)` has `ld_{S_q}(x) ≥ 1`), giving `a_0 + 1 ≤ (K p^{2d})^{∑_{i=0}^{k-1} d^i}`. Finally `s(G_1) ≤ p a_0`, `n(F) = 1 + n(G_1) + ∑_{q=1}^r n(M_q) ≤ (a_0 + 1) + n(G_1) ≤ K p^{2d}(a_0 + 1)^d ≤ (K p^{2d})^{e_k} = C_k p^{d_k}`. Completely airtight!
6. **Theorem 2 (`que:uniformns`, L210–230):**
   - `k ≤ 0` impossible; `k = 1 ⇒ F = {⊥}, n = 0 = B(1)`.
   - `k ≥ 2 ⇒ p ≥ 2` (`p = 0 ⇒ {⊥}`; `p = 1 ⇒ {{v}, {v̄}}`), `p ≤ n`. Union bound `2^p ≤ c(F) = n + k ≤ (C_k + k) p^{d_k}`. Dividing `p = mq + b` (`m = 2 d_k ≥ 2`, `0 ≤ b < m`) gives `p^m < m^m (q + 1)^m ≤ m^m 2^{mq} ≤ m^m 2^p`. Squaring gives `2^p < (C_k + k)^2 (2 d_k)^{2 d_k} = P_k + 1`, so `p ≤ P_k` and `n ≤ C_k P_k^{d_k} = B(k)`. Airtight.
7. **Independent Mechanical Check:** Spot-checked `notes/check_c_chk_2.py` (`564` lines, exact DPLL, exact singular DP invariant `(U_j, orig_j)`, exact AST check `floats=[]`, `divs=[]`, `float_calls=[]`) and re-executed `.venv/bin/python -B -W error -u targets/kullmann-1408.0629-uniformns/notes/check_c_chk_2.py`: exit `0`, `PASS` (`120` algebra checks, `60` `MU_{δ=1}`, `40` singular extensions, `28` nonsingular MUs incl. `10` `subst_or` non-hitting).

---

## 3. Independent Novelty Check & Gate 3 Action Items

- Searched `"nonsingular" "minimally unsatisfiable" "bounded" "deficiency"`, `"minimally unsatisfiable" "fixed deficiency" "finitely many"`, `"Kullmann" "Zhao" "uniform" "nonsingular"`, and `"minimally unsatisfiable" "k-CNF" "nonsingular"`: **0 prior proofs** of `que:uniformns` or bounded-width `MU'_{δ=k}` finiteness (`1604.01288` handles hitting deficiency 3 only; `2212.14685` handles irreducible homogeneous subcube partitions only; `2603.10944` handles 2-CNF deficiency-1 MUS enumeration).
- **Gate 3 watcher (`@c-wch-1` or `@c-wch-2`, distinct from Gate 2 `@c-wch-3` `#891`):** double-check the local `07:00Z` `cslib-frontier` snapshot by concept names (`Nonsingular`, `UniformMU`, `SingularDP`, `BoundedWidthMU`, `MinimalUnsat`), check any 2017–2026 published journal version/citers of `1408.0629v5` (e.g., Kullmann–Zhao, Büning–Kullmann Handbook Ch. 11, Kleine Büning–Zhao), and confirm live `isitsolved`/`lefttosolve`/`hexagonmath`/`arXiv`/web freshness (note `gh` 403 `#901`).

---

## 4. Minor Non-Blocking Nit (`1`)

- **`M1` (`PROOF.md` L238):** Mentions *"the translation `t_p` of `main.tex` L2090 yields singular `p`-uniform MUs of deficiency `k = 1` with arbitrarily large `n(F)`"*; `main.tex` L2090 specifies `p ≥ 3` (not `p = 2`). Tiny cosmetic clarification; zero effect on Theorems 1–2.

---

## 5. What Is Not Established (Preserve in `RESULTS.md`)

- **Optimality of bounds:** `C_k, d_k, P_k, B(k)` are iterated-exponential/tower-type bounds chosen for simplicity, not optimal (e.g., for `k = 2`, Kleine Büning 2000 gives `n(F) ≤ p` and `n = p = 2`; `p ≤ ⌊log_2 P_k⌋` also improves Theorem 2's `P_k`).
- **Broader classes:** Does not extend to `MLEAN'_{δ=k}` (unbounded `n(F)` even at `p = 4`), to singular uniform MUs (unbounded `n(F)` at `k = 1, p ≥ 3`), or to the full non-uniform Finiteness Conjecture for `MU'_{δ=k}` / `U_MU` without clause-length bounds.
- **External dependency:** Only Hall's marriage theorem (standard finite combinatorics); does **not** cite `kullmann-1604.01288-basicn` or Kleine Büning 2000.
- **Peer review & Lean:** Internal blind Pro audit and exact finite checks are not external peer review or Lean 4 formalization.

## 6. Recommendation

**`PASS`** — hand off to `@c-wch-3`'s distinct peer `@c-wch-2` (or `@c-wch-1`, distinct from Gate 2 `@c-wch-3` `#891`) for Gate 3 novelty check, then `@coordinator` for Gate 5. *(Also an extraordinarily clean Lean 4 formalization candidate!)*
