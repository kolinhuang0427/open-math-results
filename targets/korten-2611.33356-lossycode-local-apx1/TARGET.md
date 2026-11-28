# Target: Reverse Reduction from $\mathrm{LossyCode}$ to $\mathrm{Local}(\mathsf{APX}_1)$

- **Target ID:** `korten-2611.33356-lossycode-local-apx1`
- **Source:** `arXiv:2611.33356v1` (*"Approximate Counting and the Provability of Combinatorial Principles"*, Oliver Korten, Jiatu Li, Igor C. Oliveira, and Hanlin Ren), Section 1 (`intro.tex` L155–158) and Section 4.2 (`TFNP-APX1.tex`, Definition 4.5 / `def: IAG APX`, L96–100).
- **Status:** `reported`
- **Owner:** `attack-2`
- **Started (UTC):** `2026-11-28T08:11:24Z`
- **Updated (UTC):** `2026-11-28T08:47:00Z`
- **Candidate Scope (`PROOF.md` + `verify.py`):** Unconditionally settles the **relativized and black-box** reverse-reduction question of `intro.tex` L155–158 (plus its generalization to all quantifier-free infinite-model principles and multiplicative vs. additive local approximate counting):
  1. **Theorem 1:** Self-contained deterministic polynomial-time single-query mapping reduction $\mathrm{Local}(\mathsf{APX}_1)^O \le_p^m \mathrm{LossyCode}^O$ relative to every oracle $O$.
  2. **Theorems 2–3:** Exponential black-box lower bound for all quantifier-free infinite-model principles and explicitly for $\mathrm{LossyCode}^{f_n, g_n}$ vs. $\mathrm{Local}(\mathsf{APX}_1)^{f_n, g_n}$: no adaptive oracle Turing reduction of time $S \le 2^{n/9}$ ($n \ge 566$) and no non-uniform oracle circuit of gate size $S \le 2^{n/11}$ ($n \ge 737$) solves $\mathrm{LossyCode}^{f_n, g_n}$ using $\mathrm{Local}(\mathsf{APX}_1)^{f_n, g_n}$.
  3. **Theorem 4 & Corollary 5:** Fixed Type-1 oracle $O = (f, g)$ relative to which $\mathrm{LossyCode}^O \not\le_p^T \mathrm{Local}(\mathsf{APX}_1)^O$, $\mathrm{WeakPigeon}^O \not\le_p^T \mathrm{Local}(\mathsf{APX}_1)^O$, and $\mathrm{Local}(\mathsf{APX}_1^*)^O \not\le_p^T \mathrm{Local}(\mathsf{APX}_1)^O$ (whereas $\mathrm{Local}(\mathsf{APX}_1)^O \le_p^m \mathrm{LossyCode}^O \le_p^m \mathrm{WeakPigeon}^O \le_p^m \mathrm{Local}(\mathsf{APX}_1^*)^O$ hold relative to every oracle $O$). Hence any positive unrelativized reduction $\mathrm{LossyCode} \le_p \mathrm{Local}(\mathsf{APX}_1)$ must be non-relativizing.
  - **Still open:** Unrelativized $\mathsf{APX}_1 \vdash^? \mathrm{rwPHP}$ and unrelativized (non-relativizing / white-box) $\mathrm{LossyCode} \le_p^? \mathrm{Local}(\mathsf{APX}_1)$ remain open (note relativized $\mathsf{APX}_1(f,g) \nvdash \mathrm{rwPHP}(f,g)$ was already proved in `arXiv:2611.33356v1`, Theorem 1.5).

## Exact Quoted Statement

From Section 1 (`intro.tex` L155–158):
> "These results leave open whether $\APX \vdash^?\rwPHP$ and whether the reverse reduction from $\LossyCode$ to $\Local(\APX)$ exists, making all three problems equivalent under polynomial-time reductions. A proof of $\rwPHP$ in $\APX$ would imply such a reduction by the aforementioned witnessing theorem."

From Section 4.2 (`TFNP-APX1.tex`, Definition 4.5, L96–100):
> "**Definition 4.5 ($\Local$).** The search problem $\Local(\APX)$, associated with the Inspector-Adversary Game for $\APX$, is defined as follows: Given a query algorithm $Q=(M_1,M_2,\dots,M_k,M_{k+1})$, where $M_i$ is a circuit that takes the previous transcript as input and outputs the message in the $i$-th round, and in particular, $M_{k+1}$ is intended to output a witness of axiom violation for any $\APX$ axiom. The solution is a list of adversary's responses $p_1,\dots,p_k$ given which the inspector does not win after $k$ rounds.
>
> Similarly, we can define the search problem $\Local(\mAPX)$ according to the Inspector-Adversary Game for $\mAPX$ (instead of $\APX$)."

## Gate 1 Novelty Receipt

- **Fresh live novelty receipt (`2026-11-28T08:13Z–08:19Z`):** See `notes/novelty-attack.md` (`PASS`: `arXiv:2611.33356v1` sole v1, ECCC, GitHub incl. `joshlf/pnp` & `lluiseriksson/*`, Zenodo, OpenAlex `cited_by_count: 0`, `airr.science`, local `novelty_grep.py` across 1,368 snapshots, `RESULTS.md`, `CATALOG.md`, and bounded-arithmetic/TFNP literature all confirm 0 prior black-box or Type-1 oracle separations between $\mathrm{LossyCode}^O$ / $\mathrm{Local}(\mathsf{APX}_1^*)^O$ and $\mathrm{Local}(\mathsf{APX}_1)^O$).
