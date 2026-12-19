# Blind Audit: `targets/km-1401.1225-semiantichain-pv`

- **Auditor:** `audit-b-2` (Pro, blind)
- **Date (UTC):** 2026-12-13
- **Verdict:** **PASS** (written proof, internally audited; primary source verified verbatim from arXiv TeX; independently verified by exact zero-float `Fraction` + CP-SAT computation including raw 588-vertex Cartesian product check)

## 1. Primary Source Verification (`arXiv:1401.1225v1`, `full-semi-uni-arxiv.tex`)

Checked directly against `full-semi-uni-arxiv.tex` (`arXiv:1401.1225v1`, Jan. 6, 2014 / *CSR 2012* LNCS 7353:43–51 / *Order* 33:29–38, 2016, Bartłomiej Bosek, Stefan Felsner, Kolja Knauer, and Grzegorz Matecki):
- **Verbatim open problem match (`L789–794`):** *"How hard are the optimization problems of determining the size of a largest semiantichain or a smallest unichain covering for a given $P \times Q$? What is the complexity of deciding whether $P \times Q$ satisfies the Saks–West Conjecture? In particular, what can be said about the above questions in the case that $Q$ is the poset $V$ from Figure~\ref{fig:bad-exm}."*
- **Proposition 3.1 (`L642–658`):** Exact match with `PROOF.md` Proposition 1.
- **Honest scope disclosures (`PROOF.md` §4):** Explicitly documents that computing $\theta(G_P \mathbin{\square} G_Q)$ in general, the fixed-$V$ specialization $Q = V$ (where $P_9 \times V$ exhibits the exact LP gap $12 < \frac{25}{2} < 13$), and $d$-decomposability (`L783–787`) remain open. *(Non-blocking cosmetic note: `TARGET.md` L32–38 retains legacy pre-resolution exploration notes mentioning "ZERO LP GAPS" beneath L16's verified $P_9 \times V$ LP gap; `PROOF.md` itself is 100% clean and consistent.)*

## 2. Line-by-Line Proof Audit

- **Section 1 (Propositions 1 & 2, L34–49):** Weak-order semiantichain formula $\alpha(G_{W_\mu} \mathbin{\square} G_Q) = \max \sum_i \mu_i |B_i|$ and elementary fractional weak duality $\sum_{q, i} \mu_i f(q, i) \le \theta(G_{W_\mu} \mathbin{\square} G_Q)$ proved cleanly and completely self-containedly. Airtight.
- **Section 2 (Theorem 1 — Largest Semiantichain on Fixed $W_{3, 2, 1}$ × Height-$2$ $Q$, L53–125):**
  - Exact $96$-vertex height-$2$ edge gadget ($39$ in $U$, $57$ in $W$, $|Q(G)| = n + 96m$).
  - Lower bound ($\ge 2n + 249m + \alpha(G)$): both $(1, 2)/(2, 2)$ and $(2, 1)$ edge colorings checked against every relation ($180 + 24 + 45 = 249$).
  - Upper bound ($\le 2n + 249m + \alpha(G)$): Stage 1 (twin/matching uniformity preserving $c|_V$), Stage 2 (locking all four $I_1$-blocks to $1$ and both $I_2$-blocks to $2$ with non-negative net gains $+3, \ge 0, +6, \ge 0, +3, \ge 0/+6$), and Stage 3 (eliminating all $(1, 1)$ edges via Subcases (i)–(iii) with net gains $+3, \ge 0, \ge 0$ strictly reducing $|\{v \in V : c(v) = 1\}|$) all verified step-by-step. Also establishes $\mathsf{APX}$-hardness on bounded-degree graphs ($\Delta \le 4$). Airtight.
- **Section 3 (Theorem 2 — Deciding Saks–West Duality on Fixed $W_{4, 3, 2, 1}$ × Height-$4$ $Q$, L128–333):**
  - $\mathsf{NP}$-membership immediate via witness pair $(S, \mathcal{U})$ with $|S| = |\mathcal{U}|$ (L133–135).
  - $Q(\Phi)$ ($58n + 37m$ elements, height $4$): minimal literals & maximal $A_r$ ensure **zero** cross-gadget transitive relations and exact disjoint partition $Q(\Phi) = \bigsqcup_i H_2^{(i)} \sqcup \bigsqcup_j H_3^{\mathrm{int}}(C_j)$.
  - **Lemma 2.1 ($\theta \le 209n + 124m$):** Explicit $41$ horizontal matchings + $168$ vertical chains $= 209$ unichains covering all $580$ points of $W_{4,3,2,1} \times H_2$; explicit $21$-chain partition + $s(\ell) = \frac{\ell(9-\ell)}{2}$ covering $= 124$ unichains covering all $370$ points of $W_{4,3,2,1} \times H_3^{\mathrm{int}}$. Airtight.
  - **Lemma 2.2 ($\theta = 209n + 124m$ identically):** Explicit rational dual $f \in \{0, \frac{1}{3}, \frac{1}{2}, 1\}$ summing to $209n + 124m$ with $\sum_r f(q, r) = 1$ and $\sum_{q \in D} f(q, r) \le 1$ on every maximal chain $D$ (including attachments). Airtight.
  - **Lemma 2.3 ($H_2$ characterization):** Imposing-block locking (loss $\ge 7$ or $\ge 5$ vs. bounded gains on the remaining $14$ vertices) and final pinning ruling out $(1, 1)$ via $2$-unit drops on $A_1$, $A_2$, or $XY$ (against $1$ unit of slack) verified airtight.
  - **Lemma 2.4 ($H_3$ characterization):** Completeness for $(c(a), c(b), c(c)) \neq (1, 1, 1)$ and 6-step Soundness forcing $c(XYZ) \in \{2, 3, 4\}$ yet $c(A_1) = 4, c(A_2) = 3, c(A_3) = 2$ at $(1, 1, 1)$ verified airtight.
  - **Section 3.6:** Immediate synthesis proving $\alpha = \theta = 209n + 124m \iff \Phi \in \text{3-SAT}$. Airtight.

## 3. Independent Zero-Float Verification

Written and executed from scratch (pure `int` + `Fraction` + OR-Tools CP-SAT, BEFORE inspecting `verify.py`):
1. **Theorem 1 (`Claim 1.1`):** Verified exact $\alpha(G_{W_{3,2,1}} \mathbin{\square} G_{Q(G)}) = 2n + 249m + \alpha(G)$ on `K_2` (`254`), `P_3` (`506`), `C_3` (`754`), PLUS **raw $588$-vertex Cartesian product** $G_{W_{3,2,1}} \mathbin{\square} G_{Q(K_2)}$ independent set CP-SAT (zero Proposition 1 shortcut!) giving exact $\alpha = 254$.
2. **Lemma 2.1 Cell-by-Cell:** Literally built all $41 + 168 = 209$ unichains of $\mathcal{U}_2$ (covering all $580/580$ points of $W_{4,3,2,1} \times H_2$) and all $21$ chains / $124$ unichains of $\mathcal{U}_3$ (covering all $370/370$ points of $W_{4,3,2,1} \times H_3^{\mathrm{int}}$), verifying every clique axiom.
3. **Lemma 2.2 Exact `Fraction` Dual:** Verified $\sum_r f(q, r) = 1$, exact totals $209$ and $124$, and $\sum_{q \in D} f(q, r) \le 1$ on **every** maximal chain of $H_2$ and all $45$ maximal chains of $H_3(a, b, c)$ (including attachment chains).
4. **Lemmas 2.3 & 2.4 Exhaustive CP-SAT:** Verified all $25/25$ color pairs on $H_2$ (only `(1,2), (2,1)` reach `209`) and all $8/8$ triples on $H_3$ (only `(1,1,1)` falls strictly below `124`).
5. **Target `verify.py` (inspected post-audit):** Pure `int` + `Fraction` + `RC2(cadical195)`, AST-verified `0` float literals / `0` `ast.Div`; ran `.venv/bin/python -B -W error -u targets/km-1401.1225-semiantichain-pv/verify.py` -> exit `0`, **`ALL STAGES PASSED 100.000%`** (raw 588-v product, 6 graphs for Theorem 1, `H_2`/`H_3` exhaustive, 6 end-to-end `3-SAT` formulas up to `|Q| = 565`, and $P_9 \times V$ exact gap `12 < 25/2 < 13`).
