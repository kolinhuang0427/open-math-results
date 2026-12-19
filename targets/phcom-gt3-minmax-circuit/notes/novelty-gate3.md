# Gate 3 Novelty Receipt — `targets/phcom-gt3-minmax-circuit`

- **Checked UTC:** `2026-12-14T18:10:56Z` – `2026-12-14T18:12:00Z`
- **Checker:** `wch-1b` (replacing `wch-1`)
- **Verdict:** **PASS** — no prior proof, preprint, repo, or formalization settling $c$-approximation $\mathsf{\Pi_2^p}$-hardness/completeness of `MINMAX CIRCUIT` (`Ko & Lin 1995`; `Schaefer & Umans` `phcom.pdf` `[*GT3]`, p. 10) for every constant $c > 1$ found across any checked source.

## Sources & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):**
   - `grep -inE "minmax circuit|min-max circuit|gt3-minmax|minmax longest cycle|\[\*GT3\]|phcom-gt3" RESULTS.md` → `0` hits.
   - `ls -d targets/*gt3* targets/*minmax* targets/*phcom*` → only `phcom-gt3-minmax-circuit` (sister targets `phcom-sp3-maxmin-vc`, `phcom-gt10-generalized-node-deletion`, `phcom-an3-boolean-component-length`, `hempel-tr97-025-minmax-counting`, etc. are disjoint).
2. **Local snapshot corpus (`tools/novelty_grep.py`, `924` files):**
   - `"minmax circuit" "min-max circuit" "MINMAX-CIRCUIT" "minmax longest cycle" "gt3-minmax" "[*GT3]"` → `1` line in `watch/snapshots/discovered/sweep6_report.json:122` (the search query itself); `0` result matches.
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - `"minmax circuit"`, `"MINMAX CIRCUIT"`, `"minmax longest cycle"`, `"GT3"` → `counts={}` on all 4 queries.
4. **Live GitHub (`gh search code`, `gh search issues`, `gh search repos`, code_search quota `10/10` fresh):**
   - `gh search code '"minmax circuit"'` → `[]`.
   - `gh search code '"min-max circuit" longest cycle'` → `[]`.
   - `gh search code '"GT3" "MINMAX"'` → `[]`.
   - `gh search issues '"minmax circuit"'` → `2` unrelated repos (`code-423n4/2024-07-loopfi-validation`, `fullmetalfelix/pyvafm`).
   - `gh search repos 'minmax circuit'`, `gh search repos 'phcom'` → `0` math hits (all software/unrelated).
5. **Live arXiv API (`tools/arxiv_fetch.py query --max-age 3600`):**
   - `'(all:"minmax circuit" OR all:"min-max circuit" OR (all:"minmax" AND all:"longest cycle")) AND (all:"approximate" OR all:"approximation" OR all:"Pi_2" OR all:"complete" OR all:"hardness")'` → `total_results=0`.
   - `'all:"MINMAX CIRCUIT" OR all:"Ko" AND all:"Lin" AND all:"longest cycle"'` → `total_results=0`.
6. **Citation sweeps (`HRTS07` `10.4086/toc.2007.v003a003` & `Ko–Lin 1995` `10.1007/978-1-4613-3557-3_15`):**
   - **OpenCitations `HRTS07`:** `3/3` citing works (`10.1007/978-3-642-22006-7_49`, `10.1016/j.tcs.2020.04.003`, `10.1007/978-3-031-07085-3_3`).
   - **Semantic Scholar `HRTS07`:** `10/10` citing works (incl. `arXiv:2611.22617` *Hardness and Inapproximability of the Covering Radius for LDPC Codes*, `arXiv:2412.03395` *An even simpler hard variant of Not-All-Equal 3-SAT*, `LIPIcs.CCC.2022.24`, `arXiv:1908.05361`, `arXiv:1002.3664`, `HavivR12`, `EUROCRYPT 2022`, `phcom 2008`) — `0` hits on `MINMAX CIRCUIT` approximation.
   - **OpenCitations `Ko–Lin 1995`:** `22/22` citing works (all 11 non-S2-top-19 DOIs resolved via Crossref: Hurwicz queries, shift scheduling, ESS, VC dimension, bilevel knapsack, synthesis, robust MaxSAT, bilevel/multilevel optimization, hedonic games).
   - **Semantic Scholar `Ko–Lin 1995`:** `50/50` (`citationCount=50`, `offset=100` returned `0`) — `0` hits on `MINMAX CIRCUIT` approximation. Near misses: `10.1007/BF01279452` (*On the longest circuit in an alterable digraph*, Ko–Lin 1995 = distinct problem `[*GT5]`), `10.1016/j.dam.2021.06.008` / `10.1016/J.EJOR.2019.02.028` (clique interdiction, distinct), `arXiv:2511.17707` (string projections, distinct).
7. **Live Web Search (`google_search`, 3 queries):**
   - `"MINMAX CIRCUIT" approximation "Pi_2" OR "complete" OR "hardness"`, `"Ko" "Lin" "min-max optimization" "longest cycle" OR "MINMAX CIRCUIT" approximate`, `"Schaefer" "Umans" "GT3" "MINMAX CIRCUIT" solved OR approximation` → only `phcom.pdf` `[*GT3]` itself and CS.SE Q41531 listing it.

## Uncovered Scope

- OpenAlex API returned HTTP 429 (`daily_budget` exhausted; resets midnight UTC) — compensated via OpenCitations + Semantic Scholar + Crossref.
- Paywalled / print-only full texts not directly inspected: `Ko & Lin 1995` Kluwer chapter (`10.1007/978-1-4613-3557-3_15`), `Ko & Lin 1995` alterable digraph (`10.1007/BF01279452`), and private/unindexed preprints.
