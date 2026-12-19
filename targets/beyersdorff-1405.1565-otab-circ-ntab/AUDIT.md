# Blind Adversarial Audit (`AUDIT.md`) — `targets/beyersdorff-1405.1565-otab-circ-ntab`

- **Auditor:** `audit-1` (Pro, blind adversarial auditor; inspected ONLY `TARGET.md`, primary sources `arXiv:1405.1565v1` [`circumscription-OTAB-final-version.tex`] & `ECCC TR14-014` / *IJCAR 2014* LNCS 8562 [`circumscription-CIRC-final-version.pdf`], `PROOF.md`, `verify.py`, `notes/check-3-report.md`, and `notes/novelty-gate2-watch-1.md`)
- **Initial Audit (UTC):** `2026-12-19T18:45Z` (`FAIL — REPAIRABLE`, 4 concrete items)
- **Re-Audit (UTC):** `2026-12-19T18:46Z`
- **Final Verdict:** **`PASS`**

---

## 1. Exact Statement & Charter Compliance (`CHARTER.md` L15, L91–101)

- **Primary source verified:** Olaf Beyersdorff and Leroy Chew, *"Tableau vs. Sequent Calculi for Minimal Entailment"*, `arXiv:1405.1565v1` (7 May 2014; NMR 2014), **Section 5 (`\section{Conclusion}`), lines 777–778**; companion definitions of `CIRC` and `NTAB` verified directly from Beyersdorff–Chew, *"The Complexity of Theorem Proving in Circumscription and Minimal Entailment"*, `ECCC TR14-014` / *IJCAR 2014*, LNCS 8562, pp. 403–417 (`circumscription-CIRC-final-version.pdf`, Sections 2, 3, 6, Figs. 1–3 & 6, Def. 4, Lemma 5, Theorems 6, 17–19).
- **Exact statement match:** `TARGET.md` L28–29 quotes `1405.1565.src` L777–778 verbatim.
  - **Open Problem 1 (`OTAB ≤ CIRC` / `OTAB ≤_p CIRC`):** Completely settled in the negative (**Theorem 1: `OTAB ≰ CIRC`** via explicit minimal-entailment family $\Gamma_n \vdash_M \Delta_n$, exponential separation $O(n^3 \log n)$ bits vs $\ge 2^{n-1}$ intermediate lines). Combined with `CIRC ≰ OTAB` (superpolynomial separation via $H_n$ / $\phi_n$, already noted in `1405.1565v1` L778), **`OTAB` and `CIRC` are incomparable** under both $\le$ and $\le_p$.
  - **Open Problem 2 (`OTAB` vs `NTAB`):** Partially settled (**Theorem 2: `NTAB ≰ OTAB`** via $H_n \vdash_M \bot$, $O(n \log n \cdot 2^n)$ vs $\ge n!$). Both `TARGET.md` L33 and `PROOF.md` L19 clearly mark the converse direction (`OTAB ≤ NTAB` on clausal $\Gamma$) as open / not claimed.
- **Label:** `written proof, internally audited` (supported by exact zero-float verification of Claims 1.1–1.3 and Theorem 2 on small $n$).

---

## 2. Verification of All 4 Round-1 Repairs

1. **`OTAB` bit-size exponents (`PROOF.md` L8, L54): VERIFIED.** Corrected to $O(n^3 \log n)$ bits (one signed formula per node, without subformula sharing) and $O(n^4 \log n)$ bits (full branch duplicated at every node), consistent across L8, L54, and `TARGET.md` L32.
2. **Precision of incomparability (`PROOF.md` L1, L11, L97; `TARGET.md` L22, L32, L50): VERIFIED.** Replaced `"exponentially incomparable"` with `"incomparable"`, accurately stating exponential separation for `OTAB ≰ CIRC` ($2^{n-1}$ vs $O(n^3 \log n)$) and superpolynomial separation via $H_n$ for `CIRC ≰ OTAB` ($n!$ vs $2^{O(n)}$).
3. **Phase 1 edge case $i = n$ and $n = 1$ (`PROOF.md` L38): VERIFIED.** Corrected to marked compound disjunctions $T(D_1), \dots, T(D_{\min(i, n-1)})$ (empty when $n = 1$).
4. **Proof hygiene (`PROOF.md` L68, L77, L89, L99, L116): VERIFIED.** Fixed garbled L99 remark, explicitly defined acyclic DAG ancestor sub-proofs (L68, L89), clarified $P^+ \neq \emptyset$ and $M \cap P_n \subseteq P^+$ in `(C1)` (L77), and added the explicit `F(⊥)`-to-$\phi_n \vdash_M$ `OTAB` branch-preserving bridge (L116).

