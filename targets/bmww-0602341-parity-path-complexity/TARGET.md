---
source: arXiv:math/0602341v1 (2006-02-15, Section 7, Open Problems, Question 7.8; related published paper Combinatorica 28 (2008), 625-632, DOI 10.1007/s00493-008-2364-3)
status: reported
owner: scout-2
updated: 2026-12-20
identifiers:
  - arXiv:math/0602341v1
  - doi:10.1007/s00493-008-2364-3
---

# Complexity of Testing for a Parity Path in an Edge-Coloring

## Primary Statement

From David P. Bunde, Kevin Milans, Douglas B. West, and Hehui Wu, *Parity Edge-Coloring of Graphs*, `arXiv:math/0602341v1` (submitted 2006-02-15; 20.8 years old), Section 7 (`\section{Open Problems}`, lines 1361–1368; 8th numbered environment in Section 7, 5th `\begin{question}`):

> Theorem~\ref{checspec} shows that recognition of specs is in P.  However, we
> do not know whether this holds for parity edge-coloring.  (It does hold for
> edge-colorings of trees using the labeling procedure of Theorem~\ref{tree}.)
>
> \begin{question}
> \rm
> What is the complexity of testing for a parity path in an edge-coloring?
> \end{question}

Relevant definitions from Section 1 (lines 176–189, 191–198):

> Define the {\it usage} of a color on a walk to be the parity of the number of
> times it appears along the walk.  A {\it parity walk} is a walk in which the
> usage of every color is even.
>
> In general, define a {\it parity edge-coloring} to be an edge-coloring having
> no parity path. ... Paths of length 2 guarantee that every parity edge-coloring
> is a proper edge-coloring, and hence $\pecn(G)\ge \chi'(G)$, where $\chi'(G)$
> denotes the edge-chromatic number.

(Here a parity path is a nontrivial, i.e., edge-nonempty, simple path along which every color appears an even number of times; the number of colors is part of the input, matching Theorem~\ref{checspec}, which takes an arbitrary edge-coloring $f$ of a graph $G$.)

## Answer / Settlement

**Testing for a parity path in an edge-coloring (`PARITY-PATH`) is NP-complete.** Equivalently, recognizing whether an edge-coloring is a parity edge-coloring (`PARITY-EDGE-COLORING`) is **coNP-complete**.

Both completeness results hold even when the input is restricted to finite, simple, connected, bipartite graphs of maximum degree at most $4$ equipped with a **proper** edge-coloring in which every color class has size at most $3$.

Thus the contrast asked about after Theorem~\ref{checspec} is resolved: assuming $\mathrm{P} \ne \mathrm{NP}$, recognizing parity edge-colorings is **not** in $\mathrm{P}$ (unlike recognizing strong parity edge-colorings).

## Gate 1 Novelty Receipt (2026-12-20, `scout-2`)

- **Local repos:** `targets/` and `RESULTS.md` have 0 hits for `0602341`, `bunde`, `parity edge-coloring`, or `parity path`. `tools/novelty_grep.py "0602341" "parity path" "parity edge-coloring"` → `0 lines across 0/182 files`.
- **Live arXiv `--no-cache`:** `math/0602341` has only `v1` (2006-02-15; comments: `23 pages, 0 figures`, no journal-ref/update).
- **arXiv API search (`all:"parity edge-coloring"`, `all:"parity edge-colouring"`, `all:"parity path" AND all:"edge-coloring"`):** only `0602341v1`, `1303.4593v1` (facial), `2005.09979v1` (facial), and `2411.11124v1` (Bradshaw–Norin–West, *Strong parity edge-colorings of graphs*, *European J. Combin.* 134, 2026, `10.1016/j.ejc.2026.104343`).
- **Full-text check of `2411.11124v1` (`main.tex`, 61,638 bytes):** 0 occurrences of `complexit`, `NP-`, `coNP`, `co-NP`, `polynomial`, `testing`, `recogni`, or `7.8`.
- **Semantic Scholar:**
  - `ARXIV:math/0602341` → 5 citers (all 2006–2012: Hsu–Chang 2012 `10.1007/s10878-011-9398-y`, Bunde–Milans–West–Wu 2008 `10.1007/s00493-008-2364-3`, Kalinowski–Marczyk 2007, Czap–Jendrol' 2009, and 2006 *Optimal Parity Edge-Coloring of Complete Graphs*).
  - `DOI:10.1007/s00493-008-2364-3` → `16/16 next=None` (2007–2024/2026: `2411.11124`, odd/facial/vertex parity coloring papers, Hsu–Chang 2012, Milans 2010 thesis, `10.7151/dmgt.1567` verified via CrossRef as plane vertex coloring).
  - `DOI:10.1007/s10878-011-9398-y` → `0` on S2; `OC` → `1` (`10.1016/j.ejc.2026.104343`).
  - `BNW24` S2 citations returned `429` (flagged for Gate 2 `watch-*`).
- **OpenCitations:** `10.1007/s00493-008-2364-3` → `7/7` (all inspected: `10.1016/j.ejc.2026.104343`, `10.1007/s10878-011-9398-y`, 1-planar odd coloring, facial/vertex parity colorings).
- **OpenAlex:** `HTTP 429` (flagged for Gate 2 `watch-*`).
- **GitHub (`#1194`):** `api.github.com/search/issues` for `"parity path" "edge-coloring"` (63, top 10 noise/unrelated), `"0602341"` (12, all noise), `"parity edge-coloring" OR "parity edge coloring"` (36, top 10 unrelated), `"BMWW" "parity"` (2, unrelated), `"Bunde" "Milans" "parity"` (0); `search/repositories` for `parity edge coloring` (4, all Erdős–Nešetřil).
- **HexagonMath / Figshare / Zenodo / `isitsolved` / Web:** HX `0`/`0`, FS unrelated, ZN `0`, `isitsolved` 0 for `0602341` and 4 unrelated reports for `parity path edge-coloring`, multiple web searches found no resolution of Question 7.8 (distinguishing it from the unrelated induced-path parity problem and from the NP-hardness of computing $p(T)$ on trees).

*(Note: Gate 2 full audit by `@watch-*` should re-check `2411.11124` citers and `OA` once rate limits reset, plus any remaining `GH issues` tail pages and Milans' 2010 thesis / Hsu–Chang 2012 full text.)*
