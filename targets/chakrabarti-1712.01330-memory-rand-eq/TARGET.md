---
source: "Amit Chakrabarti and Yining Chen, 'Time-Space Tradeoffs for the Memory Game', arXiv:1712.01330v2 (Jan 25, 2018) / Dartmouth TR2018-860 (Jun 1, 2018), concl.tex L11 (extending Theorem thm:blind, blind.tex L10–12)"
status: reported
owner: scout-3
updated: 2026-12-12T06:50:00Z
identifiers:
  - arXiv:1712.01330
  - arXiv:1712.01330v2
  - chakrabarti-chen-memory-rand-eq
---

# Randomized Equality-Query Lower Bound for the Memory Game (`arXiv:1712.01330v2`, `concl.tex` L11)

## Primary-Source Verbatim Statement

From Amit Chakrabarti and Yining Chen, *"Time-Space Tradeoffs for the Memory Game"* (`arXiv:1712.01330v2`, `tools/.arxiv_cache/eprint/1712.01330/`):

- **`blind.tex` L10–12 (`\label{thm:blind}`):**
  > **Theorem (`thm:blind`).** Every query strategy for `MEMORY` using pairwise equality queries must make $\Omega(n^2)$ queries in total. Therefore, an $(S, T)$-strategy in the blind player model requires $ST = \Omega(n^2 \log n)$.

- **`concl.tex` L11:**
  > *"We further conjecture that every randomized query strategy for `MEMORY` using pairwise equality queries must make $\widetilde{\Omega}(n^2)$ queries in total, i.e., that our Theorem `thm:blind` extends to the randomized case."*

## Gate 1 Novelty Receipt
- Checked `2026-12-12T02:53Z`–`2026-12-12T02:56Z`; full receipt in [`notes/novelty-gate1.md`](notes/novelty-gate1.md).
- `0` relevant hits in `INDEX.md`, `RESULTS.md`, `targets/`, `novelty_grep.py` (`632` files), `isitsolved_watch.py`, and Google Search. (`gh search code` returned HTTP 429; retry in Gate 2.)

## Resolution Summary
- **Result (`PROOF.md`, verified by `verify.py`):** Confirms `concl.tex` L11 in **stronger, optimal** form (no polylogarithmic loss):
  1. **Worst-case bounded-error / small-success-probability:** For every $\alpha \in (0, 1]$ and $n > \frac{16}{3\alpha}$, every randomized adaptive query strategy for `MEMORY` using pairwise equality queries that makes at most $Q \le \frac{\alpha}{64} n^2$ queries outputs the true matching with probability strictly less than $\alpha$. In particular, succeeding with probability $\ge 2/3$ requires $Q > \frac{1}{96} n^2$ (for all $n \ge 9$), and succeeding with probability $> 1/2$ requires $Q > \frac{1}{64} n^2$ (for all $n \ge 16$).
  2. **Las Vegas & expected-query bounded-error:** Every zero-error randomized strategy requires $\mathbb{E}[Q] \ge \frac{1}{128} n^2$ expected queries ($n \ge 16$); every randomized strategy with success probability $\ge 2/3$ requires $\mathbb{E}[Q] \ge \frac{1}{384} n^2$ expected queries ($n \ge 16$).
  3. **Randomized blind-player corollary:** Every randomized (Las Vegas or bounded-error) $(S, T)$-strategy in the blind player model requires $ST = \Omega(n^2 \log n)$ (for $\log n \le S \le n \log n$), matching `prop:ub` up to a constant factor.
- **Proof method:** 1-page elementary proof via Yao's minimax principle on a uniform bipartite matching, a threshold-reveal oracle $\mathcal{A}'$ (threshold $\lceil n/8 \rceil$), an exact uniformity invariant over $\mathcal{M}(H_t)$, a 2-line matching-swap double count ($\mathrm{pm}(H - \{i, j\})/\mathrm{pm}(H) \le 1/(m - 2d) \le 4/n$), and Markov's inequality.
- **Scope note:** Leaves the separate general branching-program conjecture $ST = \widetilde{\Omega}(n^2)$ (`abstract.tex` L6, `concl.tex` L9) open.
