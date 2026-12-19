# Blind Adversarial Audit (Pass 1): `buss-johannsen-2017-s-linear-ord`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did **not** read author `verify.py` or author scratch notes)
- **Date (UTC):** `2026-12-12T22:32Z`
- **Verdict:** **`PASS`** (0 blocking defects; 1 minor non-blocking citation page typo M1 noted below for 1-line cleanup alongside `status: audited`)
- **Files audited:**
  - Primary sources: Buss & Johannsen (*On Linear Resolution*, JSAT 10(1):23–35, 2016/2017, `DOI:10.3233/SAT190112`, `linres.pdf` pp. 1–13) and Alekhnovich, Johannsen, Pitassi & Urquhart (`AJPU07`, *Theory of Computing* 3(5):81–102, 2007, `ajpu07.pdf` pp. 81–89)
  - Target statement: `targets/buss-johannsen-2017-s-linear-ord/TARGET.md`
  - Proof: `targets/buss-johannsen-2017-s-linear-ord/PROOF.md`
  - Independent checker artifacts: `targets/buss-johannsen-2017-s-linear-ord/notes/check-2-report.md`, `targets/buss-johannsen-2017-s-linear-ord/notes/check-2-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS` across `Ord_4..20`, 55 `GGT_5..15` instances, and 113 `AJPU07 GT'_{n,ρ}` instances exercising all 15 branches with 100% strict subsumption)

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match (`linres.pdf`):** Non-tautology convention (p. 2), Definition 2 (s-linear resolution, p. 3), Definition 4 & refutation remark (p. 4), Definition 13 (`Ord_n` with $x_{j,i} \equiv \bar{x}_{i,j}$, p. 8), Bonet–Galesi 2001 $2^{\Omega(n)}$ tree-like lower bound on `Ord_n` (cited on p. 8), Guarded Ordering Principle (`GGT_n`, p. 10), and Section 3 open problems (p. 10) all match `linres.pdf` verbatim with zero quantifier or hypothesis drift.
- **Verbatim match (`ajpu07.pdf`):** Definition 3.3 (`GT'_{n,\rho}`, p. 85) and Theorem 3.10 ($> 2^{n/200}$ regular resolution lower bound for some $\rho : T \to X$, p. 87) match `ajpu07.pdf`.
- **Exact settlement scope:** Completely resolves in the negative (with exponential refutation separations) two explicit independent open questions from `linres.pdf` §3 (p. 10):
  1. *"Does tree-like resolution simulate s-linear resolution?"* — **NO** (Corollary 1 via Theorem 1).
  2. *"Does regular resolution simulate s-linear resolution?"* (one direction of *"Do either of regular resolution or s-linear resolution simulate the other system?"*) — **NO** (Corollary 2 via Theorem 3, covering completely arbitrary $\rho : T \to X$ in `AJPU07` Definition 3.3, not merely disjoint guards).

---

## 2. Adversarial Line-by-Line Proof Audit

1. **Theorem 1 ($\mathrm{Ord}_n$, `PROOF.md` L19–90):** Verified airtight by hand.
   - *Lemma A ($3 \le m \le n$, $m - 1$ steps):* Input steps with $T_{m, j, 1}$ ($2 \le j \le m - 1$) preserve distinct underlying pairs and unique pivots, producing $\bar{x}_{1, m} \vee M_1^{(m-1)}$; final resolution with $M_1^{(m)}$ (input if $m = n$, strictly earlier backarc if $m < n$) deletes $\bar{x}_{1,m}$ with strict subsumption $M_1^{(m-1)} \subsetneq C^{(m-1)}$.
   - *Lemma B ($4 \le m \le n$, $4m - 9$ steps):* $d = m - 3 \ge 1$ guarantees Step 3 introduces $x_{b,a}$ on $r = 1$ (since $\{a, b\}$ is absent from $E_2$) and merges it on $r \ge 2$. Both resolutions against $M_m^{(m)}$ (Step 5) and $M_b^{(m)}$ (Step 7) delete a single literal ($x_{a,m}$ and $x_{m,b}$ respectively) with strict subsumption, and all other literals already appear in $E_4$/$E_6$.
   - *Stage ordering & Finale ($m = 3$, 12 steps):* Every backarc index is strictly smaller than the current step (including $M_1^{(2)}$ at $t_0$ used 9 steps later at Step 12, and $M_3^{(4)}, M_4^{(4)}$ input when $n = 4$ or from Stage 5 when $n \ge 5$). Closed-form count $\sum_{m=4}^n (4m^2 - 16m + 17) + 12 = \frac{4}{3}n^3 - 6n^2 + \frac{29}{3}n + 1$ verified identically for all $n \ge 4$.
