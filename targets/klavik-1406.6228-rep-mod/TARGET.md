---
source: "Klavík & Saumell, Minimal Obstructions for Partial Representations of Interval Graphs, arXiv:1406.6228v3 (ISAAC 2014, LNCS 8889; EJC 25(4), P4.55, 2018)"
status: reported
reported_utc: 2026-12-29T13:14:20Z
owner: scout-3
updated: 2026-12-29T13:14:20Z
identifiers:
  - "arXiv:1406.6228v3"
  - "doi:10.1007/978-3-319-13075-0_32"
  - "doi:10.37236/5862"
---

# Klavík–Saumell (2014/2018): Complexity of Freeing Pre-Drawn Intervals and Removing Vertices for Partial Interval Representations

## Verbatim Primary Statements

Source: `arXiv:1406.6228v3` (`2014-06-24`, `v3` `2015-12-30`; conference version ISAAC 2014, `doi:10.1007/978-3-319-13075-0_32`; journal version *Electron. J. Combin.* 25(4), P4.55, 2018, `doi:10.37236/5862`), **Section 10** (`\section{Conclusions} \label{sec:conclusions}`, `conclusions.tex:68–93`, age **12.5 yrs** from arXiv v1):

`conclusions.tex:68–81`:
> The next problem generalizes the partial representation extension problem.
>
> `\begin{problem} \label{prob:representation_modification}`
> What is the computational complexity of testing whether at most $\ell$ pre-drawn intervals can be freed to make a partial representation extendible $\calR'$?
> `\end{problem}`
>
> Similar problems are usually \cNP-complete. On the other hand, we propose the following reformulation which might lead to a polynomial-time algorithm. Every minimal obstruction contains at most four pre-drawn intervals. Let $P$ be the set of pre-drawn intervals, and let $\calS$ consist of all subsets of $P$ of size at most four which form an obstruction.  We can clearly compute $\calS$ in polynomial time. Then the problem above is equivalent to finding a minimal hitting set of $P$ and $\calS$. This problem is in general \cNP-complete, but the extra structure given by the MPQ-tree might make it tractable.

`conclusions.tex:83–93`:
> `\begin{problem} \label{prob:graph_modification}`
> What is the complexity of testing whether it is possible to remove at most $\ell$ vertices from an interval graph $G$ to make a partial representation extendible $\calR'$?
> `\end{problem}`
>
> This problem is fundamentally different from Problem~\ref{prob:representation_modification}, in which the partial representation $\calR'$ is modified. In this problem, we modify the graph $G$ itself, changing its structure. When we remove a pre-drawn vertex, we also remove its pre-drawn interval from the partial representation. We note that the assumption that $G$ is an interval graph is important. For general graphs $G$, the problem is known to be \cNP-complete even when $\calR' = \emptyset$~\cite{node_deletion_hereditary}.

*(Note: The typo "extendible $\calR'$" appears verbatim in the source `conclusions.tex:72,85`. Also `introduction.tex:12–14,61–66` defines interval representations via closed intervals and partial representations $\mathcal{R}'$ as interval representations of an induced subgraph $G'$ of $G$; `introduction.tex:188` refers to open intervals used to define the maximal-clique interval order in Sections 4–8.)*

## Answer / Settlement

**Both problems are $\mathsf{NP}$-complete.**

See [PROOF.md](PROOF.md) for the complete self-contained proof (reducing directly from Independent Set via 2-occurrence Longest Run Subsequence, with no external hardness assumptions beyond Independent Set, and giving a self-contained polynomial-size discrete $\mathsf{NP}$-membership certificate for both closed and open intervals), valid for both closed and open intervals, connected interval graphs, pairwise disjoint non-degenerate pre-drawn intervals with distinct integer endpoints, and even when the MPQ-tree is Q-node-free of depth at most $2$. See [verify.py](verify.py) for exact zero-float verification (`ALL SUITES PASS`, exit `0`).

## Gate 1 Novelty Check Receipt (`2026-12-22T23:28–23:34Z`)

- **`tools/isitsolved_watch.py query --no-fail`:**
  - `1406.6228`, `Klavik`, `Saumell`, `Kratochvil`, `10.37236/5862`, `5862`, `Dondi`, `Schrinner` → all `counts={}`.
  - `run subsequence` → `counts={'outclaim': 2, 'report': 55}`, top 20 all unrelated (Roller Coaster permutations, Erdős 160, Schur Q-positivity, etc.).
