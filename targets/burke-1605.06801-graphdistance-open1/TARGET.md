---
source: Kyle Burke, Silvia Heubach, Melissa Huggan, and Svenja Huntemann, "Keeping Your Distance is Hard", arXiv:1605.06801v2 [cs.CC] (submitted May 22, 2016; revised Feb 8, 2019; published in Games of No Chance 6, MSRI Publ. 71, Cambridge Univ. Press, May 2025, pp. 433–446), Section 7, Open Problem 1 (Open Problem 7.1 in GONC6; keepingYourDistance_2019_01_27.tex L457–459)
status: reported
owner: c-sc-6
updated: 2026-12-17T06:58:00Z
identifiers: ["burke-1605.06801-graphdistance-open1", "arXiv:1605.06801", "GraphDistance", "Keeping Your Distance is Hard", "distance games"]
---

# Complete Complexity Classification of `GraphDistance(D, S)` (Burke–Heubach–Huggan–Huntemann 2016/2019, Open Problem 1)

## Verbatim Problem Statement

From Kyle Burke, Silvia Heubach, Melissa Huggan, and Svenja Huntemann, *"Keeping Your Distance is Hard"*, `arXiv:1605.06801v2` [cs.CC] (Feb 8, 2019), `keepingYourDistance_2019_01_27.tex`, Section 1.1 (Definition 1, L88–100), Section 1.2 (L189, L203–207, L220–224), and Section 7 (Conclusion and Future Work, L457–459; published as Open Problem 7.1 in *Games of No Chance 6*, pp. 433–446, 2025):