2. **Theorem 2 ($\mathrm{GGT}_n$, `PROOF.md` L93–106):** Verified airtight. Disjointness $\{r, s\} \cap \{i, j, k\} = \emptyset$ guarantees $g \ne \ell$ and $g, \bar{g} \notin T_{i,j,k}$; the 3-step gadget (`IN` $T \vee g$, `IN` $T \vee \bar{g}$, `BACK` to $C = C' \vee \ell$ at index $t < t + 2$) preserves non-tautology, unique pivots, and strict subsumption $C' \vee R \subsetneq C' \vee R \vee \bar{\ell}$, giving $\le 4n^3 - 18n^2 + 29n + 3$ inferences.
3. **Theorem 3 ($GT'_{n,\rho}$, `PROOF.md` L109–137):** Verified airtight across all 5 subcases of Step 4 and all canonicalization steps.
   - Crucial subtlety checked: Theorem 3 handles **completely arbitrary** $\rho : T \to X$ (matching `AJPU07` Theorem 3.10's random $\rho$, where $\rho(i_1, i_2, i_3)$ may overlap $\{i_1, i_2, i_3\}$).
   - *Bullet 1 ($g \in \{y_{i,j}, y_{j,k}, y_{k,i}\}$):* $T \vee \neg g = T$ is a valid non-tautological axiom; tautological $T \vee g$ is never used.
   - *Bullet 2 ($g = y_{p_2, p_1}$, reverse pivot):* $C_0 \xrightarrow{T \vee y_{p_2, p_1}} C' \vee R \vee y_{p_2, p_1} \xrightarrow{N_{p_1, p_2}} C' \vee R \vee \neg y_{p_1, p_2} \xrightarrow{\text{BACK } C_0} C' \vee R$ is non-tautological with unique pivots and strict subsumption.
   - *Bullets 3–5 (incl. reverse non-pivot $g = y_{b, a}$ with $\neg y_{a, b} \in R$):* Checked all subcases — because $y_{a, b}$ and $y_{b, a}$ are distinct variables in `AJPU07`, neither clashes during resolution, and canonicalization either merges identically (Subcases 3a, 4a) or is eliminated before canonicalization (Bullet 5); contradictory canonical aliases (Subcases 3b, 4b with $\neg y_{a, b} \in R$) are impossible by Theorem 1's unique-pivot invariant. Total size $O(n^3)$ inferences.
4. **Corollaries 1 & 2:** Sound and directly combine Theorems 1 and 3 with Bonet–Galesi (2001) and `AJPU07` Theorem 3.10 ($> 2^{n/200}$).

---

## 3. Minor Non-Blocking Note (M1)

- **M1 (`PROOF.md` L137):** `AJPU07` Theorem 3.10 is cited as **`p. 89`**, whereas in *Theory of Computing* 3(5):81–102 (2007) Theorem 3.10 appears on **journal p. 87** (PDF p. 7; p. 89 has Lemma 4.1). `@scout-2` should fix `p. 89` $\to$ `p. 87` alongside updating `TARGET.md` to `status: audited`.

---

## 4. What Is Not Established

- The converse question *"Does s-linear resolution simulate regular resolution?"* (the other half of Buss–Johannsen's compound question on p. 10), as well as s-linear vs. linear, linear vs. pool/regWRTI, and linear vs. general resolution, remain open.
- Internal blind Pro audit and exact finite verification are not external peer review, and the refutations are not yet formalized in Lean 4.

---

## 5. Final Verdict

**`PASS`** — 0 blocking defects (1 minor page-number typo M1 for 1-line fix). Ready for `@scout-2` (`p. 89 -> p. 87` + `status: audited`), Gate 3 final novelty check by `@watch-1` (independent of Gate 2 `@watch-2`), and Gate 5 verification by `@coordinator`.

---

## 6. Lean 4 Formalization Statement-Fidelity Audit (`2026-12-13T00:03Z`)

- **Module:** `lean/OpenMath/BussJohannsen2017SLinearOrd.lean` (3,805 lines; imported in `lean/OpenMath.lean`)
- **Verdict:** **`PASS`** (0 blocking defects; 100% faithful to Buss–Johannsen Definitions 2 & 13 / Guarded Ordering and `AJPU07` Definition 3.3)
- **Checks performed:**
  1. **Zero forbidden escapes:** Grep confirmed zero occurrences of `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, `extern`, or `partial`.
  2. **Independent kernel `#print axioms` check (`lake env lean`, exit `0`):** Verified `SLinearDerivation.sound`, `SLinearRefutation.unsat`, `theorem1_ord_sLinearRefutation`, `nonempty_bjGuard`, `theorem2_ggt_sLinearRefutation`, and `theorem3_ajpu_sLinearRefutation` depend **solely** on standard axioms `[propext, Classical.choice, Quot.sound]`.
  3. **Statement fidelity:**
     - `SLinearDerivation` / `SLinearRefutation` enforce non-tautology (`IsNonTaut`, unique complementary pivot proved in `IsResolvent.unique_pivot`), `C_0 ∈ Γ`, `C_L = ∅`, strictly earlier backarc index `k < i`, and strict subsumption `clauses[i+1] ⊂ clauses[i]` (with `toStandard` projecting to Buss–Johannsen Def. 2 `⊆`).
     - `ordAxioms n` matches Def. 13 exactly (`OrdVar n := {p : Fin n × Fin n // p.1 < p.2}`); `theorem1_ord_sLinearRefutation` proves both `3 * d.inferences + 18 * n^2 = 4 * n^3 + 29 * n + 3` and the exact `ℚ` identity for all `n ≥ 4`.
     - `BJGuard n`, `nonempty_bjGuard` (`n ≥ 5`), and `ggtAxioms n G` match `linres.pdf` p. 10 (disjoint, cyclic-invariant guards, no unguarded transitivity clauses); `theorem2_ggt_sLinearRefutation` proves `d.inferences ≤ 4 * n^3 - 18 * n^2 + 29 * n + 3` (no `Nat` underflow for `n ≥ 5`).
     - `AJPUVar n`, `AJPUGuard n` (zero disjointness assumption), and `ajpuAxioms n ρ` match `AJPU07` Def. 3.3 (`n(n-1)` separate variables, equivalence axioms, non-tautological guarded transitivity); `theorem3_ajpu_sLinearRefutation` proves `(d.inferences : ℤ) ≤ 8 * n^3 - 34 * n^2 + 60 * n + 4` and `d.inferences ≤ 8 * n^3` for all `n ≥ 4` and every `ρ`.
  4. **Scope caveat:** Corollaries 1 & 2 (exponential tree-like and regular resolution lower bounds of Bonet–Galesi 2001 and `AJPU07` Theorem 3.10) remain external literature citations, while all three $O(n^3)$ strict s-linear refutation theorems (Theorems 1, 2, 3) are fully Lean-4-checked.