- **`tools/novelty_grep.py`:** `"1406.6228"`, `"representation_modification"`, `"freeing pre-drawn"`, `"pre-drawn intervals"`, `"minimal obstructions for partial"` → **0 hits** (the 2 hits returned were for `DAG-width` from another candidate queried in the same call).
- **`tools/arxiv_fetch.py query`:**
  - `id_list=1406.6228` → `1406.6228v3` (`2014-06-24` / `2015-12-30`).
  - `all:"partial representation" AND all:"interval"` → 7 pre-2016 hits (`1510.03998v2`, `1406.6228v3`, `1306.2182v2`, `1207.6960v2`, `1207.0255v2`, `1204.6391v1`, `nlin/0012007v1`); none solve either problem.
  - `all:"representation modification" AND all:"interval"` → `0` hits.
  - `all:"longest run subsequence"` → 4 hits (`2011.08119v2` Dondi–Sikora 2020, `2508.14020v1`, `2509.09707v1`, `2611.35916v1`); inspected abstracts of `2011.08119v2` and `2611.35916v1` — neither mentions interval graphs or partial representations.
- **Semantic Scholar (`S2`):** `ARXIV:1406.6228` → `200`, `citationCount=9`, `ext={'MAG':'2963400223','DBLP':'journals/combinatorics/KlavikS18','ArXiv':'1406.6228','DOI':'10.1007/978-3-319-13075-0_32','CorpusId':15865039}`; citing papers are local tournaments (`2102.11475` / `10.1016/j.dam.2025.07.009`), `Extension Properties of Graphs and Structures` (2017), circle graphs (`1309.2399`), interval graphs (`1306.2182`), proper/unit interval graphs (`1207.6960`), subclasses of chordal graphs (`1207.0255`); none address freeing pre-drawn intervals or deleting vertices to restore extendibility.
- **OpenAlex (`OA`):** Single-work lookup for both `10.37236/5862` and `10.1007/978-3-319-13075-0_32` → `200`, `W1839978678`, `cited_by_count=7`, `counts_by_year=[{2025:2},{2018:2},{2016:1},{2015:1}]`.
- **OpenCitations v2 (`OCv2`):**
  - `10.37236/5862` → `200`, `count=2` (`10.1016/j.dam.2025.07.009` Hsu–Hsu local tournaments 2025; `10.4230/lipics.isaac.2016.45` *On the Classes of Interval Graphs of Limited Nesting and Count of Lengths* 2016/2018).
  - `10.1007/978-3-319-13075-0_32` → `200`, `count=3` (`10.1002/jgt.22436` circle graphs 2018; `10.1007/s00453-018-0481-y` limited nesting/lengths 2018; `10.1007/s00453-016-0133-z` proper/unit interval graphs 2016).
  - None touch either problem.
- **DataCite (`DC`):** `200`, `count=1` (`10.48550/arxiv.1406.6228`).
- **Zenodo (`ZN`):** `200`, `count=0`.
- **HAL (`HAL`):** `200`, `count=0`.
- **Figshare (`FS`):** `200`, `1` unrelated biology hit (`10.1371/journal.pbio.3000817.s002`, *Structure and features of ExChrs.*, 2020).
- **GitHub (`GH`):** `repositories` (`partial representation interval graph`) → `200`, `count=0`; `issues` (`"1406.6228"`) → `200`, `count=0`; `issues` (`"partial representations of interval graphs"`) → `200`, `count=0`.
- **Web search (`search_web`):** Checked exact problem phrases, Klavík–Saumell 2018 EJC, partial interval representation deletion/editing/freeing, and Longest Run Subsequence + interval graph — zero published solutions found; the exact open problem statement for `prob:graph_modification` still appears as open in indexed copies of the paper.
- **Residuals (disclosed):**
  - CrossRef (`CR`) returned `429` on both DOIs.
  - OpenAlex `filter=cites:W1839978678` returned `429` (batch filter quota exhausted).
  - GitHub code search (`Palomar` check) returned `401` (requires auth); HexagonMath API not queried (no public endpoint configured).
  - Full text of the EJC 2018 VoR (`doi:10.37236/5862`, open-access on `combinatorics.org`) was not fetched separately from `arXiv:1406.6228v3` (`2015-12-30`).