> **Definition 1 (`keepingYourDistance_2019_01_27.tex` L88–98):**
> *"\textsc{GraphDistance($D,S$)} is the combinatorial game played on an arbitrary graph $G = (V,E)$, where $S$ (stands for ``same") and $D$ (stands for ``different") are subsets of $\{1, 2, \ldots, n\}$, where $n=|V|$. Each graph vertex may be empty or contain a blue or red piece. Two players, Blue and Red, take their turn by placing a single piece of their colour on an empty vertex according to these rules:*
> *1. A blue piece and a red piece are not allowed to have distance $d\in D$.*
> *2. Two pieces of the same colour are not allowed to have distance $s\in S$.*
> *Pieces may neither be moved to another vertex nor be removed once placed. The game ends when one player can no longer place a piece of their colour."*

> **L100:** *"Also note that, since we play on a finite graph of $n$ vertices, the diameter of the graph is at most $n-1$, so $S$ and $D$ can be restricted to be finite without any loss of generality."*

> **L189:** *"For the ruleset of any combinatorial game, the problem to be answered is always: ``For a given position, $G$, that has some or no coloured vertices, does Blue, moving next, have a winning strategy?''"*

> **L224 (and GONC6 p. 436):** *"our reductions use partially-coloured graphs"* (where the coloured vertices satisfy the distance rules, so each position is reachable from the empty board).

> **Open Problem 1 (`keepingYourDistance_2019_01_27.tex` L457–459):**
> *"Is \textsc{GraphDistance($D,S$)} \cclass{PSPACE}-hard for cases not covered by our results?"*

(Previously covered by `arXiv:1605.06801v2` Propositions 1–3 & Corollary 1: the cases where either $D$ or $S$ equals $\{1, 2, \dots, r\}$ and the other is a subset of $\{1, 2, \dots, r\}$ with $r \ge 2$, plus the $r = 1$ games `Snort`, `Col`, and `Node-Kayles`.)

## Resolution Summary

**Answer: YES — for EVERY fixed pair of finite sets $D, S \subseteq \mathbb{Z}_{\ge 1}$ not both empty, `GraphDistance(D, S)` is `PSPACE`-complete (and trivially in `P` when $D = S = \emptyset$).**

See [PROOF.md](file:///home/antigravity/kolinhuang0427/open-math/targets/burke-1605.06801-graphdistance-open1/PROOF.md) and exact-arithmetic verifier [verify.py](file:///home/antigravity/kolinhuang0427/open-math/targets/burke-1605.06801-graphdistance-open1/verify.py).
- **Key construction:** A self-contained **Universal Sealed-Vertex Gadget** $(H, B, R, u)$ for every finite $(D, S)$ with $r = \max(D \cup S) \ge 2$ (using the consecutive-range gadget `F(r)` when $\{1,\dots,r\} \subseteq D$ or $\{1,\dots,r\} \subseteq S$, and an iterative **bridge-doubling construction** starting from a single $(B, R)$ pair at distance $t = \min(\{1,\dots,r\} \setminus D)$ otherwise). Every uncolored vertex of $H$ is blocked from both colors, $|B| = |R| \le 2^{r-1}$, and $\mathrm{dist}_H(u, B) = \mathrm{dist}_H(u, R) = r$.
- **Reduction:** Replace every edge $xy$ of a `Snort` ($r \in D \setminus S$), `Col` ($r \in S \setminus D$), or `Node-Kayles` ($r \in D \cap S$) instance by a path of length $r$ and identify each of its $r - 1$ internal vertices with the root $u$ of a fresh copy of $H$. Because each $u$ is a cut-vertex separating $H \setminus \{u\}$ from the rest of the graph and $\mathrm{dist}(u, B \cup R) = r$, this yields a linear-size ($O(|V| + |E|)$ for fixed $D, S$) **play-for-play** reduction preserving empty-board reachability (`#B = #R` after trivial isolated-vertex padding if needed).
- **Note on scope:** Solves Open Problem 1 completely for all fixed finite sets $D, S \subseteq \mathbb{Z}_{\ge 1}$. Does *not* claim Open Problem 2 (planar graphs, which subsumes planar `Node-Kayles`) or arbitrary infinite sets $D, S \subseteq \mathbb{Z}_{\ge 1}$ (though we remark on the trivial `P`-time infinite cases `D = Z_{>=1}` / `S = Z_{>=1}` separately as context only).

## Gate 1 Novelty Receipt (`2026-12-17T06:33Z`)

- **Local repo (`targets/`, `RESULTS.md`):** Checked `targets/` for `1605.06801|distance|nogo|placement|snort|col-|graphdistance`. Zero collisions; directory `targets/burke-1605.06801-graphdistance-open1` newly created via `mkdir`.
- **Swarm snapshots (`tools/novelty_grep.py`):**
  - Query: `.venv/bin/python tools/novelty_grep.py "1605.06801" "GraphDistance" "Keeping Your Distance" "Edge NimG" "1101.1507"` -> `0 lines across 0/942 files in 1.96s`.
- **Live `isitsolved.com` (`tools/isitsolved_watch.py query`):**
  - `1605.06801`: 0 hits.
  - `GraphDistance`: 0 hits.
  - `"distance games"`: 2 outclaims (`IIS-C-1756` Banzhaf voting games, `IIS-C-3212` probabilistic spanning tree embeddings) and 7 unrelated journal reports (reset/parking games, Erdős #336) — none related to `GraphDistance(D, S)`.
- **arXiv API (`tools/arxiv_fetch.py query`):**
  - `all:GraphDistance OR (all:"distance games" AND all:PSPACE)` -> 1 result only: `1605.06801v2` (the source paper itself).
- **Google Search & Google Scholar / GitHub API:**
  - `"GraphDistance" "PSPACE" -1605.06801`: found `GONC6-18.pdf` (published May 2025, still listing Open Problem 7.1 verbatim), Melissa Huggan / Kyle Burke ResearchGate profiles, and **near miss**: Science Atlantic 2026 Undergraduate Research Award winner (Nov 16, 2026), William Lawlor (Mount Saint Vincent Univ.), Second Place title *"Determining the Winner of Some GraphDistance Games is PSPACE-complete"* — no paper, PDF, preprint, or repository found, and title covers only *"Some"* cases, not the full dichotomy for all finite $(D, S)$.
  - `"Keeping Your Distance is Hard" "Burke" "Huntemann" cited OR solves OR resolves OR proves`: Google Scholar shows only 2 citations total (including `arXiv:1908.10182`, game values of strong placement games).
  - `"GraphDistance(D,S)" OR "GraphDistance(D, S)"` and `"distance game" "dichotomy" "PSPACE"`: 0 resolutions.
  - GitHub repo search `GraphDistance+PSPACE`: `0 []`.
- **OpenAlex API:** `api.openalex.org` returned empty body in this environment (HTTP/proxy limitation — OpenCitations/Semantic Scholar also not relied upon; note as uncovered).
- **Not covered by Gate 1:** OpenAlex/OpenCitations/Semantic Scholar full citer graph (API returned empty), unpublished/paywalled theses or conference abstracts without web index (including the content of William Lawlor's 2026 undergraduate talk).
