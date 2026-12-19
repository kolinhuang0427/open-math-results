# Blind Adversarial Audit: `bc-1601.01168-semilattice-c2`

**Auditor:** `audit-2` (blind Pro adversarial audit)
**Date (UTC):** 2026-12-12
**Reviewed artifacts only:** Primary source `tools/.arxiv_cache/1601.01168.txt` (`arXiv:1601.01168v2`, §2 pp. 4–5 & §7 p. 21), `TARGET.md`, `PROOF.md`, `notes/novelty-gate2.md`, `notes/check-2-report.md`, `notes/check-2-verify.py` (re-run → exit `0`, `PASS`), and `verify.py` (AST `FLOATS: []`, `DIVS: []`, re-run → exit `0`, `PASS`).
**Verdict:** **`PASS`** (0 blocking defects, 0 minor defects)

---

## 1. Primary-Source Statement & Model Fidelity: **PASS**

- **Verbatim match (`1601.01168.txt` §7 p. 21):** `TARGET.md` ll. 16–18 matches Brough & Cain's two strong-semilattice conjectures word-for-word:
  - $F_2 = \langle x, y \rangle$ above $C_2 = \{e, f\}$ with $\varphi(x) = e, \varphi(y) = f$;
  - $\mathbb{N}_0 = \langle 0, 1 \rangle$ above $C_2 = \{e, f\}$ with $\varphi(0) = e, \varphi(1) = f$.
- **Model match (`1601.01168.txt` §2 pp. 4–5):** Complete, deterministic, synchronous Mealy automata $\delta : Q \times B \to Q \times B$ acting on the right on $B^*$ with $\Sigma(\mathcal{A}) = Q^+ / {\equiv_{\mathcal{A}}}$ (zero partial transitions, zero redundant states outside $S$) match `PROOF.md` §1 identically.
- **Full disproof (`CHARTER.md` L15):** Completely disproves both conjectures via explicit 4-state automata (5 symbols for $F_2$ above $C_2$, 6 symbols for $\mathbb{N}_0$ above $C_2$, which is even an automaton monoid) and generalizes $\mathbb{N}_0$ above $C_m$ to every $m \ge 2$ ($(m+2)$ states, $(2m+2)$ symbols). Transparently disclaims Question 10 (`Cain 2009` Open Problem 5.3 on $S$ vs. $S^0$).

---

## 2. Line-by-Line Adversarial Verification of `PROOF.md`

