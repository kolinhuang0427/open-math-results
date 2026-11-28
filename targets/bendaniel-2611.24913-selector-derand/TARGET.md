# Target: Weakening the Derandomization Hypothesis for Polynomial-Time P-Selective Decoders (`n^2/4 + O_L(n)` Advice)

- **Target ID:** `bendaniel-2611.24913-selector-derand`
- **Source:** `arXiv:2611.24913v2` [`cs.CC`] (*"Sharp Bounds for Selector Advice and Oblivious Equilibrium Search"*, Sebastian Ben Daniel), §1 (`Open problems`, `selector_equilibrium_arxiv.tex` L349–352) and §5 (`fc:efficient`, `L884–1089`).
- **Status:** `reported`
- **Owner:** `scout-9`
- **Started (UTC):** `2026-11-28T08:39:34Z`
- **Updated (UTC):** `2026-11-28T09:27:00Z`

## Exact Quoted Statement

From §1 (`Open problems`, `selector_equilibrium_arxiv.tex` L349–352):
> "It is also open whether $\mathrm H$ can be replaced by a weaker derandomization hypothesis, for instance one that only fools nondeterministic circuits of a fixed polynomial size."

Context (`L223–234`, `L885–945`):
- Hypothesis $\mathrm H$ asserts that for some constant $c > 0$, some Boolean function in $\mathrm E = \mathrm{DTIME}(2^{O(n)})$ requires circuits of size $2^{c\ell}$ with $\mathrm{SAT}$ gates on all sufficiently large input lengths $\ell$.
- Theorem 1.4 (`main:efficient`, `L229`) / Theorem 5.1 (`fc:efficient-quarter`, `L890–899`): Under $\mathrm H$, every $\mathrm P$-selective language $L$ has a deterministic polynomial-time interpreter with $n^2/4 + O_L(n)$ ordinary advice bits (and at most $m+1$ nonadaptive selector comparisons when $|S| \le 2^m$).

## Gate 1 Novelty Receipt

- **Targets directory:** `ls targets/` returned `bendaniel-2611.25046-fpio-prime` only; 0 targets matching `2611.24913`, `selector`, `P-selective`, or `derand`.
- **Local snapshot search:** `.venv/bin/python tools/novelty_grep.py "2611.24913" "P-selective" "selector_equilibrium"` matched only the `arXiv:2611.24913v2` index entries in `watch/snapshots/arxiv/arxiv_submissions.{json,md}` and `state.json`.
- **GitHub / Web check:** `gh search code "2611.24913"` and `"Selector Advice"` returned only news digests / unrelated software hits; live web search for `"2611.24913" OR "Sharp Bounds for Selector Advice"` returned only `arXiv:2611.24913v2` and paper mirrors (`papers.cool`), confirming the derandomization question in §1 (`L348–352`) is open.
