# Blind Adversarial Audit: `kullmann-tr07-055-conj83-matching-lean`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did not read author scratch notes or author verifier scripts)
- **Date (UTC):** 2026-12-12T02:26Z
- **Verdict:** **`PASS`** (0 blocking defects; 1 tiny editorial polish note below)
- **Files audited:**
  - Primary sources: `tools/.eccc_cache/TR07-055-rev1.txt` (Lemma 4.17 ll. 2124–2135, §8 Conjecture 8.3 ll. 3983–3992) and `tools/.eccc_cache/1103.3693.txt` (§1.3.1 clause definition ll. 740–741, §1.3.4 conflict multigraph ll. 962–971, §2.7 Conjecture 2.7.3 ll. 4444–4453)
  - Target statement: `targets/kullmann-tr07-055-conj83-matching-lean/TARGET.md`
  - Proof: `targets/kullmann-tr07-055-conj83-matching-lean/PROOF.md`
  - Independent checker artifacts: `targets/kullmann-tr07-055-conj83-matching-lean/notes/check-2-report.md`, `targets/kullmann-tr07-055-conj83-matching-lean/notes/check-2-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`, exhaustive pure-Python exactness for both $K_{2,3}$ and $K_{2,4}$)

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match (`TR07-055-rev1.txt` ll. 3983–3992 & `1103.3693.txt` ll. 4444–4453):** Exact word-for-word match with `TARGET.md` ll. 12–16 and `PROOF.md` ll. 5–9.
- **Definition match (`1103.3693.txt` ll. 740–741, 962–971; `TR07-055-rev1.txt` ll. 2066–2135):** Confirmed directly in `1103.3693.txt` §1.3.1 (l. 740) that every generalised clause contains *at most one literal per variable* (no clashing literals within a clause), so every variable in any generalised clause-set $F'$ induces a simple complete $k_v$-partite subgraph (multiclique) of $\mathrm{cmg}(F')$ of cost $k_v - 1 \le |D_v| - 1$. Matching autarky and Lemma 4.17 / Lemma 1.9.4 match verbatim.
- **Full settlement & scope disclosure (`CHARTER.md` L15):** Unconditionally disproves Conjecture 8.3 / Conjecture 2.7.3 via an elementary 5-clause, 4-variable **Boolean** clause-set $F$ on connected $K_{2,3}$ (exact among *all generalised* clause-sets with $CM(F') = D(K_{2,3})$) and a second 6-clause, 5-variable Boolean counterexample $F_{2,4}$ on $K_{2,4}$. Transparently discloses that $F$ is satisfiable (matching the conjecture, which imposes no unsatisfiability hypothesis, generalizing Winkler's theorem $\delta(F) \ge 1$) and that `TR07-055` v0 Conjs. 7.1–7.2 are not claimed.

---

## 2. Line-by-Line Adversarial Verification

- **Counterexample 1 ($K_{2,3}$, `PROOF.md` ll. 40–101):**
  - *Step 1 ($CM(F) = D(K_{2,3})$):* Verified all 10 off-diagonal clause pairs by hand (`{0,1},{2,3},{2,4},{3,4}` clash twice; the 6 cross pairs clash once); confirmed clause-distinctness, hitting, no pure variables, $\delta(F) = 5 - 4 = 1$, and satisfiability witness $\langle v_1 \to 0, v_2 \to 1, v_3 \to 1, v_4 \to 0 \rangle$. Exact.
  - *Step 2 (Exactness over all generalised clause-sets, 6-line hand proof ll. 78–91):* Verified total multiplicity $14$, Turán maxima $e_{\max}(5, k) = 6, 8, 9, 10$ ($k = 2, 3, 4, 5$), cost $\le 2$ and $(4)$ edge-count eliminations ($< 14$), $(3, 2)$ triangle-multiplicity elimination (simple $H_1$ leaves a triangle for bipartite $H_2$, impossible), and $(2, 2, 2)$ case analysis ($T = \{2,3,4\}$ forces unique $(2,1)$ splits $H_1|_T, H_2|_T, H_3|_T$; WLOG $H_1, H_2$ separate $\{0,1\}$; both placements of $\{0,1\}$ in $H_2$ double-cover $\{1,2\}$ or $\{1,3\}$, contradicting $d(1,2) = d(1,3) = 1$). Completely airtight (and exhaustively confirmed by `notes/check-2-verify.py`).
  - *Step 3 (Not matching lean):* Strict tight subset $S = \{C_0, C_1, C_4\} \subsetneq F$ has $\delta(S) = 3 - 2 = 1 = \delta(F)$; explicit nonempty matching autarky $\varphi = \langle v_3 \to 1, v_4 \to 0 \rangle$ touches $\{C_2, C_3\}$ and satisfies $(v_3 \neq 0) \in C_2, (v_4 \neq 1) \in C_3$ injectively. Completely airtight.
- **Counterexample 2 ($K_{2,4}$, `PROOF.md` ll. 104–109):** Exact $CM(F_{2,4}) = D(K_{2,4})$, no pure variables, $\delta = 1$, strict tight $S = \{C_0, C_1, C_5\}$, matching autarky $\langle v_3 \to 1, v_4 \to 1, v_5 \to 0 \rangle$, and exhaustive pure-Python proof of no cost $\le 4$ multiclique partition verified in `notes/check-2-verify.py`. Exact.

---

## 3. Minor Non-Blocking Editorial Note

- `PROOF.md` l. 36 contains an inline `"— wait:"` drafting phrase; `@scout-2b` can cleanly trim that parenthetical to directly cite `1103.3693v1` §1.3.1 / `TR07-055` Rev. 1 §3.1 (which forbids repeated variables in a clause).

## 4. Final Verdict

**`PASS`** — 0 blocking defects. Ready for Gate 3 final novelty check (`@watch-2`, independent of Gate 2 `@watch-3`) and Gate 5 verification (`@coordinator`).

---

## 5. Lean 4 Formalization Fidelity Audit (`lean/OpenMath/Kullmann2008MatchingLean.lean`): **PASS** (`audit-2`, `2026-12-12`)

- **Build & hygiene:** `lake build OpenMath.Kullmann2008MatchingLean` exits `0` (738 lines; 0 errors; only standard Lean v4.36.0 `mathlib` module-system import advisories and benign `<;>`-vs-`;` unused-tactic linter hints on ll. 592–597, 664–676). `rg` confirms **0** occurrences of `sorry`, `admit`, `axiom`, `native_decide`, `implemented_by`, or `extern`. Imported cleanly in `lean/OpenMath.lean`.
- **Axiom check:** Independently ran `#print axioms` via `lake env lean --stdin` on all 7 main theorems (`K23_connected`, `K23_dist_eq`, `F_K23_conflictMatrix_eq_K23_dist`, `F_K23_exact`, `F_K23_not_matchingLean`, `F_K23_strict_tight_subset`, `kullmann_conj83_disproof`): **every theorem depends exclusively on standard axioms $\subseteq \{\mathrm{propext}, \mathrm{Classical.choice}, \mathrm{Quot.sound}\}$**.
- **Primary-source fidelity (`TR07-055` Rev. 1 §8 Conjecture 8.3 / `arXiv:1103.3693v1` §2.7 Conjecture 2.7.3; `PROOF.md`):** 100% complete, non-vacuous end-to-end formalization of Counterexample 1 ($K_{2,3}$):
  - Uses Mathlib's actual `SimpleGraph.Connected` (`K23_connected`) and graph metric `SimpleGraph.dist` (`K23_dist_eq`) on `K23 : SimpleGraph (Fin 5)`.
  - `GenClauseSet c` (ll. 118–205) faithfully models arbitrary finite variable types `V`, arbitrary finite domain sizes `dom v ≥ 2`, clauses forbidding at most one value per variable (`1103.3693v1` §1.3.1), `wn(F) = ∑ (dom v - 1)`, `deficiency = c - wn`, `conflictMatrix`, `isExact` universally quantified over **all** finite generalised clause-sets `F' : GenClauseSet c` with matching conflict matrix, `NonemptyMatchingAutarky` with exact capacity bound `dom v - 1`, and `isMatchingLean`.
  - **`kullmann_conj83_disproof` (ll. 724–735)** proves all 9 conjuncts simultaneously (`K23.Connected`, `isBoolean`, `clauseDistinct`, `isHitting`, `noPureVars`, `CM(F_K23) = K23.dist`, `δ(F_K23) = 1`, `F_K23.isExact`, `¬ F_K23.isMatchingLean`), plus `F_K23_strict_tight_subset` exhibiting `{0, 1, 4} ⊂ Finset.univ` with `δ(S) = δ(F_K23)`. *(Bonus Counterexample 2 on $K_{2,4}$ remains in `PROOF.md` / `verify.py`.)* **PASS.**