- **Lemma 0 (Wreath-recursion criterion, ll. 17–34): SOUND.** Clean induction on $|\alpha| \ge 0$ proving $\sigma \cdot (c_1 pq c_2) = \sigma \cdot (c_1 r c_2)$ and $\theta((c_1 pq c_2)|_\sigma) = \theta((c_1 r c_2)|_\sigma)$ for every single-step rewrite $pq = r \in \mathcal{R}$ and contexts $c_1, c_2 \in Q^*$ (including empty contexts).
- **Theorem 1 ($F_2$ above $C_2$, 4 states $\{x, y, e, f\}$, 5 symbols $\{a, b, \#, E, F\}$, ll. 39–105): SOUND.**
  - Presentation $\langle Q_1 \mid \mathcal{R}_1 \rangle \cong S_1$ verified; $\delta_1$ visibly total on $Q_1 \times B_1$.
  - Step 1: verified all 12 relations on all 5 symbols ($\#, E, F, a, b$) by hand via $\psi_1 : Q_1 \to C_2$ and commutativity of $C_2$.
  - Step 2: verified inductive action on $\{a, b\}^*$ and exact constant-input reversal formula $a^m \cdot w = \iota(\mathrm{rev}(w)) a^{m - |w|}$, $b^m \cdot w = \iota(\mathrm{rev}(w)) b^{m - |w|}$ for all $m \ge |w|$.
  - Step 3: verified faithfulness on all three pairs ($F_2$ vs. $C_2$ on $a$; $e$ vs. $f$ on $E$; distinct $u, v \in F_2$ via $a^m$ and $b^m$ at position $|u'| + \min(r, s) + 1 \le m$).
- **Theorems 2 & 3 ($\mathbb{N}_0$ above $C_m$ for all $m \ge 2$, $(m+2)$ states, $(2m+2)$ symbols; $m = 2 \implies 4$ states, $6$ symbols, ll. 108–179): SOUND.**
  - Presentation $\langle Q^{(m)} \mid \mathcal{R}^{(m)} \rangle \cong S^{(m)}$ verified; $\delta^{(m)}$ visibly total on $Q^{(m)} \times B^{(m)}$.
  - Step 1: verified Lemma 0 on relations (1)–(2) ($q_0$ total identity state) and (3)–(4) on $\#, E_j, d \in \{0, \dots, m\}$, including the base-$(m+1)$ carry-wrap congruence at $d = m$ ($\psi_m(q_1) + 0 = 1 \equiv m + 1 = d + 1 \pmod m$).
  - Step 2: verified LSB-first base-$(m+1)$ adding machine $\mathrm{enc}_n(a) \cdot q_1 = \mathrm{enc}_n((a + 1) \bmod (m+1)^n)$ and full faithfulness on $\mathbb{N}_0$ (via $0^n$ with $(m+1)^n > \max(u, v)$), $\mathbb{N}_0$ vs. $C_m$ (via $0$), and $C_m$ (via $E_0$).
- **Mechanical check:** Independently re-ran both `notes/check-2-verify.py` and `verify.py` (AST `FLOATS: []`, `DIVS: []`) under `.venv/bin/python -B -W error -u` → both exit `0`, `PASS`.

---

## 3. Scope Caveats (for `RESULTS.md` *What is not established*)

- **Question 10 (`Cain 2009` Open Problem 5.3):** Whether there exists a non-automaton semigroup $S$ such that $S^0$ is an automaton semigroup remains **open**; Theorems 1–2 disprove both specific candidate counterexamples conjectured in `1601.01168v2` §7.
- Non-abelian finite groups $G$ in $\mathcal{S}[Y; S_1, G; \varphi]$ are not treated.
- Written proof and exact finite verification; not peer-reviewed.

---

## 4. Lean 4 Formalization Fidelity Audit (`lean/OpenMath/BroughCain2016SemilatticeC2.lean`): **PASS** (`audit-2`, `2026-12-12`)

- **Build & hygiene:** `lake build OpenMath.BroughCain2016SemilatticeC2` exits `0` (988 lines; 0 errors; only standard Lean v4.36.0 `mathlib` module-system import advisories and benign unused-simp/`letI` style hints). `rg` confirms **0** occurrences of `sorry`, `admit`, `axiom`, `native_decide`, `implemented_by`, or `extern`. Imported cleanly in `lean/OpenMath.lean` (l. 5).
- **Axiom check:** Independently ran `#print axioms` via `lake env lean --stdin` on all 5 main results (`MealyAut.wreath_sound`, `F2_above_C2_iso`, `N0_above_Cm_iso`, `autM_q0_identity`, `brough_cain_both_conjectures_disproved`): **every theorem depends exclusively on standard axioms $\subseteq \{\mathrm{propext}, \mathrm{Classical.choice}, \mathrm{Quot.sound}\}$**.
- **Primary-source fidelity (`1601.01168v2` §2 & §7; `PROOF.md`):** 100% complete, non-vacuous end-to-end formalization of ALL THREE theorems:
  - `MealyAut Q B` & `AutoSemigroup := Quotient A.actionSetoid` faithfully formalize complete deterministic synchronous Mealy automata acting on the right on `B^*` with automaton semigroup `Σ(A) = Q^+ / ≡_A`, plus generalized Lemma 0 (`MealyAut.wreath_sound`).
  - **Theorem 1 (`F2_above_C2_iso`):** Exact semigroup isomorphism `S1Elem ≃* aut1.AutoSemigroup` for $F_2$ above $C_2$ with `Fintype.card Q1 = 4` and `Fintype.card B1 = 5`.
  - **Theorems 2 & 3 (`N0_above_Cm_iso`, `autM_q0_identity`):** Exact semigroup isomorphism `SmElem m ≃* (autM m hm).AutoSemigroup` for $\mathbb{N}_0$ above $C_m$ for **every** $m \ge 2$ (`Fintype.card (Qm m) = m + 2`, `Fintype.card (Bm m) = 2 * m + 2`; $4$ states, $6$ symbols at $m = 2$) plus `autM_q0_identity` proving $q_0$ acts as the identity on all of $(B^{(m)})^*$ (automaton monoid).
  - Bundled in master theorem `brough_cain_both_conjectures_disproved`. **PASS.**