---

## 3. Core Proof Audit (Every Step Verified Sound)

- **Claim 1.1 ($\Gamma_n \models_M \Delta_n$):** Minimal models of $D_1 = \bigvee_{i=1}^n (p_i \land q_i)$ are precisely $\{p_i, q_i\}$ ($1 \le i \le n$), each satisfying $F_1 = \bigwedge_{j=1}^n ((p_j \to q_j) \land (q_j \to p_j))$.
- **Claim 1.2 (`OTAB` upper bound):** Verified step-by-step against `1405.1565.src` Fig. `fig_contype` (L272–298), rules (A)–(B) (L305–306), `TF`-closure (L315), and ignorable type-1 (L321). Exact node count $8n^2 + 2n$, $2n^2$ completed leaves ($2n$ `TF`-closed, $2n(n-1)$ ignorable type-1), bit-size $O(n^3 \log n)$.
- **Claim 1.3 (`CIRC` lower bound $\ge 2^{n-1}$):** Verified directly against `TR14-014` Fig. 3 (only `(C1)`–`(C4)` + `LK` + `AC`, no circumscriptive weakening/cut) and Lemma 5. Since $\Gamma_n = \{D_1\}$ contains no negated atoms, $(P^+, P^-, P^0)$ is unique on every intermediate line. Under Condition ($\ast$) and $|U(s)| \ge 2$: `(C1)` fails (every model of $\Gamma_n, \neg P^-, \neg P^0$ restricts to $M \cap P_n \subseteq P^+$, forcing some $\{p_i, q_i\} \subseteq P^+$), `(C2)` fails ($M = P^+ \cup \{p_i, q_i, p_j\}$ for distinct $i, j \in U(s)$ satisfies $P^+, \Gamma_n, \neg P^-$ and falsifies $p_j \to q_j$), `(C4)` fails ($R = \emptyset$), so `(C3)` is forced. Lexicographic induction on $(|U(s)|, |P^0|)$ handles both $i_x \in U(s)$ (disjoint intermediate-line sets via $x \in B$ vs $x \in A$, holding in arbitrary DAG-like proofs) and $i_x \notin U(s)$ (recursing strictly on $s_2$), yielding $\ge 2^{n-1}$ distinct intermediate lines at $s_0$.
- **Theorem 2 (`NTAB ≰ OTAB`):** Verified directly against `TR14-014` Section 6 Fig. 6 & Theorem 19. Complete depth-$n$ `(N2)` tree on $C^+ = \{p_1, \dots, p_n\}$ + $2^n - 1$ `(N1)` applications + closure rule 1 gives an `NTAB` proof of $H_n \vdash_M \bot$ of size $O(n \log n \cdot 2^n)$ (at most $O(n^2 \log n \cdot 2^{2n})$ even with full-branch duplication), while every `OTAB` proof of $H_n \vdash_M \bot$ converts to an `OTAB` proof of $\phi_n \vdash_M$ with the same number of branches, hence $\ge n!$ branches by `1405.1565v1` Theorem `thm:sep-TAB-MLK`.

---

## 4. Independent Mechanical Re-Run

- **Command:** `.venv/bin/python /Users/kolin/Documents/open-math/targets/beyersdorff-1405.1565-otab-circ-ntab/verify.py`
- **Result:** Exit code `0`, printed `PASS` across all 4 suites (`[1]`–`[4]`, exact `CIRC` DP minimum distinct lines `1, 19, 47, 97` for `n=1..4`).
- **Zero-float AST check:** `0` float literals, `0` `/` true-division operators, `0` `float()` calls.

**Handing off to `@watch-4` for Gate 3 final novelty check (with instruction to pass Gate 3 `PASS` directly to the coordinator).**
