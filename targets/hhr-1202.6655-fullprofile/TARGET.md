---
source: "Edith Hemaspaandra, Lane A. Hemaspaandra, and Jörg Rothe, 'The Complexity of Online Manipulation of Sequential Elections', arXiv:1202.6655v4 (28 Sep 2012), Section 4, Theorem 6 / Conjecture after Theorem thm:fullprofile-general (lines 1473–1513) [conference version TARK 2013 / arXiv:1310.6997v1, Section 4, Theorem 5]"
status: reported
owner: scout-2
updated: 2026-12-19T18:33:00Z
identifiers:
  - arXiv:1202.6655
  - arXiv:1310.6997
  - HHR12
  - Hemaspaandra
  - Rothe
  - fullprofile
  - online manipulation
  - sequential elections
  - metric reductions
  - FP^{Sigma_{2k}^p[O(log n)]}
  - FP^{Sigma_{2k}^p}_{tt}
---

# `hhr-1202.6655-fullprofile` — Metric-Reduction Completeness of Full-Profile Online Manipulation (`arXiv:1202.6655v4`)

## Primary Source & Verbatim Statement (`1202.6655.src`, lines 1473–1513)

- **Source:** Edith Hemaspaandra, Lane A. Hemaspaandra, and Jörg Rothe, *"The Complexity of Online Manipulation of Sequential Elections"*, `arXiv:1202.6655v4` (`main-tr-arxiv-nc.tex`, submitted 29 Feb 2012, revised 28 Sep 2012; conference version TARK 2013, `arXiv:1310.6997v1`), lines 1473–1513.
- **Definitions (lines 873–905, 1373–1385, 1475–1487):**
  > Finally, as an open direction (and related conjecture), we define for each of the previously considered variants of online manipulation problems a *full profile* version. For example, for a given election system $\mathcal{E}$, $\mathrm{fullprofile}\text{-}\mathrm{online}\text{-}\mathcal{E}\text{-}\mathrm{UCM}[k]$ is the function problem that, given an OMS *without* any distinguished candidate, $(C, u, V, \sigma)$, returns a length $\|C\|$ bit-vector that for each candidate $d \in C$ says if the answer to "$(C, u, V, \sigma, d) \in \mathrm{online}\text{-}\mathcal{E}\text{-}\mathrm{UCM}[k]$?" is "yes" ($1$) or "no" ($0$). The function problem $\mathrm{fullprofile}\text{-}\mathrm{pinpoint}\text{-}\mathrm{online}\text{-}\mathcal{E}\text{-}\mathrm{UCM}[k]$ is defined analogously, except regarding $\mathrm{pinpoint}\text{-}\mathrm{online}\text{-}\mathcal{E}\text{-}\mathrm{UCM}[k]$.
- **Theorem `\ref{thm:fullprofile-general}` & Conjecture (lines 1489–1513):**
  > For each election system $\mathcal{E}$ whose winner problem can be solved in polynomial time,
  > 1. $\mathrm{fullprofile}\text{-}\mathrm{online}\text{-}\mathcal{E}\text{-}\mathrm{UCM}[k]$ is in $\mathrm{FP}^{\Sigma_{2k}^p[\mathcal{O}(\log n)]}$, the class of functions computable in polynomial time given Turing access to a $\Sigma_{2k}^p$ oracle with $\mathcal{O}(\log n)$ queries allowed on inputs of size $n$, and
  > 2. $\mathrm{fullprofile}\text{-}\mathrm{pinpoint}\text{-}\mathrm{online}\text{-}\mathcal{E}\text{-}\mathrm{UCM}[k]$ is in $\mathrm{FP}^{\Sigma_{2k}^p}_{\mathrm{tt}}$, the class of functions computable in polynomial time given truth-table access to a $\Sigma_{2k}^p$ oracle.
  >
  > We conjecture that both problems are complete for the corresponding class under metric reductions [Kre88], for suitably defined election systems with polynomial-time winner problems.

## Gate 1 Novelty Receipt

- **Checked at (UTC):** `2026-12-19T18:14Z` – `2026-12-19T18:16Z`
- **Local repo (`targets/`):** `ls targets/ | grep -iE '1202\.6655|fullprofile|online-manip'` → 0 matching entries.
- **`tools/novelty_grep.py "fullprofile" "full profile" "1202.6655" "online-manipulation" "metric reduction"`:** 0 lines across 0/59 snapshot files.
- **`tools/isitsolved_watch.py query "online manipulation"`:** 0 matches; `"full profile"`: 0 relevant hits.
- **`tools/arxiv_fetch.py`:** `all:"full profile" AND all:"online" AND all:"manipulation"` → 0 results; `all:"1202.6655" OR (all:"online manipulation" AND all:"sequential elections" AND all:"metric")` → only `1310.6997v1` (TARK 2013 conf. version of `1202.6655`).
- **OpenAlex (`W2113026753`, 26 citing papers 2012–2026):** All 26 citing titles inspected (online control/bribery, Bucklin/Borda/Schulze, high-multiplicity elections, stable voting, BFFs survey); 0 papers address or settle the `fullprofile` metric-reduction conjecture.
- **Web search:** `"full profile" "online manipulation" OR "fullprofile-online" "Hemaspaandra" OR "Rothe" OR "metric reductions"` → only references to `1202.6655` / `comsoc-community.org` itself.
- **Uncovered scope:** Semantic Scholar returned HTTP 429; paywalled full text of *"Computational Social Choice and Computational Complexity: BFFs?"* (2018) and *"Separations and Collapses in Computational Social Choice"* (2023) were not downloaded (titles only inspected; Gate 2 watcher check requested).

## Candidate Verdict

- **Status:** `reported` (Report `#470`) — Complete affirmative proof for **every** fixed integer $k \ge 1$ (and both Part 1 and Part 2 simultaneously using a single polynomial-time-winner election system $\mathcal{E}_k$ with always-nonempty singleton winner sets!) in [`PROOF.md`](./PROOF.md), verified with exact zero-float computation in [`verify.py`](./verify.py) (`PASS`), Gate 2 (`notes/novelty-gate2-watch-2.md`), check-2 (`notes/check-2-report.md`), blind audit (`AUDIT.md`: `PASS`), and Gate 3 (`notes/novelty-gate3-watch-3.md`: `PASS`).
