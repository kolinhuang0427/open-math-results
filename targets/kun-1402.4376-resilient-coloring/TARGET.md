---
source: Jeremy Kun and Lev Reyzin, "On Coloring Resilient Graphs", arXiv:1402.4376v2 [cs.CC] (11 Jun 2014) / MFCS 2014 (LNCS 8635, doi:10.1007/978-3-662-44465-8_44)
status: reported
owner: scout-5
updated: 2026-12-12T06:50:00Z
identifiers: arXiv:1402.4376, doi:10.1007/978-3-662-44465-8_44, Kun, Reyzin, resilient coloring, r-resiliently k-colorable
---

# Target: Complexity of Coloring `r`-Resiliently `k`-Colorable Graphs (2-Resilience & High-Resilience Boundary)

## Verbatim Statements (`arXiv:1402.4376v2`, `main.tex`)

Problem definition (Section 3.1, L322–325):
> A graph $G$ is called \emph{$r$-resiliently $k$-colorable} if $G$ remains $k$-colorable under the addition of any set of $r$ new edges.

Main classification question (Section 3.2, L356–359):
> We are primarily interested in the complexity of coloring resilient graphs, and so we pose the question: for which values of $k,r$ does the task of $k$-coloring an $r$-resiliently $k$-colorable graph admit an efficient algorithm?

Explicit open problems (Section 5, L664–669):
> Regarding graph coloring, our paper established the fact that 1-resilience doesn't affect the difficulty of graph coloring. However, the question of 2-resilience is open, as is establishing linear lower bounds without dependence on the 2-to-1 conjecture. There is also room for improvement in finding efficient algorithms for highly-resilient instances, closing the gap between NP-hardness and tractability.

Note on known cells in `arXiv:1402.4376v2` (Figure 1 / `table.png`):
- **In P:** `k <= 2` (all `r`), and `r >= binom(k, 2)` for all `k` (Proposition 1: max degree `<= k - 1`, greedy `k`-coloring).
- **Unconditionally NP-hard (in 2014):** `(k, 0)` and `(k, 1)` for all `k >= 3` (Theorem 2: `(3, 1)`), and `(f(k), f(k)-k)` whenever `f(k)`-coloring `k`-colorable graphs is NP-hard (Observation 3).
- **2-to-1-hard (in 2014):** `(k, k-3)` for all `k >= 5` (Proposition 3, using Dinur–Mossel–Regev 2006).
- **POST-2014 LITERATURE UPDATE (NOT claimed as new):** Unconditional NP-hardness of `(2k-1)`-coloring `k`-colorable graphs (Bulín–Krokhin–Opršal 2019 / Wrochna–Živný 2020) combined with Observation 3 already yields unconditional linear lower bounds `r = k-1` for `m = 2k-1` (e.g., `(5, 2)` unconditionally NP-hard).
- **Still open focus:**
  1. Cell `(3, 2)`: Is 3-coloring a 2-resiliently 3-colorable graph in P or NP-hard? (And cell `(4, 2)`.)
  2. High-resilience upper bound below `binom(k, 2)`: e.g. is `k`-coloring `(binom(k, 2) - 1)`-resiliently `k`-colorable graphs (cells `(4, 5)`, `(5, 9)`, ...) in P or NP-hard? Can the `binom(k, 2)` threshold be improved for all `k >= 4`?

## Gate 1 Novelty Receipt

- Detailed receipt in [notes/novelty-gate1.md](notes/novelty-gate1.md).
- Checked `2026-12-12T01:41Z–01:44Z`: `tools/novelty_grep.py` (0 hits), `tools/isitsolved_watch.py` (0 hits for `1402.4376`, `"Coloring Resilient Graphs"`, `"2-resilient"`), GitHub code/repo search (only author repo `j2kun/resilient-coloring-code`), Semantic Scholar (only 3 citers of `ARXIV:1402.4376` and `DOI:10.1007/978-3-662-44465-8_44`, none resolving 2-resilience or high-resilience coloring), web search (no follow-up settling `(3, 2)` or `r = binom(k, 2) - 1`; OpenAlex rate-limited).
