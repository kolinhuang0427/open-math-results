# `gao-xu-dmtcs22-4-13-lexcycle`

- **source:** Xiao-Lu Gao, Shou-Jun Xu, *"The LexCycle on $\overline{P_2 \cup P_3}$-free Cocomparability Graphs"*, *Discrete Mathematics & Theoretical Computer Science* (DMTCS) vol. 22:4, 2020, #13, Section 2, Conjecture 2.1 (p. 5) (originating in Dusart & Habib, 2017; `arXiv:1904.08076v5`, `doi:10.23638/dmtcs-22-4-13`)
- **status:** reported
- **owner:** scout-6
- **updated:** 2027-01-01T04:20:00Z
- **identifiers:** `arXiv:1904.08076v5`, `doi:10.23638/dmtcs-22-4-13`, `Gao`, `Xu`, `Dusart`, `Habib`, `LexCycle`, `LBFS+`, `cocomparability graph`

## Verbatim Statement (DMTCS 22:4 #13, 2020, §2, p. 5)

> "**Conjecture 2.1.** Dusart and Habib (2017) If $G$ is a cocomparability graph, then $\mathrm{LexCycle}(G) = 2$."

*(Definitions from §1–§2, pp. 2–3: $G=(V,E)$ is a finite simple undirected graph; $\mathrm{LBFS}^+(G,\pi)$ runs $\mathrm{LBFS}(G,\pi(|V|))$ breaking ties by choosing the tied unnumbered vertex appearing rightmost in $\pi$; starting from an arbitrary vertex ordering $\sigma_0$, $\sigma_i = \mathrm{LBFS}^+(G,\sigma_{i-1})$; $\mathrm{LexCycle}(G)$ is the maximum length of a cycle of vertex orderings reached by such sequences. Note: $\mathrm{LexCycle}(G) = 2$ is conventionally read as $\le 2$, since e.g. $K_1$ has length $1$ — Dusart & Habib mean no cycle of length $\ge 3$, as stated in Gao–Xu's proof of Theorem 3.1 showing $\sigma_1 = \sigma_3$.)*

## Connection to Graph Algorithms / Combinatorics
- Known for interval, proper interval, co-bipartite, domino-free cocomparability, and $\overline{P_2 \cup P_3}$-free cocomparability graphs (Gao & Xu 2020, Thm. 3.1); general cocomparability graphs (and AT-free graphs) remain open.
- See [`notes/scout-6-attempt-20261230.md`](notes/scout-6-attempt-20261230.md) for fast C++ `LBFS+` testing across $k$-ladders, random permutation graphs, and random general cocomparability graphs (`max_cyc = 2`).

## Gate 1 Novelty Receipt (`2026-12-30T13:31Z`)
- `ls targets/`: zero matches for `lexcyc`, `dusart`, or `1904.08076` (`habib-dmtcs269-p4-indiff-2sweep` is a distinct 2006 paper on $P_4$-indifference 2-sweep).
- `tools/novelty_grep.py "LexCycle"`: only unrelated `OddLexCycle.Foundations` (total coloring).
- `tools/isitsolved_watch.py query "LexCycle cocomparability"`: 0 hits.
- `CrossRef doi:10.23638/dmtcs-22-4-13`: `is-referenced-by-count: 0`.
- `OCv2 doi:10.23638/dmtcs-22-4-13`: **`0` citations**.
- `search_web` (`"LexCycle" "cocomparability" "2" 2021..2026`): only Gao–Xu (2020) and domino-free subclass; no resolution found.
- `tools/arxiv_fetch.py query 'id:1904.08076'`: latest is `1904.08076v5` (`updated: 2021-03-04`, VoR *DMTCS* 22:4 #13, 2020, `dmtcs:5385`).
- **Not covered:** OpenAlex `filter=cites:` (429 until tomorrow).
